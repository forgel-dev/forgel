#!/usr/bin/env python3
"""Offline self-hosting end-to-end smoke of Forgel on itself.

This is the gate declared by ``environment.yaml``'s ``e2e`` entry. It runs
with ``FORGEL_MODEL_MODE=script`` and drives two projects.

The first is the adopted local fixture: it plans a milestone, runs one task
through the coding agent, task QA and task review. A green review completes
the task; there is no separate acceptance decision. The project keeps its own
staging approval gate.

The second is a project driven through the whole pipeline in one cycle: every
stage starts once, in order; the pass that reaches the staging approval gate
parks there and waits; no stage starts while the gate has no decision; a
recorded decision runs the remaining stages and the cycle reaches its terminal
outcome; and the settled project starts no work of its own afterwards. The
gate is red when a stage repeats, when the cycle returns to its first stage, or
when a settled project starts new work by itself.

No network, Docker daemon, cloud resources or provider model are touched: every
answer of the run is supplied from outside the product. The provider's
peak-hours pause stays in effect for the whole run and the run must still
execute its steps: the pause protects paid model work, and this run spends
nothing at the provider. The temporary home and fixture repository are removed
on exit, and the exit code is non-zero when any gate is red.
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
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel.adopt import adopt_repository  # noqa: E402
from forgel.approvals import awaits_approval, record_approval  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.daemon import project_is_done, project_state, run_once  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger, new_project_id  # noqa: E402
from forgel.model import ScriptedModelClient  # noqa: E402
from forgel.orchestrator import Orchestrator  # noqa: E402
from forgel.planner import plan_project  # noqa: E402
from forgel.state import STAGES  # noqa: E402
from forgel.tasks import get_task  # noqa: E402
import scenario_progress  # noqa: E402

BRIEF = "A tiny local fixture used to smoke-test Forgel on itself."
GOAL = "Add a greeting module to the fixture repository."

# How the fixture says it is prepared and exercised end to end. Neither step is
# a unit-test step: the fixture's own repository gate owns those.
PREPARE = 'python -c "print(\'prepared\')"'
EXERCISE = 'python -c "print(\'e2e\')"'

# The stages one cycle starts before its gate: the pass that reaches the gate
# starts its stage and parks there. After a recorded decision the remaining
# stages run, starting with the gate stage that was parked.
UNTIL_THE_GATE = list(STAGES[: STAGES.index("done")])
AFTER_THE_GATE = list(STAGES[STAGES.index("approval") :])

PLAN = {
    "notes": "One small task; the approval gate must still need a human.",
    "repositories": [],
    "tasks": [
        {
            "title": "Add a greeting module",
            "summary": "Add a small greeting module to the fixture.",
            "repo_id": "main",
            "depends_on": [],
        }
    ],
}

SPEC = {
    "problem": "The fixture has no greeting module.",
    "outcome": "The fixture offers a short greeting and its test command stays green.",
    "scope": ["Offer a short greeting from the fixture."],
    "non_goals": [],
    "requirements": [
        "The fixture offers a short greeting message.",
    ],
    "acceptance": [
        "The fixture offers a short greeting and its test command stays green.",
    ],
    "constraints": ["Python standard library only."],
    "assumptions": [],
    "risks": [],
    "checks": [
        {
            "criterion": "The gate command exits 0",
            "verification": "command",
            "command": ["python", "-c", "print('ok')"],
        }
    ],
    "test_command": ["python", "--version"],
}

CRITIC = {"sufficient": True, "findings": []}

AGENT_WRITE = {
    "action": "write_file",
    "path": "greeting.py",
    "content": 'print("hello from the fixture")\n',
}
AGENT_DONE = {
    "action": "done",
    "summary": "added the greeting module and confirmed the fixture test",
    "test_command": ["python", "--version"],
}
REVIEW = {
    "verdict": "pass",
    "summary": "The tiny change meets every explicit requirement.",
    "requirements": [
        {
            "requirement": "The fixture offers a short greeting.",
            "verdict": "pass",
            "note": "The agent added it and the runtime committed the change.",
        }
    ],
    "blocking": [],
}
GATE_AGREE = {
    "decision": "agree",
    "reason": "The review result is correct.",
    "errors": [],
    "findings": [],
}


class GateError(RuntimeError):
    """The self-hosting pipeline could not be driven to the gate."""


class StageWatch:
    """Record every stage the engine starts, in the order it starts it.

    Each recorded stage is called through to the engine's own implementation,
    so the watch observes the work of the real pipeline without replacing it.
    A stage that runs again after it completed repeats the work while the
    ledger keeps one row for it, so only the started stage is evidence.
    """

    def __init__(self) -> None:
        self.started: list[str] = []
        self._saved: dict[str, object] = {}

    def __enter__(self) -> "StageWatch":
        for stage in STAGES:
            name = f"stage_{stage}"
            original = getattr(Orchestrator, name)
            self._saved[name] = original

            def observed(
                orchestration: Orchestrator,
                project: dict,
                _stage: str = stage,
                _original: object = original,
            ) -> list[str]:
                self.started.append(_stage)
                return _original(orchestration, project)  # type: ignore[operator]

            setattr(Orchestrator, name, observed)
        return self

    def __exit__(self, *_exc: object) -> None:
        for name, original in self._saved.items():
            setattr(Orchestrator, name, original)

    def since(self, mark: int) -> list[str]:
        return self.started[mark:]


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


def _make_fixture(root: Path) -> None:
    """A small local git repository the smoke test can adopt."""

    root.mkdir(parents=True)
    (root / "README.md").write_text(
        "# Fixture\n\nA local fixture repository for the self-hosting smoke.\n",
        encoding="utf-8",
    )
    # The accepted contract declares how the project is built, prepared and
    # exercised end to end. Unit tests belong to the repository's own gate, so
    # the fixture declares no unit-test step and must still be adopted and
    # planned.
    (root / "environment.yaml").write_text(
        "image: python:3.12-slim\n"
        "setup:\n"
        "  - '" + PREPARE + "'\n"
        "e2e:\n"
        "  - '" + EXERCISE + "'\n",
        encoding="utf-8",
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(
        root,
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = root.parent / "fixture-origin.git"
    _git(
        root.parent,
        "init",
        "--bare",
        "-q",
        "-b",
        "main",
        str(origin),
    )
    _git(root, "remote", "add", "origin", str(origin))
    if (root / ".git" / "HEAD").exists():
        return
    raise GateError(f"the fixture is not a git repository: {root}")


def _responses() -> list[str]:
    return [
        json.dumps(PLAN),
        json.dumps(SPEC),
        json.dumps(CRITIC),
        json.dumps(AGENT_WRITE),
        json.dumps(AGENT_DONE),
        json.dumps({"commit": ["greeting.py", ".gitignore"], "revert": [], "ignore": [], "escalate": []}),
        json.dumps(REVIEW),
        json.dumps(GATE_AGREE),
    ]


def _drive(settings: Settings, ledger: Ledger, client: ScriptedModelClient) -> None:
    run_once(settings, ledger, log=lambda _message: None, client=client)


def completed_stages(ledger: Ledger, project_id: str, generation: int) -> list[str]:
    """The stages the cycle recorded as completed, in the order it recorded them."""

    return [
        event["stage"]
        for event in ledger.events(project_id, generation)
        if event["stage"] in STAGES and event["status"] == "completed"
    ]


def run_task_gate(
    settings: Settings,
    ledger: Ledger,
    client: ScriptedModelClient,
    checks: list[tuple[str, bool, str]],
) -> None:
    """Drive the fixture task once; append each gate result to ``checks``."""

    _make_fixture(settings.home / "fixture")
    adopted = adopt_repository(
        settings,
        ledger,
        str(settings.home / "fixture"),
        brief=BRIEF,
        name="selfhost",
    )
    project = ledger.get_project(adopted.project_id)
    if project is None:
        raise GateError("the adopted project is missing from the ledger")
    layout = ProjectLayout.detect(project["workspace"])

    plan = plan_project(
        settings,
        ledger,
        project,
        GOAL,
        client=client,
        log=lambda _m: None,
    )
    checks.append(("a milestone was planned", bool(plan.tasks), str(len(plan.tasks))))
    if not plan.tasks:
        return

    processed = run_once(settings, ledger, log=lambda _m: None, client=client)
    checks.append(
        ("the daemon ran the task", bool(processed), str(processed))
    )

    task_id = str(plan.tasks[0]["task_id"])
    stored = get_task(layout, task_id) or {}
    result = dict(stored.get("result") or {})
    status = str(stored.get("status") or "")
    qa = dict(result.get("qa") or {})
    review = dict(result.get("review") or {})
    acceptance = dict(result.get("acceptance") or {})
    checkpoint = ledger.checkpoint(str(project["id"]))

    mode = os.environ.get("FORGEL_MODEL_MODE", "").strip().lower()
    checks.extend(
        [
            ("FORGEL_MODEL_MODE=script", mode == "script", mode),
            (
                "the task completed after its green review",
                status == "done",
                status,
            ),
            ("task QA passed", qa.get("status") == "pass", str(qa.get("status"))),
            (
                "task review passed",
                review.get("status") == "pass",
                str(review.get("status")),
            ),
            (
                "there is no separate acceptance record",
                not acceptance,
                str(acceptance),
            ),
            (
                "the project never reached done",
                checkpoint != "done",
                str(checkpoint),
            ),
        ]
    )


def run_pipeline_gate(
    settings: Settings,
    ledger: Ledger,
    client: ScriptedModelClient,
    checks: list[tuple[str, bool, str]],
) -> None:
    """Drive one project through a whole cycle; append each result to ``checks``."""

    project_id = new_project_id("selfhost-pipeline")
    ledger.create_project(
        project_id,
        "selfhost-pipeline",
        "A project the self-hosting gate drives through one cycle of the pipeline.",
        str(settings.projects_dir / project_id),
    )

    with StageWatch() as watch:
        _drive(settings, ledger, client)
        parked = ledger.checkpoint(project_id)
        checks.append(
            (
                "one pass reaches the staging approval gate",
                parked == "approval",
                str(parked),
            )
        )
        checks.append(
            (
                "every stage up to the gate started once, in order",
                watch.started == UNTIL_THE_GATE,
                ", ".join(watch.started),
            )
        )

        mark = len(watch.started)
        _drive(settings, ledger, client)
        _drive(settings, ledger, client)
        waiting = watch.since(mark)
        checks.append(
            (
                "waiting at the gate starts no stage",
                waiting == [],
                ", ".join(waiting),
            )
        )
        checks.append(
            (
                "the project stays parked without a decision",
                awaits_approval(ledger, project_id)
                and not ledger.has_completed(project_id, "approval", 1),
                str(ledger.checkpoint(project_id)),
            )
        )

        record_approval(
            ledger,
            project_id,
            scope="staging",
            actor="self-hosting gate",
        )
        mark = len(watch.started)
        _drive(settings, ledger, client)
        resumed = watch.since(mark)
        checks.append(
            (
                "a recorded decision runs the remaining stages",
                resumed == AFTER_THE_GATE,
                ", ".join(resumed),
            )
        )

        cycle = completed_stages(ledger, project_id, 1)
        checks.append(
            (
                "each stage of the cycle completed once, in order",
                cycle == list(STAGES),
                ", ".join(cycle),
            )
        )
        checks.append(
            (
                "the cycle never returned to its first stage",
                cycle.count("intake") == 1 and len(cycle) == len(set(cycle)),
                str(cycle.count("intake")),
            )
        )
        checks.append(
            (
                "the run ended green at the cycle's outcome",
                ledger.has_completed(project_id, "done", 1),
                str(ledger.checkpoint(project_id)),
            )
        )

        mark = len(watch.started)
        _drive(settings, ledger, client)
        _drive(settings, ledger, client)
        settled = watch.since(mark)
        checks.append(
            (
                "a settled project starts no stage on its own",
                settled == [],
                ", ".join(settled),
            )
        )
        project = ledger.get_project(project_id)
        outcome = (
            project_state(ledger, dict(project)) if project is not None else ""
        )
        checks.append(
            (
                "a settled project reports the outcome it reached",
                outcome == "done" and project_is_done(ledger, project_id),
                outcome,
            )
        )


def run_gate(home: Path, checks: list[tuple[str, bool, str]]) -> None:
    """Drive the self-hosting gates once; append each result to ``checks``."""

    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        # The provider's pause is in effect for the whole run; the answers of
        # this run come from outside the product, so no step may be held.
        peak_policy="off_peak",
        peak_hours="0-24",
        task_qa=True,
        task_review=True,
    )
    ledger = Ledger(settings.db_path)
    try:
        client = ScriptedModelClient(_responses())
        run_task_gate(settings, ledger, client, checks)
        run_pipeline_gate(settings, ledger, ScriptedModelClient([]), checks)
    finally:
        ledger.close()


def report(checks: list[tuple[str, bool, str]], failure: str = "") -> int:
    """Print every judged step and return the run's exit code.

    The run is green only when it judged at least one step and every one of
    them passed; a step that failed, or a crash before a step was judged,
    makes the run red.
    """

    print("=== SELF-HOSTING E2E ===")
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
        print("FAIL self-hosting gate is red: " + ", ".join(failed))
        return 1
    print("PASS self-hosting gate is green: every stage once, then settled")
    return 0


def main() -> int:
    home = Path(tempfile.mkdtemp(prefix="forgel-selfhost-e2e-"))
    checks: list[tuple[str, bool, str]] = []
    failure = ""
    test = f"{Path(__file__).name}::self_hosting"
    scenario_progress.start(test)
    try:
        run_gate(home, checks)
    except Exception as exc:  # noqa: BLE001 - report the failure, never crash
        failure = f"{type(exc).__name__}: {exc}"
    finally:
        shutil.rmtree(home, ignore_errors=True)
    scenario_progress.finish(
        test,
        not failure and bool(checks) and all(ok for _n, ok, _d in checks),
    )
    return report(checks, failure)


if __name__ == "__main__":
    raise SystemExit(main())
