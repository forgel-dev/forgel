from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

from forgel.adopt import adopt_repository
from forgel.approvals import record_approval
from forgel.config import Settings
from forgel.context_window import ContextWindow, Item, page_text
from forgel.environment import Environment, command_argv, load_environment
from forgel.ledger import Ledger, new_project_id
from forgel.layout import ProjectLayout
from forgel.model import ModelMessage
from forgel.model_adapters import project_policy
from forgel.orchestrator import Orchestrator, StageError
from forgel.project_config import load_project_config
from forgel.sync import reconcile_project, sync_project
from tests import github_support

REPO_ROOT = Path(__file__).resolve().parents[1]


def _driver(name: str) -> Any:
    """Load one e2e driver in-process, the way its own run starts it."""

    path = REPO_ROOT / "tests" / "e2e" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"forgel_e2e_{name}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def approve_and_run(
    orchestrator: Orchestrator, ledger: Ledger, project_id: str
) -> None:
    """Satisfy the staging gate and let the pipeline close the iteration."""

    generation = ledger.current_generation(project_id)
    record_approval(
        ledger,
        project_id,
        scope="staging",
        actor="test",
        notes=f"generation {generation}",
    )
    orchestrator.run(project_id)


class DeclaredE2ETest(unittest.TestCase):
    """The environment contract declares the program e2e commands.

    Unit tests and the end-to-end gates are separate: the gates are run by
    the task that changes their surface and, once, by the release audit; the
    unit suite only checks that the contract still declares them.
    """

    def test_the_declared_e2e_commands_are_present(self) -> None:
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        self.assertTrue(environment.e2e)
        scripts = set()
        for command in environment.e2e:
            argv = command_argv(command)
            self.assertTrue(argv)
            for item in argv:
                if item.endswith(".py"):
                    scripts.add(Path(item).name)
                    self.assertTrue(
                        (REPO_ROOT / item).is_file(),
                        f"declared e2e script is missing: {item}",
                    )
        for name in (
            "run_self_hosting_e2e.py",
            "run_client_e2e.py",
            "run_session_e2e.py",
            "run_release_session_e2e.py",
            "run_terminal_e2e.py",
            "run_client_terminal_e2e.py",
            "run_daemon_api_e2e.py",
            "run_planner_gates_native_e2e.py",
        ):
            if name == "run_terminal_e2e.py":
                continue
            self.assertIn(name, scripts)


class NativeGateScenarioTest(unittest.TestCase):
    """The quality-check and completeness-decision scenarios are declared."""

    def test_the_two_gate_scenarios_are_declared_in_the_contract(self) -> None:
        environment = load_environment(ProjectLayout.detect(REPO_ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared = {
            name
            for _command, names in environment.e2e_scenarios
            for name in names
        }
        for name in ("quality_check_verdict", "completeness_decision"):
            self.assertIn(name, declared)

    def test_the_driver_selects_the_two_gate_scenarios_in_order(self) -> None:
        driver = _driver("run_planner_gates_native_e2e")
        self.assertIn("quality_check_verdict", driver.SCENARIOS)
        self.assertIn("completeness_decision", driver.SCENARIOS)
        self.assertEqual(
            driver.scenario_selection(
                "quality_check_verdict,completeness_decision"
            ),
            ["quality_check_verdict", "completeness_decision"],
        )
        with self.assertRaises(Exception):
            driver.scenario_selection("unknown")


class EndToEndTest(unittest.TestCase):
    def test_pipeline_reaches_done(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = Settings(
                home=Path(tmp),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)

            project_id = new_project_id("hello-web")
            workspace = settings.projects_dir / project_id
            ledger.create_project(
                project_id,
                "hello-web",
                "A minimal web app with an index page and a health check.",
                str(workspace),
            )

            orchestrator = Orchestrator(settings, ledger)
            result = orchestrator.run(project_id)

            self.assertEqual(ledger.checkpoint(project_id), "approval")
            self.assertEqual(
                result["approval_required"]["scope"], "staging"
            )
            self.assertTrue((workspace / "staging.json").exists())

            approve_and_run(orchestrator, ledger, project_id)

            self.assertEqual(ledger.checkpoint(project_id), "done")
            self.assertTrue((workspace / "program.yaml").exists())
            self.assertTrue((workspace / "lock.json").exists())
            self.assertTrue((workspace / "staging.json").exists())
            self.assertTrue(
                (workspace / "docs/program/iterations/1/close.md").exists()
            )
            self.assertTrue(
                (workspace / "docs/program/complexity/report.md").exists()
            )
            self.assertTrue(
                (workspace / "docs/program/acceptance/0001_hello-web.md").exists()
            )
            self.assertTrue((workspace / "api/app.py").exists())
            self.assertTrue((workspace / "web/index.html").exists())
            self.assertTrue((workspace / "e2e/check.py").exists())
            self.assertTrue((workspace / "Dockerfile").exists())
            self.assertTrue((workspace / "docker/docker-compose.qa.yml").exists())
            self.assertTrue((workspace / "qa/runner.mjs").exists())
            self.assertTrue((workspace / "qa/scenarios/hello_web.mjs").exists())
            self.assertTrue((workspace / "FORGEL.md").exists())
            self.assertTrue((workspace / "AGENTS.md").exists())
            self.assertTrue((workspace / "forgel.toml").exists())
            config = (workspace / "forgel.toml").read_text(encoding="utf-8")
            self.assertIn('name = "hello-web"', config)
            self.assertIn('recipe = "hello-web@0.1.0"', config)
            self.assertIn("[release]", config)
            self.assertIn("auto_patch = false", config)
            self.assertIn("propose_minor = false", config)
            self.assertIn("[refactoring]", config)
            self.assertIn("budget_percent = 10", config)
            self.assertTrue(
                (workspace / "docs/program/jurisdiction/profile.json").exists()
            )
            self.assertTrue(
                (workspace / "docs/program/jurisdiction/requirements.md").exists()
            )
            self.assertTrue(
                (workspace / "docs/program/jurisdiction/compliance.md").exists()
            )
            self.assertTrue(
                (workspace / "docs/program/jurisdiction/disclaimer.md").exists()
            )

            profile = json.loads(
                (workspace / "docs/program/jurisdiction/profile.json").read_text(
                    encoding="utf-8"
                )
            )
            self.assertEqual(profile["id"], "ru")
            self.assertEqual(profile["status"], "draft")
            self.assertEqual(profile["legal_review_status"], "draft")
            self.assertTrue(profile["production_allowed"])
            self.assertTrue(profile["acknowledgement_required"])

            lock = json.loads((workspace / "lock.json").read_text(encoding="utf-8"))
            self.assertEqual(lock["jurisdiction"]["status"], "draft")
            self.assertTrue(lock["jurisdiction"]["production_allowed"])
            self.assertTrue(lock["jurisdiction"]["acknowledgement_required"])

            qa = (workspace / "docs/program/qa-report.md").read_text(encoding="utf-8")
            self.assertIn("**Verdict:** PASS", qa)
            self.assertIn("**Runtime:** local", qa)
            self.assertIn("SUMMARY: 4/4 checks passed", qa)

            acceptance = (
                workspace / "docs/program/acceptance/0001_hello-web.md"
            ).read_text(encoding="utf-8")
            self.assertIn("**Verdict:** PASS", acceptance)

    def test_resume_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = Settings(
                home=Path(tmp),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)

            project_id = new_project_id("hello-web")
            workspace = settings.projects_dir / project_id
            ledger.create_project(project_id, "hello-web", "A minimal web app.", str(workspace))

            orchestrator = Orchestrator(settings, ledger)
            orchestrator.run(project_id)
            approve_and_run(orchestrator, ledger, project_id)
            first_events = len(ledger.events(project_id))
            orchestrator.run(project_id)
            self.assertEqual(len(ledger.events(project_id)), first_events)
            self.assertEqual(ledger.checkpoint(project_id), "done")

    def test_sync_starts_new_generation_after_external_edit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = Settings(
                home=Path(tmp),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)

            project_id = new_project_id("hello-web")
            workspace = settings.projects_dir / project_id
            ledger.create_project(
                project_id,
                "hello-web",
                "A minimal web app with an index page and a health check.",
                str(workspace),
            )

            orchestrator = Orchestrator(settings, ledger)
            orchestrator.run(project_id)
            approve_and_run(orchestrator, ledger, project_id)
            self.assertEqual(ledger.checkpoint_state(project_id), ("done", 1))
            self.assertTrue((workspace / ".git").exists())

            index = workspace / "web" / "index.html"
            index.write_text(
                index.read_text(encoding="utf-8") + "\n<!-- external edit -->\n",
                encoding="utf-8",
            )

            result = sync_project(
                workspace, ledger, project_id, from_stage="review"
            )
            self.assertFalse(result["started"])
            self.assertTrue(result["pending"])
            self.assertTrue(
                (workspace / "docs" / "program" / "reconciliation.md").exists()
            )
            with self.assertRaises(StageError):
                orchestrator.run(project_id)

            changes = workspace / "docs" / "program" / "external-changes.md"
            self.assertTrue(changes.exists())
            self.assertIn("web/index.html", changes.read_text(encoding="utf-8"))

            result = reconcile_project(
                workspace,
                ledger,
                project_id,
                decision="accept",
                notes="accepted external edit",
            )
            self.assertTrue(result["started"])
            self.assertEqual(result["generation"], 2)
            self.assertEqual(ledger.checkpoint_state(project_id), ("review", 2))

            spec = (
                workspace
                / "docs"
                / "program"
                / "features"
                / "20261113000000_hello_web.md"
            ).read_text(encoding="utf-8")
            self.assertIn("External Change", spec)

            orchestrator.run(project_id)
            self.assertEqual(
                ledger.checkpoint_state(project_id), ("approval", 2)
            )
            approve_and_run(orchestrator, ledger, project_id)
            self.assertEqual(ledger.checkpoint_state(project_id), ("done", 2))
            for stage in (
                "review",
                "qa",
                "acceptance",
                "audit",
                "approval",
                "done",
            ):
                self.assertTrue(
                    ledger.has_completed(project_id, stage, 2),
                    f"stage {stage} did not run in generation 2",
                )
            self.assertTrue(ledger.has_completed(project_id, "review", 1))

    def test_rollback_restores_the_external_change(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            settings = Settings(
                home=Path(tmp),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
            )
            ledger = Ledger(settings.db_path)
            self.addCleanup(ledger.close)

            project_id = new_project_id("hello-web")
            workspace = settings.projects_dir / project_id
            ledger.create_project(
                project_id, "hello-web", "A minimal web app.", str(workspace)
            )

            orchestrator = Orchestrator(settings, ledger)
            orchestrator.run(project_id)
            approve_and_run(orchestrator, ledger, project_id)

            index = workspace / "web" / "index.html"
            original = index.read_text(encoding="utf-8")
            index.write_text(
                original + "\n<!-- external edit -->\n", encoding="utf-8"
            )

            sync_project(workspace, ledger, project_id, from_stage="review")
            result = reconcile_project(
                workspace,
                ledger,
                project_id,
                decision="rollback",
                notes="revert the external edit",
            )
            self.assertEqual(result["status"], "rolled_back")
            self.assertEqual(index.read_text(encoding="utf-8"), original)

            orchestrator.run(project_id)
            self.assertEqual(
                ledger.checkpoint_state(project_id), ("approval", 2)
            )
            approve_and_run(orchestrator, ledger, project_id)
            self.assertEqual(ledger.checkpoint_state(project_id), ("done", 2))


class ProofRunContractTest(unittest.TestCase):
    """Both proof runs take in the environment contract the product accepts.

    The runs build a fixture that declares how it is built, prepared and
    exercised end to end, and nothing else: a unit-test step is not part of the
    accepted contract. The loader reads the fixture of each run, so a step the
    contract does not accept turns the run red before it judges any step.
    """

    def _contract(self, driver: Any, build: Any) -> Environment:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "fixture"
            build(root)
            environment = load_environment(ProjectLayout.detect(root))
        self.assertIsNotNone(environment, "the fixture contract is not accepted")
        assert environment is not None
        self.assertEqual(environment.setup, (driver.PREPARE,))
        self.assertEqual(environment.e2e, (driver.EXERCISE,))
        return environment

    def test_the_self_hosting_fixture_declares_accepted_steps(self) -> None:
        driver = _driver("run_self_hosting_e2e")
        self._contract(driver, driver._make_fixture)

    def test_the_control_fixture_declares_accepted_steps(self) -> None:
        driver = _driver("run_control_e2e")
        self._contract(driver, driver.make_fixture)

    def test_the_control_scenarios_are_selected_in_any_order(self) -> None:
        driver = _driver("run_control_e2e")
        self.assertEqual(
            driver.scenario_selection(""),
            [
                "control_extraction",
                "acceptance_e2e",
                "long_output_reaches_reading_roles",
            ],
        )
        self.assertIn(
            "long_output_reaches_reading_roles", driver.SCENARIOS
        )
        self.assertIn(
            "long_output_reaches_reading_roles", driver.SCENARIO_RUNNERS
        )
        self.assertEqual(
            driver.scenario_selection(
                "acceptance_e2e,long_output_reaches_reading_roles,"
                "control_extraction"
            ),
            [
                "acceptance_e2e",
                "long_output_reaches_reading_roles",
                "control_extraction",
            ],
        )
        with self.assertRaises(Exception) as raised:
            driver.scenario_selection("unknown")
        self.assertIn("unknown e2e scenario(s): unknown", str(raised.exception))


class LongOutputScenarioJudgementTest(unittest.TestCase):
    """The long-output scenario turns red on each broken property it names."""

    def _observed(self, driver: Any) -> dict[str, Any]:
        expected = "exit code 1\n" + driver._long_output_text()
        pages = driver.command_output.page_count(expected)
        tail_page = page_text(expected, pages)
        paged = ContextWindow(
            [
                Item(
                    "obs-1",
                    "the run observation of this step",
                    expected,
                )
            ]
        ).section("obs-1")
        recall_text = "step 1 [run]\n" + expected
        total_ref = len(recall_text)
        recall_pages = driver.command_output.page_count(recall_text)
        unranged = (
            f"[recall: {total_ref} chars in steps 1..1, "
            f"{recall_pages} page(s)]\n"
            f"[page 1 of {recall_pages}]\n"
            f"{page_text(recall_text, 1)}\n"
            f"[page {recall_pages} of {recall_pages} — the tail]\n"
            f"{page_text(recall_text, recall_pages)}\n"
            "[more exists: request any character range with "
            '{"action": "recall", "from": 1, "count": 1, '
            '"start": <first char>, "end": <last char>}]'
        )
        low = max(1, total_ref - 399)
        high = total_ref
        slice_text = recall_text[low - 1 : high]
        ranged = (
            f"[recall: {total_ref} chars in steps 1..1; showing "
            f"characters {low}..{high} of {total_ref}; request any range "
            'with {"action": "recall"}]\n' + slice_text
        )
        tail_response = (
            f"### obs-1 — step 1 run observation "
            f"(page {pages}/{pages})\n{tail_page}"
        )
        page_two_response = (
            f"### obs-1 — step 1 run observation (page 2/{pages})\n"
            f"{page_text(expected, 2)}"
        )
        handoff_user = (
            "TASK: Run a long failing check\n\n"
            + driver._HANDOFF_MARKER
            + "\n\n## Recent Observations\n- [long observation of "
            f"{len(expected)} chars, {pages} page(s), not copied into this "
            "state; the run record keeps it and any page is read with "
            '{"action": "context_page", "key": "obs-1", '
            '"page": <number>}]'
        )
        system = ModelMessage("system", "system prompt")
        observations = [
            [system, ModelMessage("user", "OBSERVATION:\n" + paged)],
            [system, ModelMessage("user", "OBSERVATION:\n" + tail_response)],
            [system, ModelMessage("user", "OBSERVATION:\n" + unranged)],
            [system, ModelMessage("user", "OBSERVATION:\n" + ranged)],
            [
                system,
                ModelMessage("user", "OBSERVATION:\n" + page_two_response),
            ],
        ]
        actions = [
            {"action": "run", "command": ["python3", "long_failure.py"]},
            {"action": "context_page", "key": "obs-1", "page": pages},
            {"action": "recall", "from": 1, "count": 1},
            {
                "action": "recall",
                "from": 1,
                "count": 1,
                "start": low,
                "end": high,
            },
            {"action": "context_page", "key": "obs-1", "page": 2},
            {"action": "context_page", "key": "obs-1", "page": 3},
        ]
        handoff_user = ModelMessage("user", handoff_user)
        requests = [
            [system, ModelMessage("user", "TASK: Run a long failing check")],
            *observations,
            [system, handoff_user],
            [system, ModelMessage("user", "OBSERVATION:\n" + tail_response)],
        ]
        actions.extend(
            [
                {"action": "context_page", "key": "obs-1", "page": pages},
                {"action": "done", "summary": "finished"},
            ]
        )
        return {
            "model": "deepseek-flash",
            "window": driver.LONG_OUTPUT_WINDOW,
            "requests": requests,
            "actions": actions,
            "status": "done",
            "context_stats": {"sessions": 2, "compactions": 1},
            "transcript_observation": expected,
            "expected_observation": expected,
            "command_runs": 1,
        }

    def _failed(self, checks: list[tuple[str, bool, str]]) -> list[str]:
        return [name for name, ok, _detail in checks if not ok]

    def test_the_valid_recorded_run_passes_every_property(self) -> None:
        driver = _driver("run_control_e2e")
        checks = driver.judge_long_output_scenario(self._observed(driver))
        self.assertTrue(
            all(ok for _name, ok, _detail in checks),
            "\n".join(f"{name}: {detail}" for name, ok, detail in checks if not ok),
        )

    def test_withholding_the_end_of_the_output_fails_named_property(self) -> None:
        driver = _driver("run_control_e2e")
        observed = self._observed(driver)
        shortened = driver.LONG_OUTPUT_TAIL[:-12]
        observed["requests"] = [
            [
                ModelMessage(
                    message.role,
                    message.content.replace(
                        driver.LONG_OUTPUT_TAIL, shortened
                    ),
                )
                for message in request
            ]
            for request in observed["requests"]
        ]
        checks = driver.judge_long_output_scenario(observed)
        failed = self._failed(checks)
        self.assertTrue(
            any("end text" in name or "tail page" in name for name in failed),
            f"failed checks: {failed}",
        )

    def test_handing_the_observation_whole_fails_named_property(self) -> None:
        driver = _driver("run_control_e2e")
        observed = self._observed(driver)
        whole = observed["expected_observation"]
        observed["requests"][1] = [
            observed["requests"][1][0],
            ModelMessage("user", "OBSERVATION:\n" + whole),
        ]
        checks = driver.judge_long_output_scenario(observed)
        failed = self._failed(checks)
        self.assertTrue(
            any("handed whole" in name for name in failed),
            f"failed checks: {failed}",
        )

    def test_oversized_handoff_state_fails_named_property(self) -> None:
        driver = _driver("run_control_e2e")
        observed = self._observed(driver)
        handoff = observed["requests"][6][1]
        observed["requests"][6] = [
            observed["requests"][6][0],
            ModelMessage(
                "user",
                handoff.content
                + "\n"
                + observed["expected_observation"],
            ),
        ]
        checks = driver.judge_long_output_scenario(observed)
        failed = self._failed(checks)
        self.assertTrue(
            any(
                "state handed to the next session" in name
                for name in failed
            ),
            f"failed checks: {failed}",
        )

    def test_a_repeated_handoff_fails_named_property(self) -> None:
        driver = _driver("run_control_e2e")
        observed = self._observed(driver)
        handoff = observed["requests"][6][1]
        observed["requests"][7] = [
            observed["requests"][7][0],
            ModelMessage("user", handoff.content),
        ]
        checks = driver.judge_long_output_scenario(observed)
        failed = self._failed(checks)
        self.assertTrue(
            any("second handoff" in name for name in failed),
            f"failed checks: {failed}",
        )


class ProofRunReportTest(unittest.TestCase):
    """A proof run reports success only when every step it judged passed."""

    def _run(self, driver: Any, checks: list[tuple[str, bool, str]], **kwargs: Any):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            code = driver.report(checks, **kwargs)
        return code, stream.getvalue()

    def test_the_self_hosting_run_is_green_when_every_step_passed(self) -> None:
        driver = _driver("run_self_hosting_e2e")
        code, output = self._run(
            driver,
            [
                ("every stage up to the gate started once, in order", True, ""),
                ("the run ended green at the cycle's outcome", True, "done"),
            ],
        )
        self.assertEqual(code, 0, output)
        self.assertIn("PASS the run ended green at the cycle's outcome", output)
        self.assertIn("self-hosting gate is green", output)

    def test_the_self_hosting_run_is_red_when_a_step_failed(self) -> None:
        driver = _driver("run_self_hosting_e2e")
        code, output = self._run(
            driver,
            [
                ("every stage up to the gate started once, in order", True, ""),
                ("waiting at the gate starts no stage", False, "intake"),
            ],
        )
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL waiting at the gate starts no stage", output)
        self.assertIn("self-hosting gate is red", output)
        self.assertNotIn("self-hosting gate is green", output)

    def test_the_self_hosting_run_is_red_when_it_judged_no_step(self) -> None:
        driver = _driver("run_self_hosting_e2e")
        code, output = self._run(driver, [])
        self.assertEqual(code, 1, output)
        self.assertIn("no gate was evaluated", output)

    def test_the_self_hosting_run_is_red_when_it_crashed(self) -> None:
        driver = _driver("run_self_hosting_e2e")
        code, output = self._run(
            driver, [], failure="PlanningError: environment contract"
        )
        self.assertEqual(code, 1, output)
        self.assertIn("driver crashed", output)

    def test_the_control_run_is_green_when_every_step_passed(self) -> None:
        driver = _driver("run_control_e2e")
        code, output = self._run(
            driver,
            [
                ("the plan is recorded", True, ""),
                ("the release is published", True, ""),
            ],
        )
        self.assertEqual(code, 0, output)
        self.assertIn("PASS the plan is recorded", output)
        self.assertIn("control repository gate is green", output)

    def test_the_control_run_is_red_when_a_step_failed(self) -> None:
        driver = _driver("run_control_e2e")
        code, output = self._run(
            driver,
            [
                ("the plan is recorded", True, ""),
                ("the release is published", False, ""),
            ],
        )
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL the release is published", output)
        self.assertNotIn("control repository gate is green", output)

    def test_the_control_run_is_red_when_it_judged_no_step(self) -> None:
        driver = _driver("run_control_e2e")
        code, output = self._run(driver, [])
        self.assertEqual(code, 1, output)
        self.assertIn("no step was evaluated", output)


class ReleaseSessionResultTest(unittest.TestCase):
    """The release session reports success only when every judged step passed.

    The session's own steps run against the real engine; these cases judge the
    result it reports, so a missing or unexercised behaviour can never leave it
    green.
    """

    def _report(self, checks: list[tuple[str, bool, str]], **kwargs: Any):
        driver = _driver("run_release_session_e2e")
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            code = driver.report(checks, **kwargs)
        return code, stream.getvalue()

    def test_it_is_green_when_every_step_passed(self) -> None:
        code, output = self._report(
            [
                (
                    "a status question is answered with the release, the task "
                    "and the roadmap the engine held at that moment",
                    True,
                    "release and task named",
                ),
                (
                    "a large request is answered with a sizing statement that "
                    "names every release and what it covers, before any plan "
                    "exists",
                    True,
                    "three releases named",
                ),
            ]
        )
        self.assertEqual(code, 0, output)
        self.assertIn("PASS a status question is answered", output)
        self.assertIn("release session e2e is green", output)

    def test_it_is_red_and_names_the_missing_behaviour(self) -> None:
        code, output = self._report(
            [
                (
                    "the owner's request to stop the release is carried out and "
                    "stated, and the release is no longer running",
                    False,
                    "the release is still running",
                ),
                (
                    "a compact request is accepted as one release and records "
                    "no later release",
                    True,
                    "planned as one release",
                ),
            ]
        )
        self.assertEqual(code, 1, output)
        self.assertIn(
            "FAIL the owner's request to stop the release", output
        )
        self.assertIn("the release is still running", output)
        self.assertIn("missing behaviour", output)
        self.assertIn("the owner's request to stop the release", output)
        self.assertNotIn("release session e2e is green", output)

    def test_a_step_that_could_not_be_exercised_leaves_it_red(self) -> None:
        code, output = self._report(
            [
                (
                    "a question about the order in which control passes "
                    "between agents is answered from the project's process "
                    "description",
                    False,
                    "could not be exercised: the session produced no event",
                )
            ]
        )
        self.assertEqual(code, 1, output)
        self.assertIn("could not be exercised", output)
        self.assertNotIn("release session e2e is green", output)

    def test_it_is_red_when_it_judged_no_behaviour(self) -> None:
        code, output = self._report([])
        self.assertEqual(code, 1, output)
        self.assertIn("no behaviour was exercised", output)

    def test_it_is_red_when_the_session_could_not_be_carried_out(self) -> None:
        code, output = self._report(
            [("a status question is answered", True, "")],
            failure="AssertionError: the session produced no event",
        )
        self.assertEqual(code, 1, output)
        self.assertIn("the session could not be carried out", output)
        self.assertIn("the session produced no event", output)
        self.assertNotIn("release session e2e is green", output)

    def test_it_prints_the_recorded_answers_when_it_is_red(self) -> None:
        code, output = self._report(
            [("a status question is answered", False, "")],
            transcript=["> Where does the work stand?\n  r2 completed"],
        )
        self.assertEqual(code, 1, output)
        self.assertIn("what the session answered", output)
        self.assertIn("Where does the work stand?", output)

    def test_it_keeps_the_answers_of_a_green_run_out_of_the_report(self) -> None:
        code, output = self._report(
            [("a status question is answered", True, "")],
            transcript=["> Where does the work stand?\n  r2 completed"],
        )
        self.assertEqual(code, 0, output)
        self.assertNotIn("what the session answered", output)

    def test_a_run_that_stops_after_the_second_task_is_red(self) -> None:
        code, output = self._report(
            [
                (
                    "the first planned task completes through its own checks "
                    "and its independent review",
                    True,
                    "",
                ),
                (
                    "the second planned task completes through its own checks "
                    "and its independent review",
                    True,
                    "",
                ),
                (
                    "the release keeps running after the second planned task "
                    "and takes up the third instead of ending with the second",
                    False,
                    "the release was stopped after the second task",
                ),
                (
                    "the third planned task, the help screen showing what every "
                    "command does, completes through its own checks and its "
                    "independent review after the second",
                    False,
                    "task help-screen is pending",
                ),
            ]
        )
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL the release keeps running after the second", output)
        self.assertIn("FAIL the third planned task", output)
        self.assertIn("the release keeps running after the second", output)
        self.assertIn("the third planned task", output)
        self.assertNotIn("SKIPPED", output)
        self.assertNotIn("release session e2e is green", output)


class ReleaseSessionPlanTest(unittest.TestCase):
    """The scenario's plan holds the three tasks it follows to completion."""

    def setUp(self) -> None:
        self.driver = _driver("run_release_session_e2e")

    def test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen(
        self,
    ) -> None:
        tasks = self.driver.FIRST_PLAN["tasks"]
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[2]["title"], "Add the help screen")
        self.assertIn("every command does", tasks[2]["summary"])
        requests = [task["summary"] for task in tasks]
        self.assertEqual(len(set(requests)), 3)
        self.assertNotIn("every command does", requests[0])
        self.assertNotIn("every command does", requests[1])

    def test_each_planned_task_answers_with_its_own_work(self) -> None:
        planned = self.driver.PLANNED
        self.assertEqual(
            [item["title"] for item in planned],
            [task["title"] for task in self.driver.FIRST_PLAN["tasks"]],
        )
        for key in ("file", "content", "summary"):
            values = [item[key] for item in planned]
            self.assertEqual(len(set(values)), 3, f"each task has its own {key}")

    def test_the_review_verdict_covers_every_acceptance_criterion(self) -> None:
        prompt = (
            "Task specification (`docs/program/specs/x.md`):\n"
            "# Task Spec\n\n## Acceptance Criteria\n\n"
            "- The tool offers the help screen.\n"
            "- Every command is described.\n\n## Work Packages\n\n- one\n"
        )
        verdict = self.driver._review_verdict(prompt)
        self.assertEqual(verdict["verdict"], "pass")
        self.assertEqual(verdict["blocking"], [])
        self.assertEqual(
            [item["requirement"] for item in verdict["requirements"]],
            [
                "The tool offers the help screen.",
                "Every command is described.",
            ],
        )

    def test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for(self) -> None:
        verdict = self.driver._review_verdict(
            "The verdict must cover every acceptance criterion: 3 criteria, "
            "1 covered. Return one requirement entry per criterion."
        )
        self.assertEqual(len(verdict["requirements"]), 3)
        self.assertTrue(
            all(item["verdict"] == "pass" for item in verdict["requirements"])
        )

    def test_the_review_verdict_gate_agrees_with_the_returned_verdict(
        self,
    ) -> None:
        from forgel import verdict_gate

        decision = self.driver._review_gate_decision()
        parsed, error = verdict_gate.decision_from_text(
            json.dumps(decision), finding_count=0
        )
        self.assertEqual(error, "")
        self.assertIsNotNone(parsed)
        assert parsed is not None
        self.assertEqual(parsed["decision"], verdict_gate.GATE_AGREE)
        self.assertTrue(decision["reason"].strip())

    def test_the_owner_message_bridge_answers_the_review_verdict_gate(
        self,
    ) -> None:
        from forgel import verdict_gate

        with tempfile.TemporaryDirectory() as tmp:
            bridge = self.driver.OwnerMessageBridge(Path(tmp), lambda: None)
            system = self.driver.VERDICT_GATE_MARKER + "\njudge the verdict"
            self.assertEqual(bridge._role(system), "verdict_gate")
            raw = bridge._answer(system, "Return the gate JSON now.")
        self.assertIsNotNone(raw)
        parsed, error = verdict_gate.decision_from_text(
            str(raw), finding_count=0
        )
        self.assertEqual(error, "")
        self.assertIsNotNone(parsed)
        assert parsed is not None
        self.assertEqual(parsed["decision"], verdict_gate.GATE_AGREE)


class ReleaseSessionScopeTest(unittest.TestCase):
    """The plan and the audit of a split release work from its own scope.

    Both are judged against the first release and the roadmap of its later
    releases; a whole-request scope would mean the release was judged against
    the owner's full request instead.
    """

    def setUp(self) -> None:
        self.driver = _driver("run_release_session_e2e")

    def _scope(self) -> dict[str, Any]:
        first = self.driver.FIRST_RELEASE
        return {
            "release": {
                "title": first["title"],
                "functionality": first["functionality"],
                "position": 1,
                "count": 3,
            },
            "later": [
                {
                    "title": self.driver.SECOND_RELEASE["title"],
                    "functionality": self.driver.SECOND_RELEASE["functionality"],
                },
                {
                    "title": self.driver.THIRD_RELEASE["title"],
                    "functionality": self.driver.THIRD_RELEASE["functionality"],
                },
            ],
        }

    def _roadmap(self) -> list[dict[str, Any]]:
        return [dict(item) for item in self._scope()["later"]]

    def _plan(self, scope: dict[str, Any]) -> str:
        statement = self.driver.product_layer.scope_statement(scope)
        return (
            "# Release plan r1\n\n"
            f"## Release scope\n\n{statement}\n\n"
            "## Request\n\nThe tool's command palette and later releases\n"
        )

    def test_the_first_release_holds_for_both_the_plan_and_the_audit(
        self,
    ) -> None:
        scope = self._scope()
        facts = self.driver.scope_facts(
            self._plan(scope), scope, self.driver.FIRST_RELEASE, self._roadmap()
        )
        self.assertEqual([key for key, ok in facts.items() if not ok], [])

    def test_a_plan_that_holds_the_whole_request_does_not_hold(self) -> None:
        scope = self._scope()
        plan = (
            "# Release plan r1\n\n## Release scope\n\n"
            "The whole recorded request.\n\n## Request\n\nThe tool\n"
        )
        facts = self.driver.scope_facts(
            plan, scope, self.driver.FIRST_RELEASE, self._roadmap()
        )
        self.assertFalse(facts["the recorded plan states that scope"])
        self.assertFalse(facts["the recorded plan is no whole request"])

    def test_an_audit_scope_of_the_whole_request_does_not_hold(self) -> None:
        facts = self.driver.scope_facts(
            self._plan(self._scope()),
            {},
            self.driver.FIRST_RELEASE,
            self._roadmap(),
        )
        self.assertFalse(
            facts["the release audit judges the release being planned"]
        )
        self.assertFalse(
            facts["the release audit reads the later releases from the roadmap"]
        )

    def test_a_later_release_cannot_stand_in_for_the_first(self) -> None:
        scope = self._scope()
        scope["release"] = {
            "title": self.driver.SECOND_RELEASE["title"],
            "functionality": self.driver.SECOND_RELEASE["functionality"],
            "position": 2,
            "count": 3,
        }
        facts = self.driver.scope_facts(
            self._plan(scope), scope, self.driver.FIRST_RELEASE, self._roadmap()
        )
        self.assertFalse(
            facts["the release audit judges the release being planned"]
        )


class ReleaseSessionUnexercisedStepTest(unittest.TestCase):
    """A step the session cannot exercise fails and names the behaviour."""

    def setUp(self) -> None:
        self.driver = _driver("run_release_session_e2e")

    def test_a_step_that_raises_is_a_failure_naming_it(self) -> None:
        steps = self.driver.Steps()

        def step() -> tuple[bool, str]:
            raise RuntimeError("the session never reached the roadmap")

        with contextlib.redirect_stdout(io.StringIO()):
            ok = steps.run("the roadmap lists the later releases", step)
        self.assertFalse(ok)
        self.assertEqual(len(steps.checks), 1)
        name, passed, detail = steps.checks[0]
        self.assertEqual(name, "the roadmap lists the later releases")
        self.assertFalse(passed)
        self.assertIn("could not be exercised", detail)
        self.assertIn("the session never reached the roadmap", detail)


class ReleaseSessionFixtureTest(unittest.TestCase):
    """The session's own project keeps the provider's peak policy.

    The run's answers come from the local bridge, outside the product, so the
    engine's own rule keeps the run going while the pause protects paid work.
    The fixture must not switch the pause off for the whole project.
    """

    def setUp(self) -> None:
        github_support.isolate_github(self)
        self.driver = _driver("run_release_session_e2e")

    def test_the_fixture_project_keeps_the_provider_policy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "fixture"
            self.driver._fixture(root)
            config = load_project_config(root)
            self.assertEqual(config.models.peak_policy, "off_peak")

    def test_the_fixture_project_policy_overrides_the_runtime_setting(
        self,
    ) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "fixture"
            self.driver._fixture(root)
            settings = Settings(
                home=Path(tmp),
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                peak_policy="always",
            )
            self.assertEqual(project_policy(settings, root), "off_peak")

    def test_the_adopted_fixture_project_keeps_the_provider_policy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            fixture = home / "fixture"
            self.driver._fixture(fixture)
            settings = Settings(
                home=home,
                registry_path=REPO_ROOT / "registry" / "recipes.json",
                templates_path=REPO_ROOT / "src" / "forgel" / "templates",
                jurisdiction_path=REPO_ROOT / "jurisdiction",
                qa_runtime="local",
                sandbox="local",
                peak_policy="off_peak",
            )
            ledger = Ledger(settings.db_path)
            try:
                adopted = adopt_repository(
                    settings,
                    ledger,
                    str(fixture),
                    brief="A small local tool.",
                    name="tool",
                )
                project = ledger.get_project(adopted.project_id)
                self.assertIsNotNone(project)
                layout = ProjectLayout.detect(project["workspace"])
                config = load_project_config(layout.control)
                self.assertEqual(config.models.peak_policy, "off_peak")
                self.assertEqual(
                    project_policy(settings, layout.control), "off_peak"
                )
            finally:
                ledger.close()


class ReleaseSessionDurationObservationTest(unittest.TestCase):
    """A slow state reset is reported as information, never judged."""

    def setUp(self) -> None:
        self.driver = _driver("run_release_session_e2e")

    def test_a_long_state_reset_adds_no_failing_check(self) -> None:
        def runner() -> dict[str, Any]:
            return {
                "checks": [("the scenario behaved", True, "")],
                "signature": {"outcome": "same"},
                "reset_seconds": 1_000_000.0,
                "elapsed": 0.001,
            }

        with mock.patch.object(
            self.driver,
            "SCENARIO_RUNNERS",
            {"first": runner, "second": runner},
        ), mock.patch.object(
            self.driver, "scenario_progress", mock.Mock()
        ):
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                checks, failure, _transcript = self.driver._run_scenarios(
                    ["first", "second"]
                )
        self.assertEqual(failure, "")
        self.assertTrue(checks)
        self.assertTrue(all(ok for _name, ok, _detail in checks))
        self.assertFalse(
            any(
                word in name.lower()
                for name, _ok, _detail in checks
                for word in ("reset", "duration", "budget", "share")
            )
        )
        self.assertIn("observation only", stream.getvalue())


if __name__ == "__main__":
    unittest.main()
