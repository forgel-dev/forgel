"""The remote-daemon scenario of the real-terminal gate.

These checks keep the scenario declared in the real-terminal set, keep its
judgements of the terminal and of the recorded observations sound, and keep the
protected-channel evidence distinct from a plain or unverified connection.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

import client_path  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    REMOTE_PROJECT_NAME,
    REMOTE_WRONG_TOKEN,
    SCENARIOS,
    Steps,
    local_access_record_absent,
    loopback_address,
    remote_engine_use_ok,
    remote_missing_piece_stated,
    remote_protected_channel_ok,
    remote_refusal_stated,
    scenario_selection,
    secret_appears,
)


class RemoteScenarioDeclarationTest(unittest.TestCase):
    """The remote-daemon scenario is declared in the real-terminal set."""

    def _declared(self) -> tuple[str, ...]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_client_terminal_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_the_remote_scenario_is_declared_and_executable(self) -> None:
        self.assertIn("remote_daemon", SCENARIOS)
        self.assertIn("remote_daemon", self._declared())
        self.assertTrue(callable(getattr(Steps, "remote_daemon", None)))
        self.assertEqual(self._declared(), SCENARIOS)

    def test_the_remote_scenario_runs_on_its_own_and_in_order(self) -> None:
        self.assertEqual(
            scenario_selection("remote_daemon"), ["remote_daemon"]
        )
        self.assertEqual(
            scenario_selection("task_accept,remote_daemon,task_accept"),
            ["task_accept", "remote_daemon"],
        )


class MissingRemotePieceTest(unittest.TestCase):
    """The terminal names the missing remote setting, not merely any word."""

    ADDRESS_ONLY = (
        "state: failed\n"
        "the remote access token is missing or empty: a remote address was "
        "supplied without a usable remote access token\n"
        "forgel> "
    )
    TOKEN_ONLY = (
        "state: failed\n"
        "the remote address is missing or empty: a remote access token was "
        "supplied without a usable remote address\n"
        "forgel> "
    )

    def test_the_missing_token_is_named(self) -> None:
        self.assertTrue(
            remote_missing_piece_stated(self.ADDRESS_ONLY, "token")
        )
        self.assertFalse(
            remote_missing_piece_stated(self.ADDRESS_ONLY, "address")
        )

    def test_the_missing_address_is_named(self) -> None:
        self.assertTrue(
            remote_missing_piece_stated(self.TOKEN_ONLY, "address")
        )
        self.assertFalse(
            remote_missing_piece_stated(self.TOKEN_ONLY, "token")
        )

    def test_an_ordinary_session_screen_names_no_missing_piece(self) -> None:
        self.assertFalse(
            remote_missing_piece_stated(
                "forgel> Describe the fixture briefly.", "token"
            )
        )
        self.assertTrue(
            remote_missing_piece_stated(
                "error: the remote address is not set", "address"
            )
        )


class RefusalTest(unittest.TestCase):
    """A refusal is read as one from the client's own statement."""

    def test_refusal_statements_are_recognised(self) -> None:
        for screen in (
            "state: failed\nthe remote daemon refused access: unauthorized\n"
            "forgel> ",
            "the remote daemon refused the request: the access token was "
            "revoked\nforgel> ",
            "state: failed\naccess denied: the token was not accepted\n"
            "forgel> ",
        ):
            with self.subTest(screen=screen):
                self.assertTrue(remote_refusal_stated(screen))

    def test_an_ordinary_answer_is_not_a_refusal(self) -> None:
        self.assertFalse(
            remote_refusal_stated(
                "The fixture is a single repository with two files.\nforgel> "
            )
        )


class SecretTest(unittest.TestCase):
    """The access token's secret is searched in every recorded observation."""

    def test_a_secret_in_any_observation_is_detected(self) -> None:
        self.assertTrue(
            secret_appears(["the log holds s3cret-value"], "s3cret-value")
        )
        self.assertFalse(secret_appears(["nothing here"], "s3cret-value"))
        self.assertFalse(secret_appears(["anything"], ""))


class ProtectedChannelTest(unittest.TestCase):
    """The entry point's observations prove a verified protected connection."""

    def _records(self) -> dict[str, object]:
        return {
            "connections": 2,
            "handshakes": 2,
            "forwarded": 2,
            "tls_versions": ["TLSv1.3"],
            "handshake_errors": [],
            "requests": [
                {"method": "GET", "target": "/v1/handshake"},
                {"method": "POST", "target": "/v1/operations/say"},
            ],
        }

    def test_a_verified_forwarded_connection_holds(self) -> None:
        self.assertTrue(
            remote_protected_channel_ok(
                self._records(),
                {"connected": True, "handshake": False},
            )
        )

    def test_an_unverified_or_plain_path_does_not_hold(self) -> None:
        records = self._records()
        records["handshake_errors"] = ["bad certificate"]
        self.assertFalse(
            remote_protected_channel_ok(
                records, {"connected": True, "handshake": False}
            )
        )
        records = self._records()
        records["requests"] = [
            {"method": "GET", "target": "/v1/handshake"}
        ]
        self.assertFalse(
            remote_protected_channel_ok(
                records, {"connected": True, "handshake": False}
            )
        )
        self.assertFalse(
            remote_protected_channel_ok(
                self._records(), {"connected": True, "handshake": True}
            )
        )
        self.assertFalse(
            remote_protected_channel_ok(
                self._records(), {"connected": False, "handshake": False}
            )
        )


class RemoteEngineUseTest(unittest.TestCase):
    """Only the engine's own version report remains permitted remotely."""

    def _verdict(self, *entries: dict[str, object]) -> object:
        return client_path.judge_engine_invocations(list(entries))

    def test_a_version_report_only_holds(self) -> None:
        verdict = self._verdict(
            {
                "argv": ["version", "--json"],
                "exit": 0,
                "stdout": "",
                "stderr": "",
            }
        )
        self.assertTrue(remote_engine_use_ok(verdict))

    def test_a_lifecycle_or_forbidden_invocation_does_not_hold(self) -> None:
        for argv in (
            ["daemon", "--ensure", "--json"],
            ["daemon", "--status", "--json"],
            ["projects", "--json"],
        ):
            with self.subTest(argv=argv):
                verdict = self._verdict(
                    {
                        "argv": ["version", "--json"],
                        "exit": 0,
                        "stdout": "",
                        "stderr": "",
                    },
                    {"argv": argv, "exit": 0, "stdout": "", "stderr": ""},
                )
                self.assertFalse(remote_engine_use_ok(verdict))
        self.assertFalse(remote_engine_use_ok(self._verdict()))


class LocalAccessTest(unittest.TestCase):
    """No local endpoint or credential exists for a home without a daemon."""

    def test_a_fresh_home_has_no_local_access_record(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            self.assertTrue(local_access_record_absent(home))
            (home / "daemon.endpoint").write_text(
                '{"address": "127.0.0.1", "port": 1}\n', encoding="utf-8"
            )
            self.assertFalse(local_access_record_absent(home))

    def test_a_local_credential_counts_as_a_record(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / "daemon.token").write_text("secret\n", encoding="utf-8")
            self.assertFalse(local_access_record_absent(home))


class LoopbackTest(unittest.TestCase):
    """The listener address is judged as loopback or not."""

    def test_loopback_addresses_are_recognised(self) -> None:
        self.assertTrue(loopback_address("127.0.0.1"))
        self.assertTrue(loopback_address("::1"))
        self.assertFalse(loopback_address("203.0.113.9"))
        self.assertFalse(loopback_address("not-an-address"))

    def test_the_remote_fixture_names_are_distinct(self) -> None:
        self.assertTrue(REMOTE_PROJECT_NAME)
        self.assertTrue(REMOTE_WRONG_TOKEN)
        self.assertNotEqual(REMOTE_PROJECT_NAME, REMOTE_WRONG_TOKEN)


if __name__ == "__main__":
    unittest.main()
