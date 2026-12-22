"""A task is reviewed and reported for the change its own work made.

Work another task records before or between a task's own commits is never part
of its reviewed change, its reported file list or its report, while a change
inside its own work that the requirements do not ask for still fails the
review and is named.
"""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel.artifacts import write_text
from forgel.coding_agent import CodingAgent
from forgel.config import Settings
from forgel.environment import Environment, render_environment
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.task_review import (
    _review_prompt,
    own_change,
    process_task_result,
    run_task_review,
    task_diff,
)
from forgel.tasks import create_task, get_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]

PASS = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change implements the requirements.",
        "requirements": [
            {"requirement": "It is done", "verdict": "pass", "note": ""}
        ],
        "blocking": [],
    }
)

STRAY_FAIL = json.dumps(
    {
        "verdict": "fail",
        "summary": "The change carries work the requirements do not ask for.",
        "requirements": [
            {
                "requirement": "It is done",
                "verdict": "fail",
                "note": "stray.py is not required",
            }
        ],
        "blocking": ["Unrelated change in stray.py: nobody asked for it"],
    }
)

GATE_AGREE = json.dumps(
    {
        "decision": "agree",
        "reason": "The review verdict is correct.",
        "findings": [
            {
                "index": 1,
                "supported": True,
                "reason": "The recorded change supports the finding.",
                "evidence": "the reviewed task change and recorded checks",
            }
        ],
        "errors": [],
    }
)


class OwnChangeTest(unittest.TestCase):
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
            task_review=True,
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings,
            self.ledger,
            "Attribution demo",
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
        self.repo = self.layout.repo_path("main")
        self.repo.mkdir(parents=True)
        write_text(self.repo / "app.py", "value = 1\n")
        self._git("init", "-q", "-b", "main")
        self._commit("initial")
        write_text(
            self.layout.control / "environment.yaml",
            render_environment(Environment(image="python:3.12-slim")),
        )

    def _git(self, *args: str) -> None:
        subprocess.run(
            ["git", *args], cwd=self.repo, check=True,
            capture_output=True, text=True,
        )

    def _commit(self, message: str) -> str:
        self._git("add", "-A")
        self._git(
            "-c", "user.name=T", "-c", "user.email=t@example.com",
            "commit", "-q", "-m", message,
        )
        return subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()

    def _task(self) -> dict:
        task = create_task(
            self.layout,
            "Do it",
            ["Do it"],
            ["It is done"],
            repo_id="main",
            test_command=["python", "-c", "print('task')"],
        )
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=self.repo, capture_output=True, text=True, check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            task["id"],
            status="done",
            result={
                "summary": "implemented",
                "files_changed": ["app.py"],
                "git": {"base": sha, "head": sha},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        return stored

    def _record_work(
        self, task: dict, files: list[str], commits: list[str]
    ) -> dict:
        update_task(
            self.layout,
            task["id"],
            result={
                "summary": "implemented",
                "files_changed": files,
                "git": {"commits": commits},
            },
        )
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        return stored

    def _task_with_between_work(self) -> dict:
        """A task whose own commits have another task's work between them."""

        write_text(self.repo / "app.py", "value = 2\n")
        first = self._commit("first attempt")
        write_text(self.repo / "app.py", "value = 2\nforeign = True\n")
        write_text(self.repo / "other.py", "other = 1\n")
        self._commit("work of another task")
        write_text(self.repo / "app.py", "value = 3\nforeign = True\n")
        second = self._commit("second attempt")
        task = self._task()
        # The recorded list carries a file of the interleaved work; only the
        # files of the task's own commits may be reviewed and reported.
        return self._record_work(
            task, ["app.py", "other.py"], [first, second]
        )

    def test_the_reviewed_change_leaves_out_work_between_its_commits(
        self,
    ) -> None:
        stored = self._task_with_between_work()
        change = own_change(self.layout, stored)
        self.assertEqual(change.files, ["app.py"])
        self.assertEqual(change.diff, task_diff(self.layout, stored))
        self.assertIn("+value = 2", change.diff)
        self.assertIn("+value = 3", change.diff)
        self.assertNotIn("+foreign = True", change.diff)
        prompt = _review_prompt(self.layout, stored)
        self.assertIn("Files attributed to this task: app.py", prompt)
        self.assertNotIn("other.py", prompt)

    def test_a_task_inside_its_requirements_passes_around_other_work(
        self,
    ) -> None:
        stored = self._task_with_between_work()
        process_task_result(
            self.settings,
            self.ledger,
            self.project,
            stored,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        final = get_task(self.layout, stored["id"])
        assert final is not None
        self.assertEqual(final["status"], "done", final["result"])
        self.assertEqual(final["result"]["review"]["status"], "pass")
        report = self.layout.root / final["result"]["review"]["report"]
        text = report.read_text(encoding="utf-8")
        self.assertIn("`app.py`", text)
        self.assertNotIn("other.py", text)

    def test_the_report_names_the_file_of_an_unrelated_own_change(
        self,
    ) -> None:
        write_text(self.repo / "app.py", "value = 2\n")
        write_text(self.repo / "stray.py", "nobody asked = True\n")
        sha = self._commit("attempt with a stray change")
        task = self._task()
        stored = self._record_work(
            task, ["app.py", "stray.py"], [sha]
        )
        # The stray file is the task's own work, so it is inside the reviewed
        # change and the reviewer can name it.
        change = own_change(self.layout, stored)
        self.assertEqual(change.files, ["app.py", "stray.py"])
        self.assertIn("+nobody asked = True", change.diff)
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            ScriptedModelClient([STRAY_FAIL, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "fail")
        text = (self.layout.root / result.report).read_text(
            encoding="utf-8"
        )
        self.assertIn("`stray.py`", text)
        self.assertIn("Unrelated change in stray.py", text)
        failed = get_task(self.layout, stored["id"])
        assert failed is not None
        self.assertEqual(failed["status"], "failed")

    def test_a_task_without_own_work_is_reviewed_as_an_empty_change(
        self,
    ) -> None:
        write_text(self.repo / "foreign.py", "other = 1\n")
        self._commit("work of another task")
        task = self._task()
        stored = self._record_work(task, [], [])
        change = own_change(self.layout, stored)
        self.assertTrue(change.empty)
        self.assertEqual(change.files, [])
        prompt = _review_prompt(self.layout, stored)
        self.assertIn("This task has no change of its own", prompt)
        self.assertNotIn("foreign.py", prompt)
        result = run_task_review(
            self.settings,
            self.ledger,
            self.project,
            stored,
            ScriptedModelClient([PASS, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(result.status, "pass", result.summary)
        text = (self.layout.root / result.report).read_text(
            encoding="utf-8"
        )
        self.assertIn("no change of its own", text)
        self.assertNotIn("foreign.py", text)

    def test_the_own_change_is_the_net_of_the_task_s_commits(self) -> None:
        write_text(self.repo / "app.py", "value = 2\n")
        first = self._commit("step one")
        write_text(self.repo / "other.py", "other = 1\n")
        self._commit("work of another task")
        write_text(self.repo / "app.py", "value = 1\n")
        second = self._commit("revert")
        task = self._task()
        stored = self._record_work(task, ["app.py"], [first, second])
        change = own_change(self.layout, stored)
        self.assertEqual(change.files, ["app.py"])
        self.assertIn("No net product changes", change.diff)
        self.assertNotIn("other.py", _review_prompt(self.layout, stored))

    def test_reviewing_the_same_task_twice_shows_the_same_change(self) -> None:
        stored = self._task_with_between_work()
        before = own_change(self.layout, stored)
        before_prompt = _review_prompt(self.layout, stored)
        write_text(self.repo / "later.py", "later = 1\n")
        self._commit("further work of another task")
        again = get_task(self.layout, stored["id"])
        assert again is not None
        after = own_change(self.layout, again)
        self.assertEqual(after.files, before.files)
        self.assertEqual(after.diff, before.diff)
        self.assertEqual(_review_prompt(self.layout, again), before_prompt)

    def test_the_agent_report_lists_the_task_s_own_files(self) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        task = self._task()
        path = agent._write_report(
            self.layout,
            task,
            "main",
            "done",
            "implemented",
            3,
            ["app.py"],
            [],
            [],
            "",
            [],
            {},
            [],
        )
        text = path.read_text(encoding="utf-8")
        self.assertIn("This task's own work only", text)
        self.assertIn("`app.py`", text)

    def test_the_agent_report_says_when_the_task_has_no_own_change(
        self,
    ) -> None:
        agent = CodingAgent(
            self.settings, self.ledger, ScriptedModelClient([])
        )
        task = self._task()
        path = agent._write_report(
            self.layout,
            task,
            "main",
            "done",
            "nothing to change",
            1,
            [],
            [],
            [],
            "",
            [],
            {},
            [],
        )
        text = path.read_text(encoding="utf-8")
        self.assertIn("no change of its own", text)


if __name__ == "__main__":
    unittest.main()
