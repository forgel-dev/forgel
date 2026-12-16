"""Local console channel.

The engine's explicit local console operation: start `forgel chat` in a
repository, `/adopt` it, describe the milestone, and watch the daemon work.
The console and the Telegram gateway share one command router, so every
command behaves the same.

The console also answers `/cost`, which reads totals straight from the ledger.

After a command the console drains runnable work until it reaches a real stop:
a task in review, a plan that is stalled or done, or a retry that is scheduled
for later. A scheduled retry is waited out (Ctrl-C returns to the prompt); an
idle home returns immediately.
"""

from __future__ import annotations

import json
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

try:  # line editing and history for the prompt; no dependency
    import readline  # noqa: F401
except ImportError:  # pragma: no cover - platform without readline
    readline = None  # type: ignore[assignment]

from .agent import (
    ProjectAgent,
    append_history,
    build_context,
    load_history,
)
from .agent import OUTCOME_PROMPT, RELEASE_OUTCOME_PROMPT
from .banner import BANNER
from .chat import CommandRouter, Reply
from .config import Settings
from .control import is_paused
from .costs import cost_report
from .daemon import (
    acquire_daemon,
    next_retry_wait,
    release_daemon,
    run_once,
)
from . import i18n, model_adapters
from .i18n import t as _t
from .language import detect as detect_language
from .layout import ProjectLayout
from .ledger import Ledger
from .model import (
    answers_supplied_locally,
    build_model_client,
    project_model_name,
)
from .model_profiles import adapter_for
from .outcome import _Recorder
from .planner import plan_status
from .projects import ProjectError, resolve_project
from .release_train import list_releases
from .tasks import latest_task, list_tasks, next_pending_task, retry_moment

PROMPT = "forgel> "
QUIT = {"/quit", "/exit", "quit", "exit", "bye"}

def _status_name(lang: str, status: str) -> str:
    key = str(status or "")
    if i18n.has(lang, key):
        return _t(lang, key)
    return key


def _plan_line(summary: dict, lang: str) -> str:
    counts = summary.get("counts") or {}
    parts = [
        _t(lang, f"count_{key}") + f" {counts[key]}"
        for key in (
            "done", "failed", "blocked", "review", "pending", "paused"
        )
        if counts.get(key)
    ]
    return _t(
        lang,
        "milestone",
        plan=summary.get("plan_id") or "",
        status=_t(lang, f"plan_{summary.get('status') or 'none'}"),
        counts=", ".join(parts) or _t(lang, "plan_none"),
    )


def _attention_task(layout: ProjectLayout) -> dict | None:
    tasks = list_tasks(layout)
    for status in (
        "review", "failed", "paused", "pending", "blocked", "running"
    ):
        items = [
            task for task in tasks if task.get("status") == status
        ]
        if items:
            return items[-1]
    return None


def _cap_text(value: object, limit: int) -> str:
    text = str(value or "").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip() + "…"


def _tail_text(value: object, limit: int) -> str:
    text = str(value or "").strip()
    if len(text) <= limit:
        return text
    return "…" + text[-limit:].lstrip()


def _recent_conversation(
    layout: ProjectLayout, session: str = "", limit: int = 20
) -> list[dict]:
    rows = load_history(layout, limit=limit * 2, session=session)
    items = [
        {
            "role": row.get("role"),
            "text": _cap_text(row.get("text"), 500),
        }
        for row in rows
        if row.get("role") in {"user", "assistant"}
        and str(row.get("text") or "").strip()
    ]
    return items[-limit:]


def _report_text(
    layout: ProjectLayout,
    ref: object,
    limit: int = 5000,
    tail: bool = False,
) -> str:
    text_ref = str(ref or "").strip()
    if not text_ref:
        return ""
    try:
        text = layout.artifact(text_ref).read_text(encoding="utf-8")
    except OSError:
        return ""
    if len(text) <= limit:
        return text
    return ("…" + text[-limit:]) if tail else (text[:limit] + "…")


def _report_actions(
    layout: ProjectLayout, ref: object, limit: int = 30
) -> list[str]:
    text = _report_text(layout, ref, limit=200_000)
    marker = "## Actions"
    if marker not in text:
        return []
    section = text.split(marker, 1)[1].split("\n## ", 1)[0]
    actions = [
        _cap_text(line.strip()[2:], 300)
        for line in section.splitlines()
        if line.strip().startswith("- ")
    ]
    return actions[-limit:]


def _task_observation(task: dict, layout: ProjectLayout) -> dict:
    result = dict(task.get("result") or {})
    qa = dict(result.get("qa") or {})
    review = dict(result.get("review") or {})
    failed_requirements = [
        {
            "requirement": item.get("requirement"),
            "verdict": item.get("verdict"),
            "note": _cap_text(item.get("note"), 900),
        }
        for item in (review.get("requirements") or [])
        if str(item.get("verdict") or "") not in {"pass", ""}
    ]
    return {
        "id": task.get("id"),
        "title": task.get("title"),
        "plan_goal": task.get("plan_goal"),
        "status": task.get("status"),
        "started_at": task.get("started_at"),
        "finished_at": task.get("finished_at"),
        "requirements": list(task.get("requirements") or []),
        "acceptance": list(task.get("acceptance") or []),
        "constraints": list(task.get("constraints") or []),
        "summary": _cap_text(result.get("summary"), 2600),
        "failure": result.get("failure") or {},
        "last_failure": result.get("last_failure") or {},
        "last_actions": _report_actions(layout, result.get("report")),
        "last_commands": [
            {
                "command": item.get("command"),
                "exit_code": item.get("exit_code"),
                "final_test": bool(item.get("final_test")),
            }
            for item in (result.get("commands") or [])
        ][-12:],
        "final_test_output": _tail_text(
            result.get("test_output"), 3000
        ),
        "qa": {
            "status": qa.get("status"),
            "review_required": qa.get("review_required"),
            "commands": [
                {
                    "command": item.get("command"),
                    "exit_code": item.get("exit_code"),
                }
                for item in (qa.get("commands") or [])
            ][:12],
            "checks": [
                {
                    "criterion": item.get("criterion"),
                    "exit_code": item.get("exit_code"),
                    "verdict": item.get("verdict"),
                }
                for item in (qa.get("checks") or [])
            ][:12],
            "report": _report_text(
                layout, qa.get("report"), limit=8000, tail=True
            ),
        },
        "review": {
            "status": review.get("status"),
            "summary": _cap_text(review.get("summary"), 4000),
            "blocking": [
                _cap_text(item, 900)
                for item in (review.get("blocking") or [])
            ][:10],
            "failed_requirements": failed_requirements[:10],
        },
        "decision": result.get("acceptance") or {},
        "files_changed": list(result.get("files_changed") or [])[:40],
        "context": result.get("context") or {},
        "reports": [
            str(ref)
            for ref in (
                result.get("report"),
                qa.get("report"),
                review.get("report"),
            )
            if str(ref or "").strip()
        ],
    }


def _plan_observation(layout: ProjectLayout) -> dict:
    summary = plan_status(layout)
    return {
        "id": summary.get("plan_id"),
        "goal": summary.get("goal"),
        "status": summary.get("status"),
        "counts": summary.get("counts"),
        "tasks": [
            {
                "id": task.get("id"),
                "title": task.get("title"),
                "status": task.get("status"),
                "blocked_by": task.get("blocked_by"),
            }
            for task in (summary.get("tasks") or [])
        ],
    }


def _changed_tasks(
    layout: ProjectLayout, before: dict[str, str]
) -> list[dict]:
    changed: list[dict] = []
    for item in list_tasks(layout):
        task_id = str(item["id"])
        status = str(item.get("status", ""))
        if before.get(task_id) == status:
            continue
        result = dict(item.get("result") or {})
        if status == "pending" and not (
            result.get("last_failure") or result.get("retry_after")
        ):
            continue
        if status not in {
            "done",
            "failed",
            "review",
            "paused",
            "pending",
            "blocked",
            "cancelled",
            "running",
        }:
            continue
        changed.append(item)
    return changed


def _conversation_observation(
    layout: ProjectLayout, session: str = ""
) -> list[dict]:
    return _recent_conversation(layout, session=session)


def _decision_log(layout: ProjectLayout) -> str:
    try:
        text = layout.artifact("docs/program/decisions.md").read_text(
            encoding="utf-8"
        )
    except OSError:
        return ""
    return _cap_text(text, 6000)


def _task_has_acceptance(task: dict) -> bool:
    """Whether the owner's confirmation of a finished task is recorded."""

    acceptance = (task.get("result") or {}).get("acceptance") or {}
    return str(acceptance.get("status") or "") == "accepted"


def _task_is_accepted(task: dict) -> bool:
    return (
        str(task.get("status") or "") == "done"
        or _task_has_acceptance(task)
    )


def _outcome_fallback(lang: str, task: dict) -> str:
    text = _t(lang, "outcome_fallback", task=task.get("id") or "")
    push_status = str(
        ((task.get("result") or {}).get("push") or {}).get("status")
        or ""
    )
    if push_status == "failed":
        text += _t(lang, "outcome_push_failed")
    return text


def _outcome_observation(task: dict) -> dict:
    """Only what the user asked for and what came out of it."""

    result = dict(task.get("result") or {})
    push = dict(result.get("push") or {})
    return {
        "id": task.get("id"),
        "title": task.get("title"),
        "status": task.get("status"),
        "repo_id": task.get("repo_id"),
        "requirements": list(task.get("requirements") or []),
        "acceptance": list(task.get("acceptance") or []),
        "files_changed": list(result.get("files_changed") or [])[:40],
        "outcome": result.get("acceptance") or {},
        "push": {
            "status": push.get("status"),
            "repo": push.get("repo"),
            "branch": push.get("branch"),
        },
    }


def _report_task_change(task: dict) -> bool:
    """Whether a changed task is a user-visible outcome worth reporting.

    A task inside a release is reported when it is finished: its running,
    review, QA, rework and cancellation stages are process, not an outcome
    the owner asked to hear about. Review is the last stage, so a green
    review finishes the task and the owner is told about it.
    """

    if not task.get("release_id"):
        return True
    return str(task.get("status") or "") == "done"


def _explain_outcomes(
    agent: ProjectAgent | None,
    project: dict | None,
    layout: ProjectLayout,
    before: dict[str, str],
    lang: str,
    user_text: str,
    session: str = "",
) -> str:
    """Ask the model for a plain-language account of what just happened."""

    changed = [
        task
        for task in _changed_tasks(layout, before)
        if _report_task_change(task)
    ]
    if not changed:
        return ""
    last = changed[-1]
    accepted = _task_is_accepted(last)
    reports = (
        [] if accepted else _task_observation(last, layout)["reports"]
    )
    if agent is None or project is None:
        if accepted:
            return _outcome_fallback(lang, last)
        return _t(
            lang,
            "explain_missing_model",
            task=last.get("id") or "",
            status=_status_name(lang, str(last.get("status") or "")),
            reports=", ".join(reports) or "—",
        )
    if accepted:
        observation = json.dumps(
            {
                "project": {
                    "name": project.get("name"),
                    "brief": _cap_text(project.get("brief"), 800),
                },
                "task": _outcome_observation(last),
                "recent_conversation": _conversation_observation(
                    layout, session
                ),
            },
            ensure_ascii=False,
            indent=2,
        )
        question = _t(
            lang, "outcome_question", text=user_text or "(no message)"
        )
        fallback = _outcome_fallback(lang, last)
        prompt = OUTCOME_PROMPT
    else:
        observation = json.dumps(
            {
                "project": {
                    "name": project.get("name"),
                    "brief": _cap_text(project.get("brief"), 800),
                },
                "plan": _plan_observation(layout),
                "changed_tasks": [
                    _task_observation(task, layout) for task in changed
                ],
                "recent_conversation": _conversation_observation(
                    layout, session
                ),
                "user_decisions": _decision_log(layout),
            },
            ensure_ascii=False,
            indent=2,
        )
        question = _t(
            lang, "explain_question", text=user_text or "(no message)"
        )
        fallback = _t(
            lang,
            "explain_failed",
            status=_status_name(lang, str(last.get("status") or "")),
            reports=", ".join(reports) or "—",
        )
        prompt = ""
    try:
        answer = agent.explain(
            project,
            question,
            observation,
            fallback=fallback,
            prompt=prompt,
        )
    except Exception:  # noqa: BLE001 - the console must stay up
        answer = fallback
    answer = str(answer or "").strip()
    if answer:
        return answer
    return fallback


TERMINAL_RELEASES = {"released", "tagged", "partial", "blocked", "failed"}


def _release_marker(release: dict) -> str:
    error = release.get("last_error") or {}
    return "|".join(
        [
            str(release.get("status") or ""),
            str(release.get("detail") or ""),
            str(release.get("next_at") or ""),
            str(release.get("provider_retry_at") or ""),
            str(release.get("error_retries") or 0),
            str(error.get("stage") or ""),
            str(error.get("message") or ""),
        ]
    )


def _release_snapshot(layout: ProjectLayout) -> dict[str, str]:
    return {
        str(release.get("id")): _release_marker(release)
        for release in list_releases(layout)
    }


def _changed_releases(
    layout: ProjectLayout, before: dict[str, str]
) -> list[dict]:
    changed: list[dict] = []
    for release in list_releases(layout):
        release_id = str(release.get("id") or "")
        status = str(release.get("status") or "")
        if before.get(release_id) == _release_marker(release):
            continue
        if status not in TERMINAL_RELEASES:
            continue
        changed.append(release)
    return changed


def _release_fallback(lang: str, release: dict) -> str:
    repos = ", ".join(
        f"{repo_id} {data.get('version') or '—'} "
        f"({data.get('status') or 'pending'})"
        for repo_id, data in (release.get("repos") or {}).items()
    )
    text = _t(
        lang,
        "release_outcome_fallback",
        release=release.get("id") or "",
        repos=repos or "—",
    )
    detail = str(
        release.get("detail")
        or (release.get("audit") or {}).get("summary")
        or ""
    ).strip()
    if detail and str(release.get("status")) in {"blocked", "failed", "partial"}:
        text += " " + _t(lang, "release_outcome_detail", detail=detail)
    moment = str(release.get("next_at") or "").strip()
    if moment and str(release.get("status")) in {"failed", "partial"}:
        text += " " + _t(
            lang, "release_outcome_retry", moment=moment
        )
    elif str(release.get("status")) in {"blocked", "failed"}:
        text += " " + _t(lang, "release_outcome_no_retry")
    return text


def _release_observation(
    layout: ProjectLayout, release: dict, session: str
) -> str:
    return json.dumps(
        {
            "release": {
                "id": release.get("id"),
                "title": release.get("title"),
                "request": release.get("request"),
                "class": release.get("release_class"),
                "status": release.get("status"),
                "detail": release.get("detail"),
                "next_at": release.get("next_at"),
                "retry_at": release.get("next_at"),
                "error_retries": release.get("error_retries", 0),
                "last_error": {
                    "stage": (release.get("last_error") or {}).get(
                        "stage"
                    ),
                    "task": (release.get("last_error") or {}).get(
                        "task"
                    ),
                    "message": _cap_text(
                        (release.get("last_error") or {}).get("message"),
                        2_000,
                    ),
                    "retries": (release.get("last_error") or {}).get(
                        "retries"
                    ),
                }
                if release.get("last_error")
                else {},
                "audit_summary": (release.get("audit") or {}).get(
                    "summary"
                ),
                "repos": {
                    repo_id: {
                        "version": data.get("version"),
                        "tag": data.get("tag"),
                        "status": data.get("status"),
                        "release": data.get("release"),
                        "detail": data.get("detail"),
                    }
                    for repo_id, data in (
                        release.get("repos") or {}
                    ).items()
                },
            },
            "recent_conversation": _conversation_observation(
                layout, session
            ),
        },
        ensure_ascii=False,
        indent=2,
    )


def _explain_release_outcome(
    agent: ProjectAgent | None,
    project: dict | None,
    layout: ProjectLayout,
    before: dict[str, str],
    lang: str,
    user_text: str,
    session: str = "",
) -> str:
    changed = _changed_releases(layout, before)
    if not changed:
        return ""
    release = changed[-1]
    fallback = _release_fallback(lang, release)
    if agent is None or project is None:
        return fallback
    observation = _release_observation(layout, release, session)
    question = _t(
        lang,
        "release_outcome_question",
        text=user_text or "(no message)",
    )
    try:
        answer = agent.explain(
            project,
            question,
            observation,
            fallback=fallback,
            prompt=RELEASE_OUTCOME_PROMPT,
        )
    except Exception:  # noqa: BLE001 - the console must stay up
        answer = fallback
    return str(answer or "").strip() or fallback


def _report_state(
    ledger: Ledger,
    output: Callable[[str], None],
    agent: ProjectAgent | None = None,
    lang: str = "en",
    session: str = "",
) -> None:
    project_id = ledger.get_session(0)
    if not project_id:
        return
    project = ledger.get_project(project_id)
    if project is None:
        return
    layout = ProjectLayout.detect(project["workspace"])
    summary = plan_status(layout)
    task = _attention_task(layout)
    if agent is not None and task is not None:
        observation = json.dumps(
            {
                "project": {
                    "name": project.get("name"),
                    "brief": _cap_text(project.get("brief"), 800),
                },
                "plan": _plan_observation(layout),
                "latest_task": _task_observation(task, layout),
                "recent_conversation": _conversation_observation(
                    layout, session
                ),
                "user_decisions": _decision_log(layout),
            },
            ensure_ascii=False,
            indent=2,
        )
        try:
            answer = agent.explain(
                project,
                _t(lang, "explain_state_question"),
                observation,
                fallback=_t(
                    lang,
                    "explain_failed",
                    status=_status_name(
                        lang, str(task.get("status") or "")
                    ),
                    reports=", ".join(
                        _task_observation(task, layout)["reports"]
                    )
                    or "—",
                ),
            ).strip()
        except Exception:  # noqa: BLE001 - the console must stay up
            answer = ""
        if answer:
            output(answer)
            return
    if summary["status"] not in {"none", "running"}:
        output(_plan_line(summary, lang))
    if task is None:
        return
    reports = _task_observation(task, layout)["reports"]
    output(
        _t(
            lang,
            "explain_missing_model",
            task=task.get("id") or "",
            status=_status_name(lang, str(task.get("status") or "")),
            reports=", ".join(reports) or "—",
        )
    )


def _final_answer(
    agent: ProjectAgent | None,
    project: dict | None,
    ledger: Ledger,
    output: Callable[[str], None],
    lang: str,
    session: str,
    actor: str,
) -> str:
    """The model's final account when a text request's run reported nothing.

    A request typed as text always ends with a model-written answer. The run
    reports each outcome it changes; when it changed nothing, the current
    state is the result and the model states it.
    """

    if agent is None or project is None:
        return ""
    layout = ProjectLayout.detect(project["workspace"])
    observation = build_context(layout, project, ledger)
    answer = agent.narrate(
        project,
        _t(lang, "explain_state_question"),
        observation,
        action="the requested runtime action",
    ).strip()
    if not answer:
        return ""
    output(answer)
    append_history(
        layout,
        "report",
        answer,
        actor,
        session=session,
        agent="runtime",
    )
    return answer


# A peak window can be hours away. Sleep in bounded slices and re-read the
# wall clock each time: a system sleep or a clock change must not leave the
# console waiting past the moment it computed.
WAIT_SLICE_SECONDS = 60.0


def _peak_wait(
    settings: Settings, ledger: Ledger, client: object | None = None
) -> tuple[float, datetime] | None:
    """Seconds until off-peak when a pending task is peak-deferred."""

    if answers_supplied_locally(client):
        # The run's answers come from outside the product, so no paid model
        # work is waiting for the cheap window.
        return None
    now = datetime.now(timezone.utc)
    boundaries: list[datetime] = []
    for project in ledger.list_projects():
        layout = ProjectLayout.detect(project["workspace"])
        if next_pending_task(layout) is None:
            continue
        adapter = adapter_for(
            project_model_name(layout.control)
        )
        policy = model_adapters.project_policy(settings, layout.control)
        if not adapter.defer(policy, settings.peak_hours, now=now):
            continue
        boundaries.append(
            adapter.next_allowed(policy, settings.peak_hours, now=now)
        )
    if not boundaries:
        return None
    moment = min(boundaries)
    return max(1.0, (moment - now).total_seconds()), moment


def _drain(
    settings: Settings,
    ledger: Ledger,
    output: Callable[[str], None],
    sleep_fn: Callable[[float], None] = time.sleep,
    lang: str = "en",
    agent: ProjectAgent | None = None,
    project: dict | None = None,
    session: str = "",
    user_text: str = "",
    actor: str = "local",
) -> bool:
    """Run the work under the one runtime lease, or leave it to the daemon."""

    lease = acquire_daemon(ledger, output)
    if lease is None:
        output(_t(lang, "console_daemon_running"))
        return False
    try:
        return _drain_work(
            settings,
            ledger,
            output,
            sleep_fn=sleep_fn,
            lang=lang,
            agent=agent,
            project=project,
            session=session,
            user_text=user_text,
            actor=actor,
        )
    finally:
        release_daemon(ledger, lease)


def _drain_work(
    settings: Settings,
    ledger: Ledger,
    output: Callable[[str], None],
    sleep_fn: Callable[[float], None] = time.sleep,
    lang: str = "en",
    agent: ProjectAgent | None = None,
    project: dict | None = None,
    session: str = "",
    user_text: str = "",
    actor: str = "local",
) -> bool:
    """Run until no immediately runnable work remains.

    A scheduled retry is waited out; Ctrl-C stops the wait and returns to the
    prompt without losing the task. Returns whether the run produced a
    model-written account of its outcome; a text request that got none gets a
    final state answer from the caller.
    """

    layout = (
        ProjectLayout.detect(project["workspace"])
        if project is not None
        else None
    )
    last_note: tuple[str, str] | None = None
    answered = False
    heartbeat = (
        _WorkHeartbeat(layout, lang) if layout is not None else None
    )

    def say(line: str) -> None:
        # A dialog line never lands on the activity line: the activity line is
        # erased first, so every dialog line starts on its own.
        if heartbeat is not None:
            heartbeat.clear()
        output(line)

    if heartbeat is not None:
        heartbeat.start()
    try:
        while True:
            before = _task_snapshot(layout) if layout is not None else {}
            before_releases = (
                _release_snapshot(layout) if layout is not None else {}
            )
            try:
                processed = run_once(settings, ledger, log=say)
            except Exception as exc:  # noqa: BLE001 - the console must stay up
                say(_t(lang, "daemon_error", error=exc))
                return answered
            if layout is not None:
                produced_by = "release"
                explanation = _explain_release_outcome(
                    agent,
                    project,
                    layout,
                    before_releases,
                    lang,
                    user_text,
                    session=session,
                )
                if not explanation:
                    produced_by = "task"
                    explanation = _explain_outcomes(
                        agent,
                        project,
                        layout,
                        before,
                        lang,
                        user_text,
                        session=session,
                    )
                if explanation:
                    # The user sees this text, so it belongs to the conversation;
                    # it is stored as a report from the run that produced it, not
                    # as one of the project agent's own turns.
                    say(explanation)
                    append_history(
                        layout,
                        "report",
                        explanation,
                        actor,
                        session=session,
                        agent=produced_by,
                    )
                    answered = True
            if processed:
                continue
            retry_wait = next_retry_wait(ledger)
            peak_wait = _peak_wait(
                settings, ledger, getattr(agent, "client", None)
            )
            if retry_wait is None and peak_wait is None:
                return answered
            if peak_wait is not None and (
                retry_wait is None or peak_wait[0] <= retry_wait
            ):
                wait, moment = peak_wait
                note = ("peak", moment.isoformat())
                if note != last_note:
                    say(
                        _t(
                            lang,
                            "peak_waiting",
                            moment=moment.strftime("%H:%M UTC"),
                            minutes=f"{wait / 60:.0f}",
                        )
                    )
                    last_note = note
            else:
                wait = retry_wait or 1.0
                moment = None
                for item in ledger.list_projects():
                    item_layout = ProjectLayout.detect(
                        item["workspace"]
                    )
                    task = latest_task(item_layout)
                    if task is not None:
                        moment = retry_moment(task) or moment
                note = (
                    "retry",
                    moment.isoformat() if moment else "unknown",
                )
                if note != last_note:
                    when = (
                        moment.strftime("%H:%M UTC") if moment else ""
                    )
                    say(
                        _t(
                            lang,
                            "waiting",
                            moment=when,
                            minutes=f"{wait / 60:.0f}",
                        )
                    )
                    last_note = note
            try:
                sleep_fn(min(wait, WAIT_SLICE_SECONDS))
            except KeyboardInterrupt:
                say(_t(lang, "stopped"))
                _report_state(
                    ledger, say, agent, lang, session
                )
                return True


    finally:
        if heartbeat is not None:
            heartbeat.stop()

def _flush_pending_input() -> None:
    """Drop keys typed while the daemon was working, before the prompt."""

    try:
        import termios
    except ImportError:  # pragma: no cover - non-POSIX
        return
    try:
        if sys.stdin.isatty():
            termios.tcflush(sys.stdin, termios.TCIFLUSH)
    except (OSError, ValueError):
        return


COMMANDS = (
    "/help",
    "/adopt",
    "/new",
    "/use",
    "/projects",
    "/status",
    "/cost",
    "/plan",
    "/tasks",
    "/task",
    "/repo",
    "/secret",
    "/config",
    "/peak",
    "/pause",
    "/resume",
    "/github",
    "/deploy",
    "/quit",
    "/exit",
)


def _completion_options(buffer: str, ledger: Ledger) -> list[str]:
    stripped = buffer.lstrip()
    if stripped.startswith("/use ") or stripped.startswith("/cost "):
        return [str(item["id"]) for item in ledger.list_projects()]
    if stripped.startswith("/"):
        return list(COMMANDS)
    return []


def _setup_readline(settings: Settings, ledger: Ledger) -> None:
    if readline is None:
        return
    history = settings.home / "console_history"
    try:
        settings.home.mkdir(parents=True, exist_ok=True)
        readline.read_history_file(history)
    except OSError:
        pass
    readline.set_history_length(500)

    def completer(text: str, state: int) -> str | None:
        options = _completion_options(
            readline.get_line_buffer(), ledger
        )
        matches = [item for item in options if item.startswith(text)]
        return matches[state] if state < len(matches) else None

    readline.set_completer(completer)
    readline.set_completer_delims(" \t\n")
    readline.parse_and_bind("tab: complete")


def _save_history(settings: Settings) -> None:
    if readline is None:
        return
    try:
        readline.write_history_file(settings.home / "console_history")
    except OSError:
        return


def _prompt_text(ledger: Ledger, chat_id: int) -> str:
    project_id = ledger.get_session(chat_id)
    if project_id:
        project = ledger.get_project(project_id)
        if project is not None:
            return f"forgel[{project['name']}]> "
    return PROMPT


def _read_input(
    input_fn: Callable[[str], str], prompt: str, interactive: bool
) -> str:
    line = input_fn(prompt)
    if not interactive:
        return line
    parts: list[str] = []
    while line.endswith("\\"):
        parts.append(line[:-1])
        line = input_fn("... ")
    parts.append(line)
    return "\n".join(parts)


class _Spinner:
    """A one-line activity indicator while the model is working."""

    def __init__(self, enabled: bool) -> None:
        self.enabled = enabled
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def __enter__(self) -> "_Spinner":
        if not self.enabled:
            return self
        self._thread = threading.Thread(
            target=self._spin, daemon=True
        )
        self._thread.start()
        return self

    def _spin(self) -> None:
        frames = "|/-\\"
        index = 0
        while not self._stop.wait(0.15):
            sys.stdout.write(
                "\r\033[2m" + frames[index % len(frames)] + " working…\033[0m"
            )
            sys.stdout.flush()
            index += 1

    def __exit__(self, *exc_info: object) -> None:
        if not self.enabled:
            return
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=1)
        sys.stdout.write("\r\033[K")
        sys.stdout.flush()


def _running_work_line(
    layout: ProjectLayout, lang: str
) -> str:
    """One line about the task the runtime is carrying right now."""

    running = [
        task
        for task in list_tasks(layout)
        if str(task.get("status") or "") == "running"
    ]
    if not running:
        return ""
    task = running[-1]
    started = str(task.get("started_at") or "")
    try:
        moment = datetime.fromisoformat(started)
    except (TypeError, ValueError):
        minutes = 0
    else:
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=timezone.utc)
        minutes = max(
            0,
            int(
                (
                    datetime.now(timezone.utc) - moment
                ).total_seconds()
                // 60
            ),
        )
    return _t(
        lang,
        "console_work_progress",
        task=str(task.get("title") or task.get("id") or ""),
        status=_status_name(lang, "running"),
        minutes=minutes,
    )


class _WorkHeartbeat:
    """One line of activity while a task runs, cleared when the work is over.

    The line is redrawn in place instead of being appended to the dialog, so
    the person sees the state of the work on a line of its own and the dialog
    keeps exactly the lines that are part of it. The line is erased before the
    next dialog line is written and when the work ends.
    """

    def __init__(
        self,
        layout: ProjectLayout,
        lang: str,
        interval: float = 30.0,
        write: Callable[[str], None] | None = None,
        terminal: bool | None = None,
    ) -> None:
        self.layout = layout
        self.lang = lang
        self.interval = interval
        self._write = write or sys.stdout.write
        self.terminal = (
            bool(sys.stdout.isatty()) if terminal is None else terminal
        )
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._drawn = ""

    def start(self) -> None:
        if self._thread is not None or not self.terminal:
            return
        self._thread = threading.Thread(
            target=self._run, daemon=True
        )
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        thread = self._thread
        if thread is not None:
            thread.join(2)
        self.clear()

    def clear(self) -> None:
        """Erase the activity line so the next line starts on its own."""

        if not self._drawn or not self.terminal:
            return
        self._write("\r\033[K")
        self._flush()
        self._drawn = ""

    def _flush(self) -> None:
        flush = getattr(sys.stdout, "flush", None)
        if callable(flush):
            flush()

    def _frame(self) -> None:
        try:
            line = _running_work_line(self.layout, self.lang)
        except Exception:  # noqa: BLE001 - a heartbeat never breaks work
            return
        if not line:
            self.clear()
            return
        if line == self._drawn or not self.terminal:
            return
        self._write("\r\033[K" + line)
        self._flush()
        self._drawn = line

    def _run(self) -> None:
        while not self._stop.wait(self.interval):
            self._frame()


def _task_snapshot(layout: ProjectLayout) -> dict[str, str]:
    return {
        str(item["id"]): str(item.get("status", ""))
        for item in list_tasks(layout)
    }


def _route(
    router: CommandRouter, chat_id: int, text: str, actor: str
) -> tuple[Reply, object | None]:
    """Route one message and report the agent result it produced, if any."""

    agent = router.agent
    recorder = _Recorder(agent) if agent is not None else None
    if recorder is not None:
        router.agent = recorder
    try:
        reply = router.handle(chat_id, text, actor)
    finally:
        router.agent = agent
    return reply, (recorder.result if recorder is not None else None)


def run_console(
    settings: Settings,
    ledger: Ledger,
    project_id: str = "",
    daemon: bool = True,
    actor: str = "local",
    input_fn: Callable[[str], str] = input,
    output: Callable[[str], None] = print,
    agent: ProjectAgent | None = None,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> None:
    """Run the local console until EOF or ``/quit``."""

    chat_id = 0
    lang = "en"
    interactive = (
        input_fn is input
        and sys.stdin.isatty()
        and sys.stdout.isatty()
    )
    if interactive:
        output("")
        output(BANNER)
        output("")
    if project_id:
        try:
            project = resolve_project(ledger, project_id)
        except ProjectError as exc:
            output(_t(lang, "console_error", error=exc))
            return
        ledger.set_session(chat_id, str(project["id"]))
        output(_t(lang, "console_selected", project=project["id"]))

    if agent is None:
        client = build_model_client(settings.home, log=output)
        if client is None:
            candidates = [
                Path.cwd() / ".env.local",
                settings.home / ".env.local",
            ]
            existing = [path for path in candidates if path.exists()]
            output(_t(lang, "console_not_configured"))
            if existing:
                targets = " or ".join(str(path) for path in existing)
                output(_t(lang, "console_model_path", targets=targets))
                output(_t(lang, "console_setup_hint"))
            else:
                output(
                    _t(
                        lang,
                        "console_model_env",
                        path=settings.home / ".env.local",
                    )
                )
            output(_t(lang, "console_github_optional"))
            output(_t(lang, "console_commands"))
        else:
            agent = ProjectAgent(settings, ledger, client)
    router = CommandRouter(
        settings,
        ledger,
        daemon_enabled=daemon,
        agent=agent,
        announce=lambda _chat_id, text: output(text),
    )
    output(_t(lang, "console_greeting"))
    output(
        _t(
            lang,
            "console_mode",
            mode=_t(
                lang,
                "console_mode_daemon"
                if daemon
                else "console_mode_commands",
            ),
        )
    )
    if interactive:
        _setup_readline(settings, ledger)
        selected = ledger.get_session(chat_id)
        project = ledger.get_project(selected) if selected else None
        output(
            _t(
                lang,
                "console_project",
                project=(
                    project["name"]
                    if project
                    else _t(lang, "console_none")
                ),
                cwd=Path.cwd(),
            )
        )
        output(_t(lang, "console_history"))
    try:
        while True:
            if interactive:
                _flush_pending_input()
            prompt = (
                _prompt_text(ledger, chat_id) if interactive else PROMPT
            )
            try:
                line = _read_input(input_fn, prompt, interactive)
            except EOFError:
                break
            except KeyboardInterrupt:
                if interactive:
                    output("")
                    continue
                break
            # Only a command is recognised from the trimmed form; the entered
            # text reaches the work exactly as it was entered.
            entered = line
            text = line.strip()
            if not text:
                continue
            if text in QUIT:
                break
            command, _, argument = text.partition(" ")
            if command == "/cost":
                selector = argument.strip() or (
                    ledger.get_session(chat_id) or ""
                )
                if not selector:
                    output(_t(lang, "console_no_project"))
                    continue
                try:
                    project = resolve_project(ledger, selector)
                except ProjectError as exc:
                    output(_t(lang, "console_error", error=exc))
                    continue
                output(
                    cost_report(ledger, str(project["id"]), lang)
                )
                continue
            probe = (
                text
                if not text.startswith("/")
                else text.partition(" ")[2]
            )
            lang = detect_language(probe, lang)
            if router.agent is None:
                client = build_model_client(settings.home, log=output)
                if client is not None:
                    router.agent = ProjectAgent(settings, ledger, client)
            try:
                with _Spinner(interactive):
                    reply, result = _route(router, chat_id, entered, actor)
            except KeyboardInterrupt:
                if interactive:
                    output(_t(lang, "console_stopped"))
                    continue
                raise
            except Exception as exc:  # noqa: BLE001 - keep the console up
                output(_t(lang, "operation_failed", error=exc))
                continue
            if str(getattr(result, "kind", "")) == "error":
                # No readable answer arrived: state the cause and the next
                # step, and keep the session open for the next message.
                reply = Reply(
                    _t(lang, "failure_default", error=reply.text),
                    failed=True,
                    drain=False,
                )
            if reply.text:
                output(reply.text)
                if interactive:
                    output("")
            if daemon and reply.drain and not is_paused(settings.home):
                selected = ledger.get_session(chat_id)
                project = (
                    ledger.get_project(selected) if selected else None
                )
                try:
                    answered = _drain(
                        settings,
                        ledger,
                        output,
                        sleep_fn=sleep_fn,
                        lang=lang,
                        agent=router.agent,
                        project=project,
                        session=str(chat_id),
                        user_text=entered,
                        actor=actor,
                    )
                except KeyboardInterrupt:
                    if interactive:
                        output(_t(lang, "console_stopped_back"))
                        continue
                    raise
                if not text.startswith("/") and not answered:
                    _final_answer(
                        router.agent,
                        project,
                        ledger,
                        output,
                        lang,
                        str(chat_id),
                        actor,
                    )
    finally:
        if interactive:
            _save_history(settings)
    output(_t(lang, "console_bye"))
