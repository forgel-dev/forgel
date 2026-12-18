"""An owner message that arrives while the engine is working.

The message is kept the moment it arrives, with its text, its sender, its
project and its arrival moment; the working cycle it interrupted nothing of;
and the message is taken up at the next cycle boundary, in arrival order and
exactly once, before the project's remaining work continues.
"""

from __future__ import annotations

import io
import json
import os
import socket
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import entry, pending, release_train
from forgel.agent import load_history
from forgel.artifacts import write_json
from forgel.chat import CommandRouter
from forgel.config import Settings
from forgel.daemon import DAEMON_STALE_SECONDS, run_once
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.task_review import process_task_result
from forgel.tasks import create_task, get_task, update_task

REPO_ROOT = Path(__file__).resolve().parents[1]


class KeptMessageTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name)
        self.settings = self._settings()
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_id = create_project(
            self.settings, self.ledger, "Owner", "A brief.", mode="brownfield"
        )
        project = self.ledger.get_project(self.project_id)
        assert project is not None
        self.project = project
        self.layout = ProjectLayout.detect(project["workspace"])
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
        self.env = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
            "FORGEL_PRODUCT_AGENT": "0",
        }

    # ------------------------------------------------------------- helpers

    def _settings(self, **overrides: object) -> Settings:
        return Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
            **overrides,
        )

    def _model_script(self, responses: list[str]) -> None:
        write_json(self.home / "model-script.json", {"responses": responses})

    def _raw(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with redirect_stdout(out):
                code = entry.execute([*argv, "--home", str(self.home)])
        return code, out.getvalue()

    def _say(self, text: str) -> tuple[int, dict]:
        code, output = self._raw(
            "say",
            "--json",
            "--text",
            text,
            "--actor",
            "owner",
            "--project",
            self.project_id,
        )
        lines = [line for line in output.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, output)
        return code, json.loads(lines[0])

    def _engine_at_work(self) -> None:
        """Take the runtime lease, as a running engine does while it works."""

        self.assertTrue(
            self.ledger.acquire_daemon_lock(
                os.getpid(), socket.gethostname(), DAEMON_STALE_SECONDS
            )
        )

    def _running_task(self) -> dict:
        task = create_task(
            self.layout,
            "Rework the installer",
            ["Rework it"],
            ["It works"],
            repo_id="main",
        )
        update_task(self.layout, str(task["id"]), status="running")
        self._engine_at_work()
        return task

    def _release(self, status: str) -> dict:
        release = release_train.plan_release(
            self.layout,
            self.project,
            "20260101000000000000_owner-release",
            "the owner release",
            "run the owner release",
            "minor",
            [],
        )
        release["status"] = status
        release_train.save_release(self.layout, release)
        return release

    def _asked(self, client: ScriptedModelClient) -> list[str]:
        """Every user message the model was asked, in the order it was asked."""

        return [
            message.content
            for request in client.requests
            for message in request
            if message.role == "user"
        ]

    def _position(self, client: ScriptedModelClient, needle: str) -> int:
        for position, content in enumerate(self._asked(client)):
            if needle in content:
                return position
        self.fail(f"{needle!r} was never sent to the model")

    def _taken(self) -> list[dict]:
        directory = self.layout.artifact(pending.TAKEN_DIR)
        records = [pending.read_message(path) for path in sorted(directory.glob("*.json"))]
        return [record for record in records if record is not None]

    def _recorded(self, role: str) -> list[str]:
        """The turns of one role the project's conversation holds."""

        return [
            str(turn["text"])
            for turn in load_history(self.layout)
            if turn["role"] == role
        ]

    # --------------------------- 1. keep a message and take it up next cycle

    def test_the_chat_router_keeps_a_message_sent_during_a_cycle(self) -> None:
        task = self._running_task()
        self.ledger.set_session(0, self.project_id)

        def _handle(*_args, **_kwargs):
            self.fail("the agent was asked during a running cycle")

        router = CommandRouter(
            self.settings,
            self.ledger,
            daemon_enabled=True,
            agent=SimpleNamespace(handle=_handle),
        )

        reply = router.handle(0, "please change the plan", "owner")

        self.assertFalse(reply.failed, reply.text)
        self.assertIn("kept", reply.text)
        waiting = pending.waiting(self.layout)
        self.assertEqual(len(waiting), 1)
        self.assertEqual(waiting[0][1]["text"], "please change the plan")
        self.assertEqual(waiting[0][1]["session"], "0")
        self.assertEqual(get_task(self.layout, str(task["id"]))["status"], "running")


    def test_a_message_sent_while_a_task_runs_is_acted_on_inside_the_daemon(
        self,
    ) -> None:
        task = self._running_task()
        recorded = get_task(self.layout, str(task["id"]))
        self._model_script(
            ['{"kind": "answer", "reply": "The task is still running."}']
        )

        code, data = self._say("please change the plan")

        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"], data)
        self.assertFalse(data.get("queued", False), data)
        self.assertIn("The task is still running.", data["text"])
        self.assertEqual(pending.waiting(self.layout), [])
        self.assertEqual(get_task(self.layout, str(task["id"])), recorded)

    def test_a_message_sent_while_a_release_runs_is_acted_on(self) -> None:
        self._release("running")
        self._engine_at_work()
        self._model_script(
            ['{"kind": "answer", "reply": "Nothing was stopped."}']
        )

        code, data = self._say("stop this release")

        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"], data)
        self.assertFalse(data.get("queued", False), data)
        self.assertEqual(pending.waiting(self.layout), [])

    def test_a_kept_message_is_still_waiting_after_a_restart(self) -> None:
        task = self._running_task()
        pending.queue_message(
            self.layout,
            self.project_id,
            "local",
            "owner",
            "this must survive a restart",
        )
        # The cycle the message arrived in finishes and records its result.
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            result={"summary": "reworked"},
        )

        # A new engine process reads the same project back from its records.
        settings = self._settings()
        ledger = Ledger(settings.db_path)
        self.addCleanup(ledger.close)
        waiting = pending.waiting(ProjectLayout.detect(self.project["workspace"]))
        self.assertEqual(
            [kept["text"] for _path, kept in waiting],
            ["this must survive a restart"],
        )

        client = ScriptedModelClient(["still here"])
        run_once(settings, ledger, lambda message: None, client)

        self.assertEqual(pending.waiting(self.layout), [])
        self.assertIn("this must survive a restart", " ".join(self._asked(client)))

    def test_a_message_sent_with_no_work_running_is_acted_on_at_once(self) -> None:
        self._model_script(['{"kind": "answer", "reply": "The installer is queued."}'])

        code, data = self._say("what is the status")

        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"], data)
        self.assertFalse(data.get("queued", False), data)
        self.assertIn("The installer is queued", data["text"])
        self.assertEqual(pending.waiting(self.layout), [])

    def test_a_message_is_acted_on_at_once_when_no_engine_is_working(self) -> None:
        task = create_task(
            self.layout,
            "Rework the installer",
            ["Rework it"],
            ["It works"],
            repo_id="main",
        )
        # A record a stopped engine left behind is not a running cycle.
        update_task(self.layout, str(task["id"]), status="running")
        self._model_script(['{"kind": "answer", "reply": "Nothing is running."}'])

        code, data = self._say("what is happening")

        self.assertEqual(code, 0, data)
        self.assertTrue(data["ok"], data)
        self.assertFalse(data.get("queued", False), data)
        self.assertEqual(pending.waiting(self.layout), [])

    def test_two_kept_messages_are_taken_up_in_the_order_they_were_sent(self) -> None:
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "first message"
        )
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "second message"
        )
        client = ScriptedModelClient(["first answer", "second answer"])

        processed = run_once(
            self.settings, self.ledger, lambda message: None, client
        )

        self.assertIn(self.project_id, processed)
        self.assertEqual(pending.waiting(self.layout), [])
        self.assertLess(
            self._position(client, "first message"),
            self._position(client, "second message"),
        )

    def test_the_boundary_acts_while_the_engine_holds_the_runtime_lease(
        self,
    ) -> None:
        # The engine holds its runtime lease for the whole time it works, and
        # the work it is judging is work in progress until that work closes.
        task = create_task(
            self.layout,
            "Rework the installer",
            ["Rework it"],
            ["It works"],
            repo_id="main",
        )
        update_task(self.layout, str(task["id"]), status="review")
        self._engine_at_work()
        pending.queue_message(
            self.layout,
            self.project_id,
            "local",
            "owner",
            "add the installer note",
        )
        client = ScriptedModelClient(["noted"])

        run_once(self.settings, self.ledger, lambda message: None, client)

        self.assertEqual(pending.waiting(self.layout), [])
        self.assertIn("add the installer note", " ".join(self._asked(client)))
        taken = self._taken()
        self.assertEqual([record["status"] for record in taken], ["acted"])
        # One take-up is one turn pair in the recorded work: the message is
        # asked once and its answer is recorded once.
        self.assertEqual(self._recorded("user"), ["add the installer note"])
        self.assertEqual(self._recorded("assistant"), ["noted"])

        asked = self._asked(client)
        run_once(self.settings, self.ledger, lambda message: None, client)

        self.assertEqual(self._asked(client), asked)
        self.assertEqual(len(self._taken()), 1)
        self.assertEqual(self._recorded("user"), ["add the installer note"])
        self.assertEqual(self._recorded("assistant"), ["noted"])

    def test_two_kept_messages_keep_their_order_at_the_boundary_during_release(
        self,
    ) -> None:
        self._release("running")
        self._engine_at_work()
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "first message"
        )
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "second message"
        )
        client = ScriptedModelClient(["first answer", "second answer"])

        with patch("forgel.daemon.process_releases", return_value=[]):
            run_once(self.settings, self.ledger, lambda message: None, client)

        self.assertEqual(pending.waiting(self.layout), [])
        self.assertLess(
            self._position(client, "first message"),
            self._position(client, "second message"),
        )
        self.assertEqual(
            [record["status"] for record in self._taken()],
            ["acted", "acted"],
        )

    # ------------------------------- 2. leave the running cycle undisturbed

    def test_the_running_cycle_keeps_its_record_while_the_message_waits(
        self,
    ) -> None:
        task = self._running_task()
        before = get_task(self.layout, str(task["id"]))

        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "first remark"
        )
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "second remark"
        )

        after = get_task(self.layout, str(task["id"]))
        self.assertEqual(after, before)
        self.assertEqual(after["status"], "running")
        self.assertEqual(
            [item["status"] for item in after["state_history"]],
            [item["status"] for item in before["state_history"]],
        )
        self.assertEqual(len(pending.waiting(self.layout)), 2)

    def test_the_cycle_records_its_own_result_before_the_message_is_taken_up(
        self,
    ) -> None:
        # The case a real session runs: the developer finished its own work and
        # the stages after it are skipped while the owner's message waits.
        task = create_task(
            self.layout,
            "Rework the installer",
            ["Rework it"],
            ["It works"],
            repo_id="main",
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="running",
            result={
                "summary": "reworked the installer",
                "files_changed": ["installer.py"],
                "test_output": "OK",
            },
        )
        self._engine_at_work()
        pending.queue_message(
            self.layout,
            self.project_id,
            "local",
            "owner",
            "how does the work stand",
        )

        self.assertEqual(len(pending.waiting(self.layout)), 1)
        pipeline = self._settings(task_qa=True, task_review=False)
        process_task_result(
            pipeline,
            self.ledger,
            self.project,
            get_task(self.layout, str(task["id"])),
            ScriptedModelClient([]),
            log=lambda _message: None,
        )

        # The cycle closed on its own result: its outcome, its verification
        # record and its changes are the task's result.
        finished = get_task(self.layout, str(task["id"]))
        self.assertEqual(finished["status"], "done")
        result = finished["result"]
        self.assertEqual(result["summary"], "reworked the installer")
        self.assertEqual(result["files_changed"], ["installer.py"])
        self.assertEqual(result["test_output"], "OK")
        self.assertEqual(result["qa"]["status"], "skipped")
        # The message waited whole: the cycle that was running did not act on
        # it, and the result above was recorded before it is taken up.
        self.assertEqual(len(pending.waiting(self.layout)), 1)

        client = ScriptedModelClient(["the installer is done"])
        run_once(pipeline, self.ledger, lambda message: None, client)

        self.assertEqual(pending.waiting(self.layout), [])
        self.assertIn("how does the work stand", " ".join(self._asked(client)))
        # Nothing the finished cycle did is undone or repeated by the take-up.
        self.assertEqual(get_task(self.layout, str(task["id"])), finished)

    # --------------------- 3. take it up once, against the finished result

    def test_a_kept_message_is_taken_up_once_and_never_again(self) -> None:
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "cancel the release"
        )
        client = ScriptedModelClient(["noted"])

        run_once(self.settings, self.ledger, lambda message: None, client)
        first = self._asked(client)
        self.assertTrue(first, "the kept message was never taken up")

        run_once(self.settings, self.ledger, lambda message: None, client)

        self.assertEqual(self._asked(client), first)
        self.assertEqual(pending.waiting(self.layout), [])
        taken = self._taken()
        self.assertEqual(len(taken), 1)
        self.assertEqual(taken[0]["text"], "cancel the release")
        self.assertTrue(taken[0]["taken_at"])
        self.assertEqual(taken[0]["status"], "acted")
        self.assertEqual(self._recorded("user"), ["cancel the release"])
        self.assertEqual(self._recorded("assistant"), ["noted"])

    def test_the_take_up_acts_on_the_result_the_cycle_recorded(self) -> None:
        finished = create_task(
            self.layout,
            "Ship the installer",
            ["Ship it"],
            ["It is shipped"],
            repo_id="main",
        )
        update_task(
            self.layout,
            str(finished["id"]),
            status="done",
            result={"summary": "shipped"},
        )
        recorded = get_task(self.layout, str(finished["id"]))
        queued = create_task(
            self.layout,
            "Drop the extra flag",
            ["Drop it"],
            ["It is gone"],
            repo_id="main",
        )
        pending.queue_message(
            self.layout,
            self.project_id,
            "local",
            "owner",
            f"/task cancel {queued['id']}",
        )

        run_once(
            self.settings,
            self.ledger,
            lambda message: None,
            ScriptedModelClient([]),
        )

        self.assertEqual(
            get_task(self.layout, str(queued["id"]))["status"], "cancelled"
        )
        self.assertEqual(get_task(self.layout, str(finished["id"])), recorded)

    # ------------------------- 4. continue the release after the take-up

    def test_the_remaining_work_continues_after_the_message_is_taken_up(
        self,
    ) -> None:
        task = create_task(
            self.layout,
            "Ship the installer",
            ["Ship it"],
            ["It is shipped"],
            repo_id="main",
        )
        pending.queue_message(
            self.layout, self.project_id, "local", "owner", "/status"
        )
        started: list[str] = []

        def _run_task(settings, ledger, project, layout, item, client, log):
            started.append(str(item["id"]))
            return True

        with patch("forgel.daemon._run_task", side_effect=_run_task):
            run_once(
                self.settings,
                self.ledger,
                lambda message: None,
                ScriptedModelClient([]),
            )

        self.assertEqual(pending.waiting(self.layout), [])
        self.assertEqual(started, [str(task["id"])])


if __name__ == "__main__":
    unittest.main()
