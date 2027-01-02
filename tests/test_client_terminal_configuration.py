"""The configuration scenarios of the real-terminal gate.

These checks keep the configuration scenarios declared and executable, keep the
locally reachable stand-in answering the engine's request with a real
credential refusal, keep the unconfigured state read from the state notice the
client draws, keep the observed setting window reading the value row beside its
closing notice, and keep the settings panel and the configuration command
readings naming the broken property when a behaviour regresses.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "e2e"))

from forgel import settings as settings_store  # noqa: E402
from forgel.environment import load_environment  # noqa: E402
from forgel.layout import ProjectLayout  # noqa: E402
from run_client_terminal_e2e import (  # noqa: E402
    BROKEN_ENGINE_ENVIRONMENT,
    BROKEN_STAND_IN_ACCEPTED_KEY,
    CONFIG_SETTING,
    ISOLATED_DAEMON_SCENARIOS,
    SCENARIOS,
    RefusingModelEndpoint,
    Steps,
    broken_pair_answer_is_standalone,
    broken_pair_explained,
    credential_digest,
    scenario_selection,
)
from terminal_driver import GateError  # noqa: E402

# One screen of the panel as the installed client draws it: the client's own
# state and dialog areas, its fixed panel heading, the engine's group heading
# and the rows of two settings with their description and scope.
PANEL_SCREEN = "\n".join(
    [
        "── state ─────────────────────────────────────────────",
        "project: demo",
        "── dialog ────────────────────────────────────────────",
        "── settings ──────────────────────────────────────────",
        "── engine ────────────────────────────────────────────",
        "❯ daemon.interval = 2.0 (source: default)",
        "  description: how long the daemon waits between control cycles, in seconds",
        "  scope: engine; secret: no; restart: no",
        "  models.retries = 5 (source: stored)",
        "  description: how many times a failed model request is tried again",
        "  scope: engine; secret: no; restart: no",
        "↑/↓ move · enter change · r reset · esc close",
    ]
)

# The same panel scrolled into its last group, with the engine's own answer
# printed below the list and above the panel's key hints.
ANSWERED_SCREEN = "\n".join(
    [
        "── settings ──────────────────────────────────────────",
        "  models.retries = 5 (source: default)",
        "  description: how many times a failed model request is tried again",
        "  scope: engine; secret: no; restart: no",
        "── secret ────────────────────────────────────────────",
        "❯ github.token = ******** (source: stored)",
        "  description: a GitHub personal access token",
        "  scope: secret; secret: yes; restart: no",
        "github.token = ******** (source: stored)",
        "description: a GitHub personal access token",
        "scope: secret; secret: yes; restart: no",
        "stored in the engine secret store",
        "the setting was changed",
        "↑/↓ move · enter change · r reset · esc close",
        "┌──────────────────────────────────────────────────────┐",
        "│ forgel>                                              │",
        "└──────────────────────────────────────────────────────┘",
    ]
)


class ConfigurationScenarioDeclarationTest(unittest.TestCase):
    """Both new scenarios are named, selectable and executable steps."""

    def _declared(self) -> tuple[str, ...]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_client_terminal_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_both_scenarios_are_declared_in_order(self) -> None:
        for name in ("configuration_lifecycle", "broken_key_endpoint"):
            with self.subTest(scenario=name):
                self.assertIn(name, SCENARIOS)
                self.assertIn(name, self._declared())
                self.assertTrue(callable(getattr(Steps, name, None)))
        self.assertEqual(self._declared(), SCENARIOS)

    def test_each_scenario_is_selected_on_its_own_and_in_another_order(self) -> None:
        self.assertEqual(
            scenario_selection("configuration_lifecycle"),
            ["configuration_lifecycle"],
        )
        self.assertEqual(
            scenario_selection("broken_key_endpoint,configuration_lifecycle"),
            ["broken_key_endpoint", "configuration_lifecycle"],
        )

    def test_the_configuration_scenarios_manage_their_daemon_lifecycle(
        self,
    ) -> None:
        for name in ("configuration_lifecycle", "broken_key_endpoint"):
            with self.subTest(scenario=name):
                self.assertIn(name, ISOLATED_DAEMON_SCENARIOS)
        for name in ("settings_panel", "configuration_commands"):
            with self.subTest(scenario=name):
                self.assertNotIn(name, ISOLATED_DAEMON_SCENARIOS)


class ConfigurationSurfacesScenarioTest(unittest.TestCase):
    """Both configuration surfaces are named, selectable and executable."""

    def _declared(self) -> tuple[str, ...]:
        environment = load_environment(ProjectLayout.detect(ROOT))
        self.assertIsNotNone(environment)
        assert environment is not None
        declared: list[str] = []
        for command in environment.commands("e2e"):
            if "run_client_terminal_e2e.py" in str(command):
                declared.extend(environment.scenarios(str(command)))
        return tuple(declared)

    def test_both_surfaces_are_declared_scenarios_of_the_gate(self) -> None:
        declared = self._declared()
        for name in ("settings_panel", "configuration_commands"):
            with self.subTest(scenario=name):
                self.assertIn(name, SCENARIOS)
                self.assertIn(name, declared)
                self.assertTrue(callable(getattr(Steps, name, None)))

    def test_each_surface_is_selected_by_name_alone_and_in_another_order(self) -> None:
        self.assertEqual(scenario_selection("settings_panel"), ["settings_panel"])
        self.assertEqual(
            scenario_selection("configuration_commands"),
            ["configuration_commands"],
        )
        self.assertEqual(
            scenario_selection("configuration_commands,settings_panel"),
            ["configuration_commands", "settings_panel"],
        )
        with self.assertRaises(Exception):
            scenario_selection("settings")


class PanelReadingTest(unittest.TestCase):
    """The panel readings name the broken property when a behaviour regresses."""

    SCOPES = ("engine", "project", "secret")

    def test_a_panel_row_reads_its_key_its_value_and_its_source(self) -> None:
        row = Steps._panel_highlighted(PANEL_SCREEN)
        self.assertEqual(
            Steps._panel_row_parts(row),
            ("daemon.interval", "2.0", "default"),
        )
        self.assertEqual(
            Steps._panel_row_parts("  models.base_url = https://host/v1?x=1 (source: environment)"),
            ("models.base_url", "https://host/v1?x=1", "environment"),
        )
        self.assertEqual(
            Steps._panel_row_parts(
                "❯ github.token = ******** (source: stored)"
            ),
            ("github.token", "********", "stored"),
        )
        self.assertEqual(Steps._panel_row_parts("no row here"), ("", "", ""))

    def test_a_panel_row_is_read_for_its_own_key_only(self) -> None:
        self.assertIn(
            "daemon.interval = 2.0 (source: default)",
            Steps._panel_row(PANEL_SCREEN, "daemon.interval"),
        )
        self.assertEqual(Steps._panel_row(PANEL_SCREEN, "daemon.intervals"), "")
        self.assertEqual(Steps._panel_row(PANEL_SCREEN, "models.retry"), "")

    def test_the_group_is_the_heading_the_engine_groups_by(self) -> None:
        self.assertEqual(
            Steps._panel_group(PANEL_SCREEN, self.SCOPES), "engine"
        )
        self.assertEqual(
            Steps._panel_group(ANSWERED_SCREEN, self.SCOPES), "secret"
        )
        # A panel that draws no group heading above the setting tells nothing
        # about grouping, so no group is read from it.
        bare = "\n".join(
            [
                "── settings ────────────────────────────────────",
                "❯ github.token = ******** (source: stored)",
                "  description: a GitHub personal access token",
            ]
        )
        self.assertEqual(Steps._panel_group(bare, self.SCOPES), "")
        self.assertFalse(
            Steps._panel_open(
                bare, "github.token", "secret", self.SCOPES
            )
        )

    def test_the_panel_is_open_at_its_first_setting_under_its_first_group(self) -> None:
        screen = PANEL_SCREEN
        self.assertTrue(
            Steps._panel_open(screen, "daemon.interval", "engine", self.SCOPES)
        )
        self.assertFalse(
            Steps._panel_open(screen, "daemon.interval", "project", self.SCOPES)
        )
        self.assertFalse(
            Steps._panel_open(screen, "models.retries", "engine", self.SCOPES)
        )

    def test_the_answer_rows_are_read_below_the_list(self) -> None:
        self.assertEqual(
            Steps._panel_answer(PANEL_SCREEN),
            [],
        )
        self.assertEqual(
            Steps._panel_answer(ANSWERED_SCREEN),
            ["stored in the engine secret store", "the setting was changed"],
        )


class PresentedValueTest(unittest.TestCase):
    """A presented value is accepted only when the engine reports it."""

    @staticmethod
    def _entry(key: str, **overrides: object) -> settings_store.Entry:
        fields: dict[str, object] = {
            "key": key,
            "kind": "string",
            "rule": "a line of text",
            "scope": settings_store.ENGINE,
            "description": "a setting",
            "secret": False,
            "restart": False,
            "aliases": (),
            "default": None,
            "has_default": False,
            "value": None,
            "source": settings_store.DEFAULT,
            "stored": False,
            "override": False,
            "stored_value": None,
            "present": True,
        }
        fields.update(overrides)
        return settings_store.Entry(**fields)  # type: ignore[arg-type]

    def test_the_engine_value_is_recognised_in_the_form_the_panel_draws(self) -> None:
        cases = [
            (self._entry("a", value=2.0), "2.0"),
            (self._entry("a", value=2.0), "2"),
            (self._entry("a", value=5), "5"),
            (self._entry("a", value=True), "true"),
            (self._entry("a", value="bridge"), "bridge"),
            (self._entry("a", value=(1.0, 3.0, 9.0)), "1.0, 3.0, 9.0"),
            (self._entry("a", value=(1, 5, 15)), "1, 5, 15"),
            (self._entry("a", value=""), ""),
            (self._entry("a", value=()), ""),
            (self._entry("a", value=None), "(not set)"),
            (self._entry("a", secret=True, value="********"), "********"),
            (self._entry("a", secret=True, value=None), "(not set)"),
        ]
        for entry, presented in cases:
            with self.subTest(entry=entry, presented=presented):
                self.assertTrue(
                    Steps._presented_value_matches(presented, entry)
                )

    def test_a_value_the_engine_does_not_report_is_refused(self) -> None:
        cases = [
            (self._entry("a", value=2.0), "3.0"),
            (self._entry("a", value="bridge"), "provider"),
            (self._entry("a", value=(1, 5, 15)), "1, 5"),
            (self._entry("a", value=""), "set"),
            (self._entry("a", secret=True, value="********"), "sk-real-secret"),
            (self._entry("a", secret=True, value="********"), "stored"),
            (self._entry("a", value=True), "false"),
        ]
        for entry, presented in cases:
            with self.subTest(entry=entry, presented=presented):
                self.assertFalse(
                    Steps._presented_value_matches(presented, entry)
                )


class OfferedValueTest(unittest.TestCase):
    """The scenario offers an engine setting a value the engine accepts."""

    def test_the_offered_setting_takes_a_value_that_differs_and_the_engine_accepts(
        self,
    ) -> None:
        offered = [
            setting
            for setting in settings_store.catalog()
            if setting.scope == settings_store.ENGINE
            and not setting.secret
            and not setting.restart
            and setting.has_default
        ]
        self.assertTrue(offered)
        offerable = 0
        for setting in offered:
            with self.subTest(setting=setting.key):
                try:
                    text = Steps._different_valid_value(
                        setting, setting.default
                    )
                except GateError:
                    continue
                offerable += 1
                parsed = setting.value.parse(text)
                self.assertNotEqual(str(parsed), str(setting.default))
                self.assertTrue(
                    Steps._presented_value_matches(
                        config_value(parsed),
                        PresentedValueTest._entry(setting.key, value=parsed),
                    )
                )
        self.assertGreaterEqual(
            offerable,
            2,
            "the scenarios need at least two engine settings that can take a "
            "different value",
        )


def config_value(value: object) -> str:
    """A value as the client's settings panel presents it."""

    from forgel.config_store import format_value

    return format_value(value)


class ConfigurationCommandOutcomeTest(unittest.TestCase):
    """The command outcomes are read from the client's own answer."""

    @staticmethod
    def _completed(exit_code: int) -> subprocess.CompletedProcess[str]:
        return subprocess.CompletedProcess(
            args=["forgel-code"], returncode=exit_code, stdout="", stderr=""
        )

    def test_a_success_needs_the_command_result_and_its_outcome(self) -> None:
        success = {"command": "config", "ok": True, "result": {"ok": True}}
        failed = {"command": "config", "ok": False, "error": "refused"}
        self.assertTrue(Steps._client_success(self._completed(0), success))
        self.assertFalse(Steps._client_failure(self._completed(0), success))
        self.assertTrue(Steps._client_failure(self._completed(1), failed))
        self.assertFalse(Steps._client_success(self._completed(1), failed))
        # An outcome that disagrees with the exit code is neither.
        self.assertFalse(Steps._client_success(self._completed(0), failed))
        self.assertFalse(Steps._client_success(self._completed(1), success))
        self.assertFalse(Steps._client_failure(self._completed(0), failed))
        self.assertFalse(
            Steps._client_success(self._completed(0), {"command": "config"})
        )


class RefusingEndpointTest(unittest.TestCase):
    """The local stand-in really answers the request with a refusal."""

    def test_it_refuses_a_model_request_with_unauthorized(self) -> None:
        endpoint = RefusingModelEndpoint()
        endpoint.start()
        try:
            self.assertTrue(endpoint.address.startswith("http://127.0.0.1:"))
            self.assertTrue(endpoint.address.endswith("/v1"))
            request = urllib.request.Request(
                endpoint.address + "/chat/completions",
                data=b'{"model": "test"}',
                headers={
                    "Content-Type": "application/json",
                    "Authorization": "Bearer presented-key",
                },
                method="POST",
            )
            with self.assertRaises(urllib.error.HTTPError) as caught:
                urllib.request.urlopen(request, timeout=10)
            error = caught.exception
            self.assertEqual(error.code, 401)
            error.close()
            self.assertEqual(len(endpoint.requests), 1)
            recorded = endpoint.requests[0]
            self.assertEqual(recorded["method"], "POST")
            self.assertTrue(str(recorded["path"]).endswith("/chat/completions"))
            self.assertEqual(
                recorded["authorization"], "Bearer presented-key"
            )
            self.assertEqual(recorded["answered"], 401)
        finally:
            endpoint.stop()

    @staticmethod
    def _request(
        url: str,
        *,
        data: bytes | None = None,
        credential: str = "",
        method: str = "POST",
    ) -> tuple[int, dict]:
        request = urllib.request.Request(
            url,
            data=data,
            headers={
                "Content-Type": "application/json",
                **(
                    {"Authorization": "Bearer " + credential}
                    if credential
                    else {}
                ),
            },
            method=method,
        )
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                return response.status, json.loads(response.read())
        except urllib.error.HTTPError as error:
            try:
                return error.code, json.loads(error.read())
            finally:
                error.close()

    def test_it_answers_only_as_the_external_service_does(self) -> None:
        endpoint = RefusingModelEndpoint()
        endpoint.start()
        try:
            body = json.dumps(
                {"model": "test", "messages": [{"role": "user", "content": "hi"}]}
            ).encode("utf-8")
            not_found, not_found_body = self._request(
                "http://127.0.0.1:%d/v1/other" % endpoint.port,
                data=body,
                credential="wrong-key",
            )
            refused, refused_body = self._request(
                endpoint.address + "/chat/completions",
                data=body,
                credential="wrong-key",
            )
            bad_body, bad_body_payload = self._request(
                endpoint.address + "/chat/completions",
                data=b"not json",
                credential=BROKEN_STAND_IN_ACCEPTED_KEY,
            )
            accepted, accepted_body = self._request(
                endpoint.address + "/chat/completions",
                data=body,
                credential=BROKEN_STAND_IN_ACCEPTED_KEY,
            )
            method, _method_body = self._request(
                endpoint.address + "/chat/completions",
                credential=BROKEN_STAND_IN_ACCEPTED_KEY,
                method="GET",
            )
        finally:
            endpoint.stop()
        self.assertEqual(not_found, 404)
        self.assertEqual(
            not_found_body["error"]["code"], "not_found"
        )
        self.assertEqual(refused, 401)
        self.assertEqual(
            refused_body["error"]["code"], "invalid_api_key"
        )
        self.assertNotIn("wrong-key", json.dumps(refused_body))
        self.assertEqual(bad_body, 400)
        self.assertEqual(
            bad_body_payload["error"]["code"], "invalid_json"
        )
        self.assertEqual(accepted, 200)
        self.assertEqual(
            accepted_body["choices"][0]["message"]["role"], "assistant"
        )
        self.assertNotIn(
            BROKEN_STAND_IN_ACCEPTED_KEY, json.dumps(accepted_body)
        )
        self.assertEqual(method, 405)
        self.assertEqual(
            [item["answered"] for item in endpoint.requests],
            [404, 401, 400, 200, 405],
        )

    def test_redacted_records_prove_the_credential_without_recording_it(
        self,
    ) -> None:
        endpoint = RefusingModelEndpoint(redact_credentials=True)
        endpoint.start()
        secret = "configured-secret-value"
        try:
            status, _body = self._request(
                endpoint.address + "/chat/completions",
                data=b'{"model": "test"}',
                credential=secret,
            )
        finally:
            endpoint.stop()
        self.assertEqual(status, 401)
        self.assertEqual(len(endpoint.requests), 1)
        recorded = endpoint.requests[0]
        self.assertNotIn("authorization", recorded)
        self.assertTrue(recorded["credential_present"])
        self.assertEqual(
            recorded["credential_digest"],
            credential_digest("Bearer " + secret),
        )
        self.assertNotIn(secret, json.dumps(endpoint.requests))


class BrokenKeyEndpointReadingTest(unittest.TestCase):
    """The broken key/endpoint scenario reads its explanation and pins its run."""

    ADDRESS = "http://127.0.0.1:54000/v1"

    def _explanation(self) -> str:
        return (
            "the model key and endpoint pair does not work: one of the two is "
            "specified incorrectly; check model.api_key and models.base_url "
            "(address in use: %s). the endpoint refused the presented "
            "credential (HTTP 401)" % self.ADDRESS
        )

    def test_the_scenario_pins_the_provider_path_and_no_pause(self) -> None:
        self.assertEqual(
            BROKEN_ENGINE_ENVIRONMENT.get("FORGEL_MODEL_MODE"), "auto"
        )
        self.assertEqual(
            BROKEN_ENGINE_ENVIRONMENT.get("FORGEL_PEAK_POLICY"), "always"
        )
        self.assertEqual(
            BROKEN_ENGINE_ENVIRONMENT.get("FORGEL_PEAK_HOURS"), "0-24"
        )

    def test_the_clear_explanation_is_recognised(self) -> None:
        text = self._explanation()
        self.assertTrue(broken_pair_explained(text, self.ADDRESS))
        self.assertTrue(broken_pair_answer_is_standalone(text))

    def test_a_generic_or_substitute_answer_is_refused(self) -> None:
        text = self._explanation()
        for stand_in in (
            "Model call failed after 3 attempts: " + text,
            "Model work is paused during DeepSeek peak hours.",
            "Your message is kept.",
            "stub answer",
        ):
            with self.subTest(stand_in=stand_in):
                self.assertFalse(
                    broken_pair_answer_is_standalone(text + "\n" + stand_in)
                )

    def test_an_explanation_missing_the_pair_or_address_is_refused(self) -> None:
        text = self._explanation()
        self.assertFalse(
            broken_pair_explained(
                text.replace(self.ADDRESS, "http://127.0.0.1:1/v1"),
                self.ADDRESS,
            )
        )
        self.assertFalse(
            broken_pair_explained(
                text.replace("models.base_url", "the address"),
                self.ADDRESS,
            )
        )
        self.assertFalse(
            broken_pair_explained("Model call failed after 3 attempts", self.ADDRESS)
        )


class StateNoticeTest(unittest.TestCase):
    """The unconfigured state is read from the state notice the client draws."""

    OPENING = "\n".join(
        [
            "the engine is not configured: missing or unusable: model.api_key, models.base_url, models.default.",
            "Set model.api_key, models.base_url, models.default with /config (for example /config set model.api_key); the model endpo",
            "int and model name have defaults or stored values, and every other setting is optional.",
            "Available commands: /config, /help, /exit.",
            "the engine is not configured: set model.api_key; models.base_url, models.default already satisfied by defaults or stored",
            " values",
            "── state ───────────────────────────────────────────────────",
            "project: terminal e2e (from the startup folder)",
        ]
    )

    AFTER_KEY = "\n".join(
        [
            "this message was not sent to the model because the engine is not configured.",
            "Set a model key (model.api_key) with /config (for example /config set model.api_key), then send the message again.",
            "you /tasks",
            "this command is unavailable until the engine is configured; nothing was sent to the engine: missing or unusable: model.api_key, models.base_url, models.default.",
            "Set model.api_key, models.base_url, models.default with /config (for example /config set model.api_key), or use /help and /exit.",
            "the engine is not configured: set model.api_key; models.base_url, models.default already satisfied by defaults or stored values",
            "you /config set model.api_key",
            "model.api_key = ******** (source: stored)",
            "the setting was changed",
            "state: ready for the next message",
        ]
    )

    def test_the_opening_state_notice_names_the_key_and_the_actions(self) -> None:
        notice = Steps._state_notice(self.OPENING)
        self.assertIn("not configured", notice)
        self.assertIn("model.api_key", notice)
        for action in ("/config", "/help", "/exit"):
            with self.subTest(action=action):
                self.assertIn(action, notice)

    def test_earlier_explanations_are_not_read_as_the_state_notice(self) -> None:
        self.assertEqual(Steps._state_notice(self.AFTER_KEY), "")

    def test_a_state_notice_kept_after_the_key_is_accepted_is_found(self) -> None:
        kept = self.AFTER_KEY + "\n" + self.OPENING
        self.assertIn("not configured", Steps._state_notice(kept))

    def test_the_missing_settings_are_read_as_the_notice_presents_them(self) -> None:
        self.assertEqual(
            Steps._notice_missing(self.OPENING),
            ("model.api_key", "models.base_url", "models.default"),
        )
        corrected = (
            "the engine is not configured: missing or unusable: model.api_key. "
            "Set model.api_key with /config. Available commands: /config, "
            "/help, /exit."
        )
        self.assertEqual(Steps._notice_missing(corrected), ("model.api_key",))
        self.assertEqual(Steps._notice_missing("the engine is ready"), ())

    def test_a_notice_agrees_only_with_the_engine_s_reported_missing(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            report = settings_store.configuration_report(
                home=Path(raw), environ={}
            )
        self.assertFalse(report.configured)
        self.assertEqual(
            tuple(report.missing), (settings_store.MODEL_KEY_SETTING,)
        )
        corrected = (
            "the engine is not configured: missing or unusable: model.api_key. "
            "Set model.api_key with /config. Available commands: /config, "
            "/help, /exit."
        )
        self.assertFalse(Steps._notice_agrees(self.OPENING, report))
        self.assertTrue(Steps._notice_agrees(corrected, report))
        self.assertFalse(Steps._notice_agrees("", report))


HELP_SCREEN = "\n".join(
    [
        "── answer ──────────────────────────────────────────────────",
        "commands:",
        "  /config [list | get <key> | set <key> <value> | unset <key>] — show or change the engine's runtime settings",
        "  /help — list the commands this session offers",
        "  /exit — end the session",
        "  /pause — pause the engine's work",
        "  /plan — ask the engine to plan the work",
        "  /resume — start or resume the engine's work",
        "  /status — show the engine's work status",
        "  /task — show one task from the engine",
        "  /tasks — list the tasks from the engine",
        "  /use — select the active project in the engine",
        "  bye, exit, leave, quit — end the session with a s",
        "ession-ending word",
        "state: ready for the next message",
    ]
)


class HelpListingTest(unittest.TestCase):
    """The help listing reads every offered action with its description."""

    def test_every_offered_action_is_read_with_its_description(self) -> None:
        actions = dict(Steps._help_listing(HELP_SCREEN))
        for command in (
            "/config",
            "/help",
            "/exit",
            "/pause",
            "/plan",
            "/resume",
            "/status",
            "/task",
            "/tasks",
            "/use",
        ):
            with self.subTest(command=command):
                self.assertIn(command, actions)
                self.assertTrue(actions[command])

    def test_the_wrapped_session_ending_row_keeps_its_description(self) -> None:
        actions = dict(Steps._help_listing(HELP_SCREEN))
        self.assertIn("bye", actions)
        self.assertIn("session-ending word", actions["bye"])

    def test_an_action_without_a_description_is_read_as_undescribed(self) -> None:
        screen = "\n".join(
            [
                "commands:",
                "/config",
                "/help — list the commands this session offers",
                "state: ready for the next message",
            ]
        )
        self.assertEqual(
            Steps._help_listing(screen),
            [("/config", ""), ("/help", "list the commands this session offers")],
        )


class SettingWindowTest(unittest.TestCase):
    """The latest setting window reads the value row above a closing notice."""

    def test_the_value_row_is_kept_when_a_closing_notice_names_the_setting(self) -> None:
        screen = "\n".join(
            [
                "models.retries = 5 (source: default)",
                "description: how many times a failed model request is tried again",
                "scope: engine; secret: no; restart: no",
                "models.retries is no longer stored; the default applies again",
                "state: ready for the next message",
            ]
        )
        window = Steps._latest_window(screen, CONFIG_SETTING)
        self.assertIn("5", window)
        self.assertIn("default", window)
        self.assertIn("no longer stored", window)


if __name__ == "__main__":
    unittest.main()
