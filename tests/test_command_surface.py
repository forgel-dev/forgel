from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path

from forgel.agent import ProjectAgent
from forgel.chat import COMMAND_METHODS, CommandRouter
from forgel.config import Settings
from forgel.console import COMMANDS, QUIT, _completion_options, run_console
from forgel.i18n import t
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.tasks import list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]
LOCAL_CONSOLE_COMMANDS = {"/cost", "/quit", "/exit"}
HANDLED_COMMANDS = set(COMMAND_METHODS) | LOCAL_CONSOLE_COMMANDS
MISSING_TODAY = {
    "/release",
    "/control",
    "/run",
    "/sync",
    "/reconcile",
    "/proposals",
    "/approve",
    "/reject",
    "/e2e",
    "/list",
    "/start",
}


def _feed(lines: list[str]):
    remaining = list(lines)

    def read(_prompt: str) -> str:
        if not remaining:
            raise EOFError
        return remaining.pop(0)

    return read


def _help_entries(text: str) -> list[tuple[str, str, str]]:
    entries: list[tuple[str, str, str]] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line.startswith("/"):
            continue
        parts = re.split(r"\s{2,}", line, maxsplit=1)
        if len(parts) != 2:
            raise AssertionError(
                f"help line has no description: {line!r}"
            )
        syntax, description = parts
        entries.append((syntax.split()[0], syntax, description))
    return entries


class CommandSurfaceTest(unittest.TestCase):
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
        )
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)

    def _project(self) -> tuple[str, ProjectLayout]:
        project_id = create_project(
            self.settings,
            self.ledger,
            "Surface",
            "A brief.",
            mode="brownfield",
        )
        layout = ProjectLayout.detect(
            self.ledger.get_project(project_id)["workspace"]
        )
        set_entries(
            layout,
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
        self.ledger.set_session(7, project_id)
        return project_id, layout

    def _agent(self, project_id: str) -> tuple[ProjectAgent, ScriptedModelClient]:
        client = ScriptedModelClient(
            [json.dumps({"kind": "answer", "reply": "MODEL-CALLED"})]
        )
        return ProjectAgent(self.settings, self.ledger, client), client

    def test_offered_commands_match_handled_commands(self) -> None:
        offered = set(COMMANDS)
        self.assertEqual(offered, HANDLED_COMMANDS)
        self.assertEqual(len(COMMANDS), len(offered))
        self.assertNotIn("/deploy", offered)
        self.assertLessEqual(MISSING_TODAY, offered)
        for command, method in COMMAND_METHODS.items():
            with self.subTest(command=command):
                self.assertTrue(hasattr(CommandRouter, method))

    def test_suggested_commands_match_offered_commands(self) -> None:
        for buffer in ("/", "/h", "/re"):
            with self.subTest(buffer=buffer):
                options = _completion_options(buffer, self.ledger)
                self.assertEqual(set(options), HANDLED_COMMANDS)
                self.assertNotIn("/deploy", options)

    def test_help_lists_every_handled_command_in_every_language(self) -> None:
        entries_by_language = {
            lang: _help_entries(t(lang, "help")) for lang in ("en", "ru")
        }
        for lang, entries in entries_by_language.items():
            with self.subTest(lang=lang):
                commands = [command for command, _, _ in entries]
                self.assertEqual(set(commands), HANDLED_COMMANDS)
                self.assertEqual(len(commands), len(set(commands)))
                for command, syntax, description in entries:
                    self.assertTrue(syntax.startswith(command))
                    self.assertTrue(description.strip())
                text = t(lang, "help")
                self.assertNotIn("/deploy", text)
                self.assertNotIn("deploy", text.casefold())
                self.assertNotIn("/accept", text)
                self.assertNotIn("task acceptance", text.casefold())
                self.assertNotIn("принятие задачи", text.casefold())
        en_syntax = {
            command: syntax
            for command, syntax, _ in entries_by_language["en"]
        }
        ru_syntax = {
            command: syntax
            for command, syntax, _ in entries_by_language["ru"]
        }
        self.assertEqual(en_syntax, ru_syntax)

    def test_every_help_command_is_accepted(self) -> None:
        router = CommandRouter(
            self.settings, self.ledger, daemon_enabled=False
        )
        for command in COMMAND_METHODS:
            with self.subTest(command=command):
                reply = router.handle(7, command, "@tester")
                self.assertNotIn("Unknown command", reply.text)
        output: list[str] = []
        run_console(
            self.settings,
            self.ledger,
            daemon=False,
            input_fn=_feed(["/cost", "/exit"]),
            output=output.append,
        )
        text = "\n".join(output)
        self.assertNotIn("Unknown command", text)
        self.assertIn("No project selected", text)

    def test_unknown_command_is_refused_without_model_or_state_change(self) -> None:
        project_id, layout = self._project()
        agent, client = self._agent(project_id)
        router = CommandRouter(self.settings, self.ledger, agent=agent)
        before_projects = list(self.ledger.list_projects())
        reply = router.handle(7, "/deploy", "@tester")
        self.assertTrue(reply.failed)
        self.assertFalse(reply.explain)
        self.assertIn("Unknown command /deploy", reply.text)
        self.assertIn("/help", reply.text)
        self.assertEqual(client.requests, [])
        self.assertEqual(self.ledger.list_projects(), before_projects)

        output: list[str] = []
        run_console(
            self.settings,
            self.ledger,
            daemon=False,
            input_fn=_feed(["/nonesuch", "/quit"]),
            output=output.append,
            agent=agent,
        )
        console_text = "\n".join(output)
        self.assertIn("Unknown command /nonesuch", console_text)
        self.assertIn("/help", console_text)
        self.assertEqual(client.requests, [])
        self.assertEqual(self.ledger.list_projects(), before_projects)

    def test_invalid_arguments_are_refused_without_model_or_state_change(
        self,
    ) -> None:
        project_id, layout = self._project()
        agent, client = self._agent(project_id)
        router = CommandRouter(self.settings, self.ledger, agent=agent)
        invalid = [
            "/new",
            "/adopt",
            "/repo bogus",
            "/repo link",
            "/repo link main",
            "/repo link missing depends_on=main",
            "/repo create",
            "/repo create | description",
            "/repo add",
            "/repo add url id extra",
            "/control bogus",
            "/github bogus",
            "/github merge main notanumber",
            "/release --bogus",
            "/release --version",
            "/task",
            "/task cancel",
            "/task bogus task-id",
            "/task cancel missing-id",
            "/task retry missing-id",
            f"/reconcile {project_id} bogus",
            "/use",
            "/use missing-project",
            "/status missing-project",
            "/plan",
            "/e2e bogus",
            "/peak bogus",
            "/config set",
            "/secret set",
            "/secret delete",
            "/secret bogus",
        ]
        before_projects = list(self.ledger.list_projects())
        before_tasks = list_tasks(layout)
        before_tree = sorted(
            path.relative_to(layout.root).as_posix()
            for path in layout.root.rglob("*")
        )
        for text in invalid:
            with self.subTest(text=text):
                reply = router.handle(7, text, "@tester")
                self.assertTrue(reply.failed)
                self.assertFalse(reply.explain)
                self.assertTrue(reply.text.strip())
                self.assertNotIn("Unknown command", reply.text)
        self.assertEqual(client.requests, [])
        self.assertEqual(self.ledger.list_projects(), before_projects)
        self.assertEqual(list_tasks(layout), before_tasks)
        self.assertEqual(
            sorted(
                path.relative_to(layout.root).as_posix()
                for path in layout.root.rglob("*")
            ),
            before_tree,
        )

        output: list[str] = []
        run_console(
            self.settings,
            self.ledger,
            daemon=False,
            input_fn=_feed(["/new", "/quit"]),
            output=output.append,
            agent=agent,
        )
        console_text = "\n".join(output)
        self.assertIn("Usage:", console_text)
        self.assertEqual(client.requests, [])

    def test_console_quit_commands_are_recognised(self) -> None:
        self.assertTrue({"/quit", "/exit"} <= QUIT)
        for command in ("/quit", "/exit"):
            with self.subTest(command=command):
                output: list[str] = []
                run_console(
                    self.settings,
                    self.ledger,
                    daemon=False,
                    input_fn=_feed([command]),
                    output=output.append,
                )
                self.assertNotIn("Unknown command", "\n".join(output))

    def test_readline_binds_completion_for_each_backend(self) -> None:
        from unittest import mock

        from forgel import console as console_module

        for backend, binding in (
            ("readline", "tab: complete"),
            ("editline", "bind ^I rl_complete"),
        ):
            with self.subTest(backend=backend):
                fake = mock.MagicMock()
                fake.backend = backend
                with mock.patch.object(console_module, "readline", fake):
                    console_module._setup_readline(self.settings, self.ledger)
                fake.set_completer.assert_called_once()
                fake.set_completer_delims.assert_called_once_with(" \t\n")
                fake.parse_and_bind.assert_called_once_with(binding)


if __name__ == "__main__":
    unittest.main()
