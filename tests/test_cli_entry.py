from __future__ import annotations

import io
import os
import pty
import select
import subprocess
import sys
import tempfile
import time
import tty
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from forgel import cli, client, entry

REPO_ROOT = Path(__file__).resolve().parents[1]


def _listed_operations(text: str) -> list[str]:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == "Available operations:" and index + 1 < len(lines):
            return [
                name.strip()
                for name in lines[index + 1].split(",")
                if name.strip()
            ]
    return []


def _offered_operations() -> set[str]:
    names = {"cost", "version"}
    names.update(client.CLIENT_COMMANDS)
    names.update(client.JSON_COMMANDS)
    for action in getattr(cli.build_parser(), "_actions", ()):
        choices = getattr(action, "choices", None)
        if getattr(action, "dest", "") == "command" and choices:
            names.update(choices)
            break
    return names


class NoRequestLaunchTest(unittest.TestCase):
    def _run(self, argv: list[str]) -> tuple[int, str, str]:
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = entry.main(argv)
        return int(code), out.getvalue(), err.getvalue()

    def test_a_launch_with_no_request_lists_operations_and_fails(self) -> None:
        code, out, err = self._run([])
        self.assertNotEqual(code, 0)
        self.assertIn("No operation was requested", out)
        names = _listed_operations(out)
        self.assertTrue(names, out)
        for name in ("say", "status", "plan", "live", "questions", "version"):
            self.assertIn(name, names)
        self.assertNotIn("telegram", names)
        self.assertNotIn("deploy", names)
        self.assertNotIn("forgel>", out)
        self.assertNotIn("interactive", out.lower())
        self.assertNotIn("forgel>", err)

    def test_the_description_names_only_offered_operations(self) -> None:
        _, out, _ = self._run([])
        names = set(_listed_operations(out))
        offered = _offered_operations()
        self.assertTrue(names)
        self.assertEqual(names, offered)

    def test_no_launch_path_starts_the_console(self) -> None:
        output = io.StringIO()
        with patch(
            "forgel.cli.run_console",
            side_effect=AssertionError("the console started"),
        ):
            for runner in (cli.main, entry.main):
                with redirect_stdout(output), redirect_stderr(io.StringIO()):
                    code = runner([])
                self.assertNotEqual(code, 0)
                self.assertIn("Available operations:", output.getvalue())

    def test_an_unrecognised_operation_fails_without_a_session(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with patch(
            "forgel.cli.run_console",
            side_effect=AssertionError("the console started"),
        ):
            with redirect_stdout(out), redirect_stderr(err):
                with self.assertRaises(SystemExit) as raised:
                    entry.main(["not-an-operation"])
        self.assertNotEqual(raised.exception.code, 0)
        self.assertIn("invalid choice", err.getvalue())
        self.assertEqual(out.getvalue().strip(), "")

    def test_the_removed_bot_operation_fails_as_unknown(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with patch(
            "forgel.forwarding.forward",
            side_effect=AssertionError("the removed operation was forwarded"),
        ):
            with redirect_stdout(out), redirect_stderr(err):
                with self.assertRaises(SystemExit) as raised:
                    entry.main(["telegram"])
        self.assertNotEqual(raised.exception.code, 0)
        self.assertIn("invalid choice", err.getvalue())
        self.assertEqual(out.getvalue().strip(), "")

    def test_the_removed_deploy_operation_fails_as_unknown(self) -> None:
        out = io.StringIO()
        err = io.StringIO()
        with patch(
            "forgel.forwarding.forward",
            side_effect=AssertionError("the removed operation was forwarded"),
        ):
            with redirect_stdout(out), redirect_stderr(err):
                with self.assertRaises(SystemExit) as raised:
                    entry.main(["deploy", "status"])
        self.assertNotEqual(raised.exception.code, 0)
        self.assertIn("invalid choice", err.getvalue())
        self.assertEqual(out.getvalue().strip(), "")

    def test_an_invalid_parameter_fails_without_a_session(self) -> None:
        err = io.StringIO()
        with patch(
            "forgel.cli.run_console",
            side_effect=AssertionError("the console started"),
        ):
            with redirect_stdout(io.StringIO()), redirect_stderr(err):
                with self.assertRaises(SystemExit) as raised:
                    entry.main(["list", "--no-such-option"])
        self.assertNotEqual(raised.exception.code, 0)

        out = io.StringIO()
        with patch(
            "forgel.cli.run_console",
            side_effect=AssertionError("the console started"),
        ):
            with redirect_stdout(out), redirect_stderr(io.StringIO()):
                code = entry.main(["say", "--no-such-option"])
        self.assertNotEqual(code, 0)

    def test_a_no_request_launch_finishes_in_a_real_terminal(self) -> None:
        master, slave = pty.openpty()
        self.addCleanup(os.close, master)
        tty.setraw(slave)
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            env["PYTHONPATH"] = os.pathsep.join(
                filter(
                    None,
                    [str(REPO_ROOT / "src"), env.get("PYTHONPATH", "")],
                )
            )
            env["HOME"] = tmp
            env["FORGEL_HOME"] = str(Path(tmp) / ".forgel")
            process = subprocess.Popen(
                [sys.executable, "-m", "forgel"],
                cwd=str(REPO_ROOT),
                env=env,
                stdin=slave,
                stdout=slave,
                stderr=slave,
                close_fds=True,
                start_new_session=True,
            )
        os.close(slave)
        output = b""
        deadline = time.monotonic() + 30
        while process.poll() is None and time.monotonic() < deadline:
            ready, _, _ = select.select([master], [], [], 0.1)
            if not ready:
                continue
            try:
                chunk = os.read(master, 4096)
            except OSError:
                break
            if not chunk:
                break
            output += chunk
        if process.poll() is None:
            process.kill()
            process.wait()
            self.fail("a launch with no request waited for input")
        while True:
            ready, _, _ = select.select([master], [], [], 0.1)
            if not ready:
                break
            try:
                chunk = os.read(master, 4096)
            except OSError:
                break
            if not chunk:
                break
            output += chunk
        returncode = process.wait()
        text = output.decode("utf-8", "replace")
        self.assertNotEqual(returncode, 0, text)
        self.assertIn("Available operations:", f"rc={returncode} {text!r}")
        self.assertIn("say", text)
        self.assertNotIn("forgel>", text)


if __name__ == "__main__":
    unittest.main()
