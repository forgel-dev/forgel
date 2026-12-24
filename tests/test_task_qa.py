from __future__ import annotations

import os
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forgel import command_output
from forgel.artifacts import write_text
from forgel.capabilities import Capability
from forgel.config import Settings
from forgel.environment import Environment, render_environment
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.task_qa import _run_local, run_task_qa
from forgel.tasks import create_task, get_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]


class TaskQATest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            task_qa=True,
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings,
            self.ledger,
            "QA demo",
            "A demo project.",
            mode="brownfield",
        )
        self.project = self.ledger.get_project(self.project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        set_entries(
            self.layout,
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
        (self.layout.repo_path("main")).mkdir(parents=True)

    def _task(
        self, test_command: list[str], e2e: list[str] | None = None
    ) -> dict:
        task = create_task(
            self.layout,
            "Do work",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=test_command,
        )
        update_task(
            self.layout,
            task["id"],
            status="done",
            e2e=[
                {"command": command, "scenarios": []}
                for command in (e2e or [])
            ],
        )
        return task

    def test_documentation_only_task_skips_executable_checks(self) -> None:
        task = self._task(
            ["python", "-c", "raise SystemExit(1)"]
        )
        update_task(
            self.layout,
            task["id"],
            result={
                "files_changed": ["README.md"],
                "summary": "documented",
            },
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "skipped")
        self.assertEqual(result.runtime, "documentation-only")
        self.assertEqual(result.commands, [])

    def test_local_checks_do_not_inherit_forgel_environment(self) -> None:
        argv = [
            sys.executable,
            "-c",
            "import os; print(os.environ.get("
            "'FORGEL_MODEL_API_KEY', 'MISSING'))",
        ]
        check = {"command": shlex.join(argv)}
        with patch.dict(
            os.environ, {"FORGEL_MODEL_API_KEY": "secret"}, clear=False
        ):
            results = _run_local(
                self.layout, None, "main", [check]
            )
        _check, code, output = results[0]
        self.assertEqual(code, 0)
        self.assertIn("MISSING", output)
        self.assertNotIn("secret", output)

    def _environment(
        self, e2e: tuple[str, ...] = ()
    ) -> None:
        write_text(
            self.layout.control / "environment.yaml",
            render_environment(
                Environment(
                    image="python:3.12-slim",
                    e2e=e2e,
                )
            ),
        )

    def _add_code_repo(
        self, depends_on: list[str] | None = None
    ) -> Path:
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                },
                {
                    "id": "code",
                    "role": "application",
                    "provider": "local",
                    "url": "",
                    "depends_on": list(depends_on or []),
                },
            ],
        )
        repo = self.layout.repo_path("code")
        repo.mkdir(parents=True, exist_ok=True)
        return repo

    def test_task_checks_run_in_the_task_repository(self) -> None:
        code = self._add_code_repo()
        task = create_task(
            self.layout,
            "Client change",
            ["Do it"],
            ["It is done"],
            repo_id="code",
            test_command=[
                "python",
                "-c",
                "from pathlib import Path; "
                "Path('task.marker').write_text('task')",
            ],
        )
        update_task(self.layout, task["id"], status="done")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertTrue((code / "task.marker").exists())
        self.assertFalse((self.layout.root / "task.marker").exists())
        by_criterion = {item["criterion"]: item for item in result.checks}
        self.assertEqual(
            by_criterion["task test command"]["workdir"], str(code)
        )
        self.assertEqual(by_criterion["task test command"]["repo"], "code")

    def test_a_task_module_check_runs_in_the_task_repository(self) -> None:
        code = self._add_code_repo()
        tests = code / "tests"
        tests.mkdir()
        (tests / "__init__.py").write_text("", encoding="utf-8")
        (tests / "test_cli.py").write_text(
            "import unittest\n"
            "\n"
            "class ClientTest(unittest.TestCase):\n"
            "    def test_client(self):\n"
            "        self.assertTrue(True)\n",
            encoding="utf-8",
        )
        task = create_task(
            self.layout,
            "Client change",
            ["Do it"],
            ["It is done"],
            repo_id="code",
            test_command=[
                "python",
                "-m",
                "unittest",
                "tests.test_cli",
            ],
        )
        update_task(self.layout, task["id"], status="done")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertNotIn("ModuleNotFoundError", result.output)

    def test_an_e2e_failure_returns_to_the_coder(self) -> None:
        self._environment(
            e2e=("python -c \"import sys; sys.exit(4)\"",),
        )
        task = self._task(
            [], e2e=["python -c \"import sys; sys.exit(4)\""]
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        self.assertEqual(result.failure_kind, "check")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["failure"]["kind"], "check"
        )
        e2e = next(
            item
            for item in stored["result"]["qa"]["checks"]
            if item["scope"] == "e2e"
        )
        self.assertEqual(e2e["verdict"], "fail")

    def test_a_failing_declared_step_is_still_a_failure(self) -> None:
        """A contract without a unit-test step keeps its own steps real.

        The task declares no unit-test step; its result is judged on the step
        the project declares. That step fails, so the task fails with the
        step's own exit code instead of passing for lack of anything to run.
        """

        command = 'python -c "import sys; sys.exit(5)"'
        self._environment(e2e=(command,))
        task = self._task([], e2e=[command])
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail", result.output)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        check = next(
            item
            for item in stored["result"]["qa"]["checks"]
            if item["scope"] == "e2e"
        )
        self.assertEqual(check["verdict"], "fail")
        self.assertEqual(check["exit_code"], 5)
        self.assertNotIn(check["verdict"], {"skipped", "pass"})

    def _git_repo(self) -> Path:
        repo = self.layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["git", "init", "-q"], cwd=repo, check=True
        )
        (repo / "README.md").write_text("repo\n", encoding="utf-8")
        subprocess.run(
            ["git", "add", "-A"], cwd=repo, check=True
        )
        subprocess.run(
            [
                "git",
                "-c",
                "user.name=T",
                "-c",
                "user.email=t@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            ],
            cwd=repo,
            check=True,
        )
        return repo

    def test_the_task_own_uncommitted_files_fail_qa_as_code(self) -> None:
        repo = self._git_repo()
        (repo / "work.py").write_text("value = 1\n", encoding="utf-8")
        task = self._task([])
        update_task(
            self.layout,
            task["id"],
            result={"files_changed": ["work.py"]},
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        self.assertEqual(result.failure_kind, "code")
        self.assertIn("work.py", result.output)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["result"]["failure"]["kind"], "code")

    def test_a_missing_mobile_e2e_fails(self) -> None:
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "mobile",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        self._environment(
            e2e=("python -c \"print('e2e')\"",),
        )
        task = self._task(
            [], e2e=["python -c \"print('e2e')\""]
        )
        missing = Capability(
            "mobile-simulator",
            False,
            "no simulator",
            "install one",
        )
        with patch(
            "forgel.task_qa.capabilities.unavailable",
            return_value=[missing],
        ):
            result = run_task_qa(
                self.settings,
                self.ledger,
                self.project,
                task,
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "fail", result.output)
        self.assertEqual(result.failure_kind, "environment")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        skipped = [
            item
            for item in stored["result"]["qa"]["checks"]
            if item["verdict"] == "skipped"
        ]
        self.assertTrue(skipped)
        self.assertTrue(
            any("install one" in item["output"] for item in skipped)
        )
        self.assertEqual(
            stored["result"]["failure"]["kind"], "environment"
        )

    def test_the_project_flag_skips_e2e_and_keeps_the_task_green(self) -> None:
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "mobile",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        self._environment(
            e2e=("python -c \"import sys; sys.exit(3)\"",),
        )
        (self.layout.control / "forgel.toml").write_text(
            "[e2e]\nenabled = false\n", encoding="utf-8"
        )
        task = self._task([])
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "skipped", result.output)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        e2e = [
            item
            for item in stored["result"]["qa"]["checks"]
            if item["scope"] == "e2e"
        ]
        self.assertEqual(e2e, [])

    def test_an_unavailable_mobile_e2e_is_not_a_code_failure(self) -> None:
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "mobile",
                    "provider": "local",
                    "url": "",
                    "depends_on": [],
                }
            ],
        )
        self._environment(
            e2e=("python -c \"import sys; sys.exit(3)\"",),
        )
        task = self._task(
            [], e2e=["python -c \"import sys; sys.exit(3)\""]
        )
        missing = Capability(
            "mobile-simulator",
            False,
            "no simulator",
            "install one",
        )
        with patch(
            "forgel.task_qa.capabilities.unavailable",
            return_value=[missing],
        ):
            result = run_task_qa(
                self.settings,
                self.ledger,
                self.project,
                task,
                log=lambda _m: None,
            )
        self.assertEqual(result.status, "fail", result.output)
        self.assertEqual(result.failure_kind, "environment")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(
            stored["result"]["failure"]["kind"], "environment"
        )
        self.assertNotEqual(
            stored["result"]["failure"]["kind"], "code"
        )
        e2e = [
            item
            for item in stored["result"]["qa"]["checks"]
            if item["scope"] == "e2e"
        ]
        self.assertTrue(e2e)
        self.assertTrue(
            all(item["verdict"] == "skipped" for item in e2e)
        )
        self.assertEqual(e2e[0]["verdict"], "skipped")

    def test_mounts_expose_sibling_repositories_to_checks(self) -> None:
        code = self._add_code_repo()
        write_text(
            self.layout.control / "environment.yaml",
            render_environment(
                Environment(
                    image="python:3.12-slim",
                    mounts=("code",),
                    e2e=("python -c \"print('e2e')\"",),
                )
            ),
        )
        task = create_task(
            self.layout,
            "Mounted check",
            ["Do it"],
            ["It is done"],
            repo_id="code",
            test_command=[
                "python",
                "-c",
                "import os; print("
                "os.environ.get('FORGEL_REPO_CODE', 'MISSING'))",
            ],
        )
        update_task(self.layout, task["id"], status="done")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertIn(str(code), result.output)

    def test_failure_feedback_carries_the_command_and_output(self) -> None:
        task = create_task(
            self.layout,
            "Failing check",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=[
                "python",
                "-c",
                "import sys; print('CHECK-OUTPUT'); sys.exit(4)",
            ],
        )
        update_task(self.layout, task["id"], status="done")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        failing = next(
            item
            for item in stored["result"]["qa"]["checks"]
            if item["verdict"] == "fail"
        )
        self.assertEqual(failing["criterion"], "task test command")
        self.assertEqual(
            failing["workdir"], str(self.layout.repo_path("main"))
        )
        self.assertIn("CHECK-OUTPUT", failing["output"])
        from forgel.daemon import _feedback_from

        feedback = "\n".join(_feedback_from(stored["result"]))
        self.assertIn("CHECK-OUTPUT", feedback)
        self.assertIn("command:", feedback)
        self.assertIn("cwd:", feedback)

    def test_a_long_failing_qa_output_reaches_the_failure_context_whole(
        self,
    ) -> None:
        body = (
            "QA-OUTPUT-"
            + "Q" * 12_000
            + "-QA-TAIL-MARKER"
        )
        task = self._task(
            [
                "python",
                "-c",
                "import sys; print('" + body + "'); sys.exit(1)",
            ]
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        failure = stored["result"]["failure"]
        self.assertIn(body, failure["message"])
        failing = next(
            item
            for item in stored["result"]["qa"]["checks"]
            if item["verdict"] == "fail"
        )
        self.assertIn(body, failing["output"])
        from forgel.daemon import _feedback_from

        feedback = "\n".join(_feedback_from(stored["result"]))
        self.assertIn(body, feedback)

    def test_a_failed_test_command_keeps_its_complete_output(self) -> None:
        body = (
            "BEGIN-MARKER-"
            + "Q" * 300_000
            + "-MIDDLE-MARKER-"
            + "R" * 10_000
            + "-TAIL-MARKER"
        )
        task = self._task(
            [
                "python",
                "-c",
                "import sys; sys.stdout.write("
                "'BEGIN-MARKER-' + 'Q' * 300000 + '-MIDDLE-MARKER-' "
                "+ 'R' * 10000 + '-TAIL-MARKER'); sys.exit(1)",
            ]
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        self.assertIn(body, result.output)
        store = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        kept = store.read(artifact)
        self.assertIn(body, kept)
        last = store.page(artifact, store.pages(artifact))
        self.assertIn("-TAIL-MARKER", last)

    def test_a_successful_test_command_keeps_its_complete_output(self) -> None:
        body = (
            "BEGIN-MARKER-"
            + "S" * 300_000
            + "-MIDDLE-MARKER-"
            + "T" * 10_000
            + "-TAIL-MARKER"
        )
        task = self._task(
            [
                "python",
                "-c",
                "import sys; sys.stdout.write("
                "'BEGIN-MARKER-' + 'S' * 300000 + '-MIDDLE-MARKER-' "
                "+ 'T' * 10000 + '-TAIL-MARKER')",
            ]
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertIn(body, result.output)
        store = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = store.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        kept = store.read(artifact)
        self.assertIn(body, kept)
        last = store.page(artifact, store.pages(artifact))
        self.assertIn("-TAIL-MARKER", last)

    def test_a_failing_task_test_fails_the_task(self) -> None:
        task = self._task(
            ["python", "-c", "import sys; sys.exit(5)"]
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        self.assertEqual(len(result.commands), 1)
        self.assertNotIn("environment.yaml", result.runtime)

    def test_only_the_tasks_changed_test_modules_run(self) -> None:
        repo = self.layout.repo_path("main")
        (repo / "tests").mkdir(parents=True, exist_ok=True)
        write_text(
            repo / "tests" / "test_alpha.py",
            "import unittest\n"
            "class Alpha(unittest.TestCase):\n"
            "    def test_alpha(self):\n"
            "        self.assertTrue(True)\n",
        )
        write_text(
            repo / "tests" / "test_other.py",
            "import unittest\n"
            "class Other(unittest.TestCase):\n"
            "    def test_other(self):\n"
            "        self.fail('must not run')\n",
        )
        task = self._task([])
        update_task(
            self.layout,
            task["id"],
            result={"files_changed": ["tests/test_alpha.py"]},
        )
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertEqual(len(result.commands), 1)
        self.assertIn("tests.test_alpha", result.commands[0]["command"])
        self.assertNotIn("test_other", result.commands[0]["command"])

    def test_task_test_command_is_the_fallback(self) -> None:
        task = self._task(["python", "-c", "print('fallback')"])
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertNotIn("environment.yaml", result.runtime)

    def test_task_test_command_is_executed(self) -> None:
        task = create_task(
            self.layout,
            "Check it",
            ["Do it"],
            ["It passes"],
            repo_id="main",
            test_command=["python", "-c", "print('check')"],
        )
        update_task(self.layout, task["id"], status="done")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.output)
        self.assertTrue(
            any(
                item["criterion"] == "task test command"
                and item["verdict"] == "pass"
                for item in result.checks
            )
        )

    def test_a_failing_test_command_fails_qa(self) -> None:
        task = create_task(
            self.layout,
            "Check it",
            ["Do it"],
            ["It passes"],
            repo_id="main",
            test_command=[
                "python",
                "-c",
                "import sys; sys.exit(3)",
            ],
        )
        update_task(self.layout, task["id"], status="done")
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertEqual(
            stored["result"]["failure"]["kind"], "check"
        )

    def test_without_anything_to_run_qa_is_skipped(self) -> None:
        task = self._task([])
        result = run_task_qa(
            self.settings,
            self.ledger,
            self.project,
            task,
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "skipped")
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "done")


if __name__ == "__main__":
    unittest.main()
