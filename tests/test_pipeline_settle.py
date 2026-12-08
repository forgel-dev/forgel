"""A cycle of pipeline work runs each stage once and then settles.

The staging approval gate stays a hard stop: without a recorded decision the
remaining stages do not run, and a project that reached its outcome starts no
work on its own until the owner asks for more.

The evidence is the stage the engine actually started, not only the stage it
recorded: a stage that runs again after it completed would repeat the work
while the ledger silently keeps one row for it.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from forgel.approvals import awaits_approval, record_approval
from forgel.config import Settings
from forgel.daemon import project_is_done, project_state, run_daemon
from forgel.ledger import Ledger, new_project_id
from forgel.orchestrator import Orchestrator
from forgel.state import STAGES
from forgel.sync import sync_project

REPO_ROOT = Path(__file__).resolve().parents[1]

# The stages one cycle starts before the gate: the pass that reaches the gate
# starts its stage and parks there. After a recorded decision the remaining
# stages run, starting with the gate stage that was parked.
UNTIL_THE_GATE = list(STAGES[: STAGES.index("done")])
AFTER_THE_GATE = list(STAGES[STAGES.index("approval") :])


class StageWatch:
    """Record every stage the engine starts, in the order it starts it.

    Each recorded stage is called through to the engine's own implementation,
    so the watch observes the work without replacing it.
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


def completed_stages(ledger: Ledger, project_id: str, generation: int) -> list[str]:
    return [
        event["stage"]
        for event in ledger.events(project_id, generation)
        if event["stage"] in STAGES and event["status"] == "completed"
    ]


class PipelineCycleTest(unittest.TestCase):
    def _settings(self, tmp: str) -> Settings:
        return Settings(
            home=Path(tmp),
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )

    def _project(self, settings: Settings) -> tuple[Ledger, str]:
        ledger = Ledger(settings.db_path)
        self.addCleanup(ledger.close)
        project_id = new_project_id("hello-web")
        ledger.create_project(
            project_id,
            "hello-web",
            "A minimal web app with an index page and a health check.",
            str(settings.projects_dir / project_id),
        )
        return ledger, project_id

    @staticmethod
    def _drive(settings: Settings, ledger: Ledger) -> None:
        run_daemon(settings, ledger, once=True, log=lambda _message: None)

    def test_the_cycle_runs_each_stage_once_and_settles(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger, project_id = self._project(settings)

            with StageWatch() as watch:
                self._drive(settings, ledger)
                self.assertEqual(watch.started, UNTIL_THE_GATE)
                self.assertTrue(awaits_approval(ledger, project_id))
                self.assertFalse(ledger.has_completed(project_id, "done", 1))

                mark = len(watch.started)
                record_approval(ledger, project_id, scope="staging", actor="test")
                self._drive(settings, ledger)

                self.assertEqual(watch.since(mark), AFTER_THE_GATE)

            self.assertTrue(project_is_done(ledger, project_id))
            self.assertEqual(ledger.checkpoint_state(project_id), ("done", 1))
            self.assertEqual(completed_stages(ledger, project_id, 1), list(STAGES))

    def test_waiting_at_the_gate_starts_no_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger, project_id = self._project(settings)

            with StageWatch() as watch:
                self._drive(settings, ledger)
                parked = len(watch.started)

                for _ in range(3):
                    self._drive(settings, ledger)
                # A direct drive of the pipeline starts nothing either, and
                # reports where the project is parked.
                parked_result = Orchestrator(settings, ledger).run(project_id)
                parked_gate = parked_result.get("approval_required", {})

                self.assertEqual(watch.since(parked), [])
                self.assertEqual(parked_gate.get("scope"), "staging")
                self.assertEqual(parked_gate.get("decision"), "pending")

            self.assertEqual(ledger.checkpoint_state(project_id), ("approval", 1))
            self.assertTrue(awaits_approval(ledger, project_id))
            self.assertFalse(ledger.has_completed(project_id, "approval", 1))
            self.assertFalse(project_is_done(ledger, project_id))
            self.assertEqual(
                project_state(ledger, dict(ledger.get_project(project_id))),
                "awaiting staging approval",
            )

    def test_repeated_activity_after_settling_starts_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger, project_id = self._project(settings)

            self._drive(settings, ledger)
            record_approval(ledger, project_id, scope="staging", actor="test")
            self._drive(settings, ledger)
            settled = completed_stages(ledger, project_id, 1)

            with StageWatch() as watch:
                for _ in range(3):
                    self._drive(settings, ledger)
                # A direct drive of a settled project settles it the same way.
                Orchestrator(settings, ledger).run(project_id)

                self.assertEqual(watch.started, [])

            self.assertEqual(completed_stages(ledger, project_id, 1), settled)
            self.assertEqual(ledger.checkpoint_state(project_id), ("done", 1))
            self.assertTrue(project_is_done(ledger, project_id))
            self.assertEqual(
                project_state(ledger, dict(ledger.get_project(project_id))),
                "done",
            )

    def test_settling_does_not_block_requested_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger, project_id = self._project(settings)

            self._drive(settings, ledger)
            record_approval(ledger, project_id, scope="staging", actor="test")
            self._drive(settings, ledger)
            self.assertTrue(project_is_done(ledger, project_id))

            workspace = Path(dict(ledger.get_project(project_id))["workspace"])
            result = sync_project(
                workspace, ledger, project_id, from_stage="review", force=True
            )
            self.assertTrue(result["started"])
            self.assertEqual(result["generation"], 2)

            with StageWatch() as watch:
                self._drive(settings, ledger)
                self.assertEqual(
                    watch.started,
                    list(STAGES[STAGES.index("review") : STAGES.index("done")]),
                )
            self.assertTrue(awaits_approval(ledger, project_id))

            record_approval(ledger, project_id, scope="staging", actor="test")
            with StageWatch() as watch:
                self._drive(settings, ledger)
                self.assertEqual(watch.started, AFTER_THE_GATE)

            self.assertEqual(ledger.checkpoint_state(project_id), ("done", 2))
            self.assertEqual(
                completed_stages(ledger, project_id, 2),
                list(STAGES[STAGES.index("review") :]),
            )
            self.assertEqual(completed_stages(ledger, project_id, 1), list(STAGES))

    def test_the_pipeline_settles_only_after_a_recorded_decision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = self._settings(tmp)
            ledger, project_id = self._project(settings)

            self._drive(settings, ledger)
            for _ in range(3):
                self._drive(settings, ledger)
            self.assertFalse(ledger.has_completed(project_id, "done", 1))

            record_approval(ledger, project_id, scope="staging", actor="test")
            self._drive(settings, ledger)

            self.assertTrue(ledger.has_completed(project_id, "done", 1))
            stages = completed_stages(ledger, project_id, 1)
            self.assertEqual(stages.count("intake"), 1)
            self.assertEqual(sorted(stages), sorted(STAGES))


if __name__ == "__main__":
    unittest.main()
