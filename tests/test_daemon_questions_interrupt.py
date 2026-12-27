"""Questions, answers and in-flight interruption over the daemon API.

These checks drive a real running daemon through the versioned API contract:
pending questions are listed in the caller's project scope with their full
content, answers and declines are validated and delivered once to the asking
agent, and a named request in flight is stopped at a step boundary while its
partial answer and conversation context stay usable. Every exchange goes over
the daemon's local HTTP interface without the engine's command surface.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import tempfile
import threading
import time
import unittest
from pathlib import Path
from typing import Any, Callable, Iterator
from unittest import mock

from forgel import (
    api_questions,
    api_requests,
    approvals,
    daemon as daemon_module,
    daemon_api,
    daemon_http,
    forwarding,
    product,
    project_resolution,
    questions,
    session as session_store,
    tasks as task_store,
)
from forgel.config import Settings
from forgel.daemon import run_daemon
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from tests import http_support

REPO_ROOT = Path(__file__).resolve().parents[1]

OPTIONS = [
    {"label": "Local file", "description": "One file next to the app"},
    {"label": "Server database", "description": "A database the server owns"},
    {"label": "No storage", "description": "The product keeps nothing"},
]


def _settings(home: Path) -> Settings:
    return Settings(
        home=home,
        registry_path=REPO_ROOT / "registry" / "recipes.json",
        templates_path=REPO_ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=REPO_ROOT / "jurisdiction",
        qa_runtime="local",
        peak_policy="always",
    )


def _request(
    operation: str,
    params: dict[str, Any] | None = None,
    context: dict[str, Any] | None = None,
    request_id: str = "",
) -> dict[str, Any]:
    frame: dict[str, Any] = {
        "api_version": daemon_api.API_VERSION,
        "type": "request",
        "operation": operation,
    }
    if params is not None:
        frame["params"] = params
    if context is not None:
        frame["context"] = context
    if request_id:
        frame["request_id"] = request_id
    return frame


def _exchange(
    path: Path,
    frame: dict[str, Any] | str,
    stdin_lines: list[str] | None = None,
    timeout: float = 60,
) -> tuple[dict[str, Any] | None, str]:
    """Send one operation and collect the terminal result and output text."""

    result, output, _frames = http_support.exchange(
        path, frame, stdin_lines, timeout=timeout
    )
    return result, "".join(data for _stream, data in output)


def _exchange_async(
    path: Path, frame: dict[str, Any]
) -> Callable[[], dict[str, Any]]:
    """Send a request on its own connection while the caller keeps going."""

    box: dict[str, Any] = {}

    def call() -> None:
        box["result"], box["output"] = _exchange(path, frame)

    thread = threading.Thread(target=call, daemon=True)
    thread.start()

    def wait() -> dict[str, Any]:
        thread.join(60)
        result = box.get("result")
        assert isinstance(result, dict), "the request produced no result"
        return result

    return wait


@contextlib.contextmanager
def _daemon(home: Path, client: Any = None) -> Iterator[Path]:
    """A real daemon loop serving requests until the block ends."""

    settings = _settings(home)
    stop = threading.Event()
    errors: list[BaseException] = []

    def run_once(
        _settings: Settings,
        _ledger: Ledger,
        _log: Any,
        _client: Any = None,
    ) -> list[Any]:
        if stop.is_set():
            raise daemon_module._DaemonStopped()
        return []

    def loop() -> None:
        ledger = Ledger(settings.db_path)
        try:
            run_daemon(
                settings,
                ledger,
                interval=0.03,
                log=lambda _message: None,
                client=client,
            )
        except BaseException as exc:  # noqa: BLE001 - surfaced by the check
            errors.append(exc)
        finally:
            ledger.close()

    with mock.patch("forgel.daemon.run_once", side_effect=run_once):
        thread = threading.Thread(
            target=loop, name="forgel-daemon-questions", daemon=True
        )
        thread.start()
        path = forwarding.endpoint_record_path(home)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            path = forwarding.endpoint_record_path(home)
            if path.exists():
                break
            time.sleep(0.02)
        try:
            if not path.exists():
                raise AssertionError("the daemon did not open its endpoint")
            yield path
        finally:
            stop.set()
            thread.join(20)
    if errors:
        raise errors[0]


class _SayConnection:
    """One say request kept open while its output and result arrive."""

    def __init__(self, path: Path, frame: dict[str, Any]) -> None:
        self.connection = http_support.open_operation(
            path, frame, timeout=30
        )
        self.reader = daemon_http.HttpResponseReader(self.connection)
        self.connection.settimeout(0.2)
        self.frames: list[dict[str, Any]] = []
        self.output: list[str] = []
        self.result_frame: dict[str, Any] | None = None
        self._lock = threading.Lock()
        self._done = threading.Event()
        self._thread = threading.Thread(target=self._read, daemon=True)
        self._thread.start()

    def _read(self) -> None:
        try:
            while True:
                try:
                    line = self.reader.read_line()
                except TimeoutError:
                    continue
                if line is None:
                    break
                try:
                    frame = json.loads(line.decode("utf-8"))
                except (UnicodeDecodeError, ValueError):
                    break
                if not isinstance(frame, dict):
                    break
                with self._lock:
                    self.frames.append(frame)
                    if frame.get("type") == "output":
                        self.output.append(str(frame.get("data") or ""))
                    elif frame.get("type") == "result":
                        self.result_frame = frame
                        break
        except (OSError, ValueError):
            pass
        finally:
            self._done.set()

    def wait_output(
        self, predicate: Callable[[str], bool], timeout: float = 20
    ) -> bool:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            with self._lock:
                if predicate("".join(self.output)):
                    return True
            time.sleep(0.02)
        return False

    def finish(self, timeout: float = 30) -> dict[str, Any] | None:
        self._done.wait(timeout)
        try:
            self.connection.close()
        except OSError:
            pass
        return self.result_frame


class _HeldClient:
    """A model client whose answer step waits until the test releases it."""

    answers_local = True

    def __init__(self) -> None:
        self.condition = threading.Condition()
        self.calls: list[str] = []
        self.messages: list[list[Any]] = []
        self.answer_calls = 0
        self._released = 0

    def wait_started(self, count: int = 1, timeout: float = 20) -> bool:
        with self.condition:
            return self.condition.wait_for(
                lambda: self.answer_calls >= count, timeout
            )

    def release_one(self) -> None:
        with self.condition:
            self._released += 1
            self.condition.notify_all()

    def complete(self, messages: Any, model: str | None = None) -> str:
        self.messages.append(list(messages))
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            self.calls.append("classify")
            return json.dumps({"kind": "question"})
        self.calls.append("answer")
        with self.condition:
            self.answer_calls += 1
            self.condition.notify_all()
            self.condition.wait_for(
                lambda: self._released >= self.answer_calls, 20
            )
        return json.dumps({"kind": "answer", "reply": "The answer."})


class _StreamingClient:
    """A model client whose answer text streams in two pieces."""

    answers_local = True
    supports_stream = True
    last_stream_whole = False

    def __init__(self, first: str, rest: str) -> None:
        self.pieces = [
            '{"kind": "answer", "reply": "' + first,
            rest + '"}',
        ]
        self.hold = threading.Event()
        self.first_taken = threading.Event()
        self.calls: list[str] = []

    def complete(self, messages: Any, model: str | None = None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            self.calls.append("classify")
            return json.dumps({"kind": "question"})
        raise AssertionError("the answer must arrive through the stream")

    def stream(self, messages: Any, model: str | None = None) -> Any:
        self.calls.append("stream")

        def pieces() -> Iterator[str]:
            yield self.pieces[0]
            self.first_taken.set()
            self.hold.wait(20)
            yield self.pieces[1]

        return pieces()


class _WholeStreamingClient:
    """A model client whose whole answer arrives as one streamed piece."""

    answers_local = True
    supports_stream = True
    last_stream_whole = True

    def __init__(self, answer: str) -> None:
        self.answer = answer

    def complete(self, messages: Any, model: str | None = None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            return json.dumps({"kind": "question"})
        raise AssertionError("the answer must arrive through the stream")

    def stream(self, messages: Any, model: str | None = None) -> Any:
        def pieces() -> Iterator[str]:
            yield json.dumps({"kind": "answer", "reply": self.answer})

        return pieces()


class _FileChangesClient:
    """A model client that proposes one file change and waits for a decision."""

    answers_local = True

    def __init__(self) -> None:
        self.calls: list[str] = []

    def complete(self, messages: Any, model: str | None = None) -> str:
        system = str(messages[0].content) if messages else ""
        if "You classify the owner's message" in system:
            self.calls.append("classify")
            return json.dumps({"kind": "question"})
        self.calls.append("answer")
        return json.dumps(
            {
                "kind": "file_changes",
                "reply": "Change the readme.",
                "repo_id": "main",
                "files": [
                    {
                        "path": "README.md",
                        "content": "# app\n\nchanged\n",
                    }
                ],
            }
        )


class _DaemonCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.work = self.root / "work"
        self.userhome = self.root / "userhome"
        for path in (self.home, self.work, self.userhome):
            path.mkdir(parents=True, exist_ok=True)
        self.settings = _settings(self.home)
        self.ledger = Ledger(self.settings.db_path)
        self.addCleanup(self.ledger.close)
        self.project_a = create_project(
            self.settings, self.ledger, "alpha", "The first project."
        )
        self.project_b = create_project(
            self.settings, self.ledger, "beta", "The second project."
        )
        self.record_a = self.ledger.get_project(self.project_a)
        self.record_b = self.ledger.get_project(self.project_b)
        assert self.record_a is not None and self.record_b is not None
        self.layout_a = ProjectLayout.detect(self.record_a["workspace"])
        self.layout_b = ProjectLayout.detect(self.record_b["workspace"])

    def _say_frame(
        self, project_id: str, text: str, request_id: str
    ) -> dict[str, Any]:
        return _request(
            "say",
            {"project": project_id, "text": text, "actor": "owner"},
            {
                "cwd": str(self.work),
                "env": {
                    "PATH": os.environ.get("PATH", ""),
                    "HOME": str(self.userhome),
                    "FORGEL_HOME": str(self.home),
                    "FORGEL_PEAK_POLICY": "always",
                    "FORGEL_MODEL_API_KEY": "",
                },
                "surface": "json",
                "stdin": {"present": False, "isatty": False, "answerable": True},
            },
            request_id=request_id,
        )


class QuestionListingTest(_DaemonCase):
    """Work package 1: pending question listing and project scope."""

    def test_questions_are_listed_in_scope_oldest_first_with_full_content(
        self,
    ) -> None:
        first = questions.ask(
            self.layout_a,
            questions.PRODUCT,
            "Where does the data live?",
            OPTIONS,
        )
        second = questions.ask(
            self.layout_a,
            questions.PLANNER,
            "Which surface do we ship first?",
            OPTIONS[:2],
            multi_select=True,
        )
        other = questions.ask(
            self.layout_b, questions.PRODUCT, "Beta question?", OPTIONS
        )
        with _daemon(self.home) as path:
            result, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertEqual(
                payload["project"], {"id": self.project_a, "name": "alpha"}
            )
            items = payload["questions"]
            self.assertEqual([item["id"] for item in items], [first.id, second.id])
            self.assertEqual(
                items[0]["project"], {"id": self.project_a, "name": "alpha"}
            )
            self.assertEqual(items[0]["agent"], questions.PRODUCT)
            self.assertEqual(items[0]["prompt"], "Where does the data live?")
            self.assertEqual(
                [option["label"] for option in items[0]["options"]],
                ["Local file", "Server database", "No storage"],
            )
            self.assertEqual(
                [option["description"] for option in items[0]["options"]],
                [
                    "One file next to the app",
                    "A database the server owns",
                    "The product keeps nothing",
                ],
            )
            self.assertFalse(items[0]["multi_select"])
            self.assertTrue(items[0]["free_text"])
            self.assertTrue(items[1]["multi_select"])
            self.assertNotIn(other.id, [item["id"] for item in items])

            # The session's selected project scopes the listing as well.
            used, _output = _exchange(
                path,
                _request(
                    "use", {"project": self.project_a, "session": "scoped"}
                ),
            )
            assert used is not None
            self.assertTrue(used["ok"], used)
            scoped, _output = _exchange(
                path, _request("questions", {"session": "scoped"})
            )
            assert scoped is not None
            self.assertEqual(
                [item["id"] for item in scoped["result"]["questions"]],
                [first.id, second.id],
            )

            # With no project set, every project's pending questions come as
            # one ordered list, each labelled with its project.
            unfiltered, _output = _exchange(
                path, _request("questions", {"session": "unfiltered"})
            )
            assert unfiltered is not None
            self.assertTrue(unfiltered["ok"], unfiltered)
            payload = unfiltered["result"]
            self.assertIsNone(payload["project"])
            items = payload["questions"]
            self.assertEqual(
                [(item["id"], item["project"]["id"]) for item in items],
                [
                    (first.id, self.project_a),
                    (second.id, self.project_a),
                    (other.id, self.project_b),
                ],
            )
            self.assertEqual(
                items[2]["project"], {"id": self.project_b, "name": "beta"}
            )

    def test_the_active_project_never_decides_the_question_scope(
        self,
    ) -> None:
        mine = questions.ask(
            self.layout_a, questions.PRODUCT, "Alpha?", OPTIONS
        )
        other = questions.ask(
            self.layout_b, questions.PRODUCT, "Beta?", OPTIONS
        )
        created = task_store.create_task(
            self.layout_b, "Beta work", ["Make beta"], ["Beta works"]
        )
        task_store.update_task(
            self.layout_b, str(created["id"]), status="running"
        )
        active = project_resolution.active_project(self.ledger)
        assert active is not None
        self.assertEqual(str(active["id"]), self.project_b)
        with _daemon(self.home) as path:
            scoped, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert scoped is not None
            self.assertTrue(scoped["ok"], scoped)
            self.assertEqual(
                [item["id"] for item in scoped["result"]["questions"]],
                [mine.id],
            )

            unfiltered, _output = _exchange(
                path, _request("questions", {"session": "no-project"})
            )
            assert unfiltered is not None
            self.assertTrue(unfiltered["ok"], unfiltered)
            self.assertIsNone(unfiltered["result"]["project"])
            self.assertEqual(
                [
                    (item["id"], item["project"]["id"])
                    for item in unfiltered["result"]["questions"]
                ],
                [
                    (mine.id, self.project_a),
                    (other.id, self.project_b),
                ],
            )

    def test_unknown_project_and_unknown_question_are_structured_errors(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        with _daemon(self.home) as path:
            result, _output = _exchange(
                path, _request("questions", {"project": "missing-project"})
            )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "operation_failed")
            self.assertIn("unknown project", result["error"]["message"])

            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": "no-such-question",
                        "options": ["Local file"],
                    },
                ),
            )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "operation_failed")
            self.assertIn("no question", result["error"]["message"])

            # Another project's question is invisible in explicit-project mode.
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_b,
                        "question_id": asked.id,
                        "options": ["Local file"],
                    },
                ),
            )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(
                [item.id for item in questions.pending(self.layout_a)],
                [asked.id],
            )

            # Declining an unknown question or another project's question
            # fails and leaves that project's question untouched.
            for params in (
                {
                    "project": self.project_a,
                    "question_id": "no-such-question",
                    "decline": True,
                },
                {
                    "project": self.project_b,
                    "question_id": asked.id,
                    "decline": True,
                },
            ):
                result, _output = _exchange(
                    path, _request("answer", params)
                )
                assert result is not None
                self.assertFalse(result["ok"], (params, result))
                self.assertEqual(
                    result["error"]["code"], "operation_failed"
                )
                self.assertTrue(result["error"]["message"])
            stored = questions.get(self.layout_a, asked.id)
            self.assertEqual(stored.status, questions.PENDING)
            self.assertIsNone(stored.answer)

    def test_reading_an_empty_scope_succeeds_and_says_there_are_none(
        self,
    ) -> None:
        with _daemon(self.home) as path:
            for params in (
                {"project": self.project_a},
                {"session": "none-selected"},
            ):
                result, _output = _exchange(
                    path, _request("questions", params)
                )
                assert result is not None
                self.assertTrue(result["ok"], result)
                payload = result["result"]
                self.assertTrue(payload["ok"], payload)
                self.assertEqual(payload["questions"], [])
                self.assertEqual(payload["error"], "")
                self.assertTrue(payload["text"].strip())
                self.assertIn("No decision", payload["text"])

    def test_listing_is_read_only_and_gates_are_never_questions(self) -> None:
        self.ledger.set_checkpoint(self.project_a, "approval")
        gate = approvals.record_approval(
            self.ledger,
            self.project_a,
            scope="staging",
            actor="@owner",
            notes="ship it",
        )
        asked = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        with self.assertRaises(questions.QuestionNotAllowed):
            questions.ask(self.layout_a, "coding", "Not allowed?", OPTIONS)
        self.assertEqual(
            [item.id for item in questions.pending(self.layout_a)], [asked.id]
        )
        with _daemon(self.home) as path:
            for _ in range(2):
                result, _output = _exchange(
                    path, _request("questions", {"project": self.project_a})
                )
                assert result is not None
                self.assertTrue(result["ok"], result)
                self.assertEqual(
                    [item["id"] for item in result["result"]["questions"]],
                    [asked.id],
                )
            stored = questions.get(self.layout_a, asked.id)
            self.assertEqual(stored.status, questions.PENDING)
            self.assertIsNone(stored.answer)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )
            latest = approvals.latest_approval(
                self.ledger, self.project_a, "staging"
            )
            assert latest is not None
            self.assertEqual(latest["decision"], gate["decision"])
            self.assertEqual(
                [item["seq"] for item in self.ledger.approvals(self.project_a)],
                [gate["seq"]],
            )


class QuestionAnswerTest(_DaemonCase):
    """Work packages 2 and 3: answering, validation and single delivery."""

    def test_answer_forms_record_the_decision_and_deliver_it_once(self) -> None:
        with _daemon(self.home) as path:
            single = questions.ask(
                self.layout_a, questions.PRODUCT, "Where?", OPTIONS
            )
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": single.id,
                        "options": ["Server database"],
                    },
                ),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            payload = result["result"]
            self.assertEqual(payload["question"]["status"], questions.ANSWERED)
            decision = payload["decision"]
            self.assertEqual(decision["question"], single.id)
            self.assertEqual(decision["agent"], questions.PRODUCT)
            self.assertFalse(decision["declined"])
            self.assertFalse(decision["own_text"])
            self.assertEqual(
                [item["label"] for item in decision["choices"]],
                ["Server database"],
            )
            self.assertEqual(
                decision["choices"][0]["description"],
                "A database the server owns",
            )
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [single.id])
            questions.deliver(self.layout_a, ready)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )

            own = questions.ask(
                self.layout_a, questions.PRODUCT, "Your own words?", OPTIONS
            )
            words = "Keep it in ./data.db, exactly as typed."
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": own.id,
                        "text": words,
                    },
                ),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            decision = result["result"]["decision"]
            self.assertTrue(decision["own_text"])
            self.assertEqual(decision["text"], words)
            self.assertEqual(decision["choices"], [])
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [own.id])
            questions.deliver(self.layout_a, ready)

            multi = questions.ask(
                self.layout_a,
                questions.PRODUCT,
                "Which exports do you need?",
                OPTIONS,
                multi_select=True,
            )
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": multi.id,
                        "options": ["No storage", "Local file"],
                        "text": "Also keep an export.",
                    },
                ),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            decision = result["result"]["decision"]
            self.assertEqual(
                [item["label"] for item in decision["choices"]],
                ["Local file", "No storage"],
            )
            self.assertEqual(decision["text"], "Also keep an export.")
            self.assertTrue(decision["own_text"])
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [multi.id])
            questions.deliver(self.layout_a, ready)

            declined = questions.ask(
                self.layout_a, questions.PRODUCT, "Decline?", OPTIONS
            )
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": declined.id,
                        "decline": True,
                    },
                ),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            self.assertEqual(
                result["result"]["question"]["status"], questions.DECLINED
            )
            self.assertTrue(result["result"]["decision"]["declined"])
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [declined.id])
            self.assertEqual(ready[0].status, questions.DECLINED)
            questions.deliver(self.layout_a, ready)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )

    def test_invalid_answers_are_refused_and_leave_the_question_open(
        self,
    ) -> None:
        single = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        multi = questions.ask(
            self.layout_a,
            questions.PRODUCT,
            "Which exports?",
            OPTIONS,
            multi_select=True,
        )
        with _daemon(self.home) as path:
            attempts = [
                {"project": self.project_a, "question_id": single.id},
                {
                    "project": self.project_a,
                    "question_id": single.id,
                    "options": ["Bogus"],
                },
                {
                    "project": self.project_a,
                    "question_id": single.id,
                    "options": ["Local file", "No storage"],
                },
                {
                    "project": self.project_a,
                    "question_id": single.id,
                    "options": ["Local file"],
                    "text": "Keep it in ./data.db",
                },
                {"project": self.project_a, "question_id": multi.id},
                {
                    "project": self.project_a,
                    "question_id": "no-such-question",
                    "text": "x",
                },
            ]
            for params in attempts:
                result, _output = _exchange(
                    path, _request("answer", params)
                )
                assert result is not None
                self.assertFalse(result["ok"], (params, result))
                self.assertEqual(
                    result["error"]["code"], "operation_failed", result
                )
                self.assertTrue(result["error"]["message"])
            self.assertEqual(
                [item.id for item in questions.pending(self.layout_a)],
                [single.id, multi.id],
            )
            self.assertIsNone(questions.get(self.layout_a, single.id).answer)
            self.assertIsNone(questions.get(self.layout_a, multi.id).answer)

            settled, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": single.id,
                        "options": ["Local file"],
                    },
                ),
            )
            assert settled is not None
            self.assertTrue(settled["ok"], settled)
            again, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": single.id,
                        "options": ["No storage"],
                    },
                ),
            )
            assert again is not None
            self.assertFalse(again["ok"])
            stored = questions.get(self.layout_a, single.id)
            self.assertEqual(
                [item["label"] for item in stored.answer["choices"]],
                ["Local file"],
            )

    def test_a_group_of_questions_delivers_only_after_every_one_settles(
        self,
    ) -> None:
        first = questions.ask(
            self.layout_a, questions.PRODUCT, "First?", OPTIONS
        )
        second = questions.ask(
            self.layout_a, questions.PRODUCT, "Second?", OPTIONS
        )
        planner = questions.ask(
            self.layout_a, questions.PLANNER, "Planner?", OPTIONS
        )
        with _daemon(self.home) as path:
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": first.id,
                        "options": ["Local file"],
                    },
                ),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            self.assertEqual(
                questions.pending(self.layout_a, questions.PRODUCT), [second]
            )
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )
            result, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": second.id,
                        "text": "mine",
                    },
                ),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual(
                [item.id for item in ready], [first.id, second.id]
            )
            self.assertEqual(
                [item.id for item in questions.pending(self.layout_a)],
                [planner.id],
            )
            self.assertEqual(
                questions.decision(questions.get(self.layout_a, first.id))[
                    "choices"
                ][0]["label"],
                "Local file",
            )
            self.assertEqual(
                questions.decision(questions.get(self.layout_a, second.id))[
                    "text"
                ],
                "mine",
            )
            questions.deliver(self.layout_a, ready)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )

    def test_answering_through_the_api_lets_a_waiting_agent_continue(
        self,
    ) -> None:
        product.save(
            self.layout_a,
            {
                "goal": "A product with one goal.",
                "stacks": [],
                "repositories": [],
                "decisions": [
                    {
                        "id": "D-001",
                        "decision": "The product stays local.",
                        "source": "owner",
                    }
                ],
                "roadmap": {"milestones": []},
            },
        )
        contradiction = {
            "goal": "A product with one goal.",
            "stacks": [],
            "repositories": [],
            "decisions": [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                }
            ],
            "roadmap": {"milestones": []},
            "question": {
                "question": "Local or hosted?",
                "options": [
                    {"label": "local", "description": "Runs on my machine"},
                    {"label": "hosted", "description": "Runs on a server"},
                ],
            },
            "reason": "contradicts D-001",
        }
        asked = product.refresh(
            self.settings,
            self.ledger,
            self.record_a,
            "Make it hosted.",
            ScriptedModelClient([json.dumps(contradiction)]),
            log=lambda _message: None,
        )
        self.assertEqual(asked["question"], "Local or hosted?")
        self.assertEqual(
            len(questions.pending(self.layout_a, questions.PRODUCT)), 1
        )
        with _daemon(self.home) as path:
            listing, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert listing is not None
            self.assertTrue(listing["ok"], listing)
            question_id = listing["result"]["questions"][0]["id"]
            words = "Hosted, because the team shares it."
            answer, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": question_id,
                        "text": words,
                    },
                ),
            )
            assert answer is not None
            self.assertTrue(answer["ok"], answer)
            self.assertEqual(
                answer["result"]["question"]["status"], questions.ANSWERED
            )
        resumed = {
            "goal": "A product with one goal.",
            "stacks": [],
            "repositories": [],
            "decisions": [
                {
                    "id": "D-001",
                    "decision": "The product stays local.",
                    "source": "owner",
                },
                {
                    "id": "D-002",
                    "decision": "The product runs hosted.",
                    "source": "owner",
                },
            ],
            "roadmap": {"milestones": []},
        }
        next_client = ScriptedModelClient([json.dumps(resumed)])
        saved = product.refresh(
            self.settings,
            self.ledger,
            self.record_a,
            "Make it hosted.",
            next_client,
            log=lambda _message: None,
        )
        prompt = next_client.requests[0][1].content
        self.assertIn("Owner decisions on your questions", prompt)
        self.assertIn(words, prompt)
        self.assertIn(question_id, prompt)
        self.assertEqual(len(saved["decisions"]), 2)
        self.assertEqual(
            questions.deliveries(self.layout_a, questions.PRODUCT), []
        )

    def test_settled_answers_and_declines_keep_their_existing_semantics(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        with _daemon(self.home) as path:
            declined, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "decline": True,
                    },
                ),
            )
            assert declined is not None
            self.assertTrue(declined["ok"], declined)
            self.assertEqual(
                declined["result"]["question"]["status"], questions.DECLINED
            )
            decision = declined["result"]["decision"]
            self.assertTrue(decision["declined"])
            self.assertEqual(decision["choices"], [])
            self.assertEqual(decision["text"], "")
            self.assertFalse(decision["own_text"])
            listing, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert listing is not None
            self.assertTrue(listing["ok"], listing)
            self.assertEqual(listing["result"]["questions"], [])
            declined_again, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "decline": True,
                    },
                ),
            )
            assert declined_again is not None
            self.assertFalse(declined_again["ok"])
            self.assertEqual(
                declined_again["error"]["code"], "operation_failed"
            )
            stored = questions.get(self.layout_a, asked.id)
            self.assertEqual(stored.status, questions.DECLINED)
            self.assertTrue(stored.answer["declined"])

            answered, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "options": ["Local file"],
                    },
                ),
            )
            assert answered is not None
            self.assertTrue(answered["ok"], answered)
            self.assertEqual(
                answered["result"]["question"]["status"], questions.ANSWERED
            )
            self.assertFalse(answered["result"]["decision"]["declined"])
            self.assertEqual(
                [
                    item["label"]
                    for item in answered["result"]["decision"]["choices"]
                ],
                ["Local file"],
            )
            rejected_decline, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "decline": True,
                    },
                ),
            )
            assert rejected_decline is not None
            self.assertFalse(rejected_decline["ok"])
            self.assertEqual(
                rejected_decline["error"]["code"], "operation_failed"
            )
            stored = questions.get(self.layout_a, asked.id)
            self.assertEqual(stored.status, questions.ANSWERED)
            self.assertEqual(
                [item["label"] for item in stored.answer["choices"]],
                ["Local file"],
            )
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [asked.id])
            questions.deliver(self.layout_a, ready)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )

    def test_a_declined_planner_question_resumes_the_plan_when_answered(
        self,
    ) -> None:
        from forgel.planner import plan_project
        from forgel.program_manifest import set_entries
        from forgel.tasks import list_tasks

        set_entries(
            self.layout_a,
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
        (self.layout_a.repo_path("main")).mkdir(parents=True, exist_ok=True)
        asked = questions.ask(
            self.layout_a,
            questions.PLANNER,
            "Should the endpoint be public?",
            [
                {"label": "public", "description": "Anyone can call it"},
                {
                    "label": "team only",
                    "description": "Only the team calls it",
                },
            ],
        )
        with _daemon(self.home) as path:
            declined, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "decline": True,
                    },
                ),
            )
            assert declined is not None
            self.assertTrue(declined["ok"], declined)
            paused = plan_project(
                self.settings,
                self.ledger,
                self.record_a,
                "Should the endpoint be public?",
                client=ScriptedModelClient([]),
                log=lambda _message: None,
            )
            self.assertTrue(paused.paused)
            self.assertEqual(paused.tasks, [])
            self.assertIn("no decision was given", paused.paused_reason)

            words = "Public, because the team checks it from outside."
            answered, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "text": words,
                    },
                ),
            )
            assert answered is not None
            self.assertTrue(answered["ok"], answered)
            self.assertEqual(
                answered["result"]["question"]["status"], questions.ANSWERED
            )
        next_client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "notes": "One step.",
                        "tasks": [
                            {
                                "title": "Add a health endpoint",
                                "summary": "Expose GET /health",
                                "repo_id": "main",
                            }
                        ],
                    }
                ),
                json.dumps(
                    {
                        "problem": "No health endpoint",
                        "outcome": "GET /health returns 200",
                        "scope": ["the health endpoint"],
                        "non_goals": [],
                        "requirements": ["Expose GET /health"],
                        "acceptance": ["GET /health returns 200"],
                        "constraints": [],
                        "assumptions": [],
                        "risks": [],
                    }
                ),
                json.dumps({"sufficient": True, "findings": []}),
            ]
        )
        resumed = plan_project(
            self.settings,
            self.ledger,
            self.record_a,
            "Should the endpoint be public?",
            client=next_client,
            log=lambda _message: None,
        )
        self.assertFalse(resumed.paused)
        self.assertTrue(list_tasks(self.layout_a))
        self.assertIn(words, next_client.requests[0][1].content)

    def test_simultaneous_answers_settle_a_question_exactly_once(self) -> None:
        asked = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        with _daemon(self.home) as path:
            answers: list[dict[str, Any]] = []
            lock = threading.Lock()

            def answer(label: str) -> None:
                result, _output = _exchange(
                    path,
                    _request(
                        "answer",
                        {
                            "project": self.project_a,
                            "question_id": asked.id,
                            "options": [label],
                        },
                    ),
                )
                assert result is not None
                with lock:
                    answers.append(result)

            threads = [
                threading.Thread(target=answer, args=(label,))
                for label in ("Local file", "No storage")
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
            self.assertEqual(len(answers), 2, answers)
            winners = [item for item in answers if item["ok"]]
            losers = [item for item in answers if not item["ok"]]
            self.assertEqual(len(winners), 1, answers)
            self.assertEqual(len(losers), 1, answers)
            self.assertEqual(
                losers[0]["error"]["code"], "operation_failed"
            )
            stored = questions.get(self.layout_a, asked.id)
            self.assertEqual(stored.status, questions.ANSWERED)
            self.assertEqual(len(stored.answer["choices"]), 1)
            self.assertEqual(
                winners[0]["result"]["decision"]["choices"][0]["label"],
                stored.answer["choices"][0]["label"],
            )
            listing, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert listing is not None
            self.assertEqual(listing["result"]["questions"], [])
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [asked.id])
            questions.deliver(self.layout_a, ready)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )


class InterruptionTest(_DaemonCase):
    """Work packages 5 and 6: interrupting a request in flight."""

    def test_interrupting_a_running_request_stops_it_and_keeps_the_session(
        self,
    ) -> None:
        client = _HeldClient()
        with _daemon(self.home, client=client) as path:
            say = _SayConnection(
                path, self._say_frame(self.project_a, "hello first", "req-1")
            )
            self.assertTrue(
                client.wait_started(1), "the answer step did not start"
            )
            interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-1", "project": self.project_a},
                    request_id="req-2",
                ),
            )
            time.sleep(0.2)
            client.release_one()
            interrupt_result = interrupt()
            say_result = say.finish()

            self.assertTrue(interrupt_result["ok"], interrupt_result)
            payload = interrupt_result["result"]
            self.assertEqual(payload["kind"], "interrupt")
            self.assertTrue(payload["interrupted"])
            self.assertEqual(payload["request_id"], "req-1")
            self.assertEqual(payload["operation"], "say")
            self.assertEqual(interrupt_result["request_id"], "req-2")

            assert say_result is not None
            self.assertFalse(say_result["ok"])
            self.assertEqual(say_result["error"]["code"], "interrupted")
            self.assertEqual(say_result["request_id"], "req-1")
            inner = say_result["result"]
            self.assertEqual(inner["kind"], "interrupted")
            self.assertFalse(inner["ok"])
            self.assertTrue(inner["interrupted"])
            self.assertEqual(inner["error"], "the request was interrupted")
            # The step in progress finished; no later step of it started.
            self.assertEqual(client.answer_calls, 1)
            self.assertEqual(client.calls, ["classify", "answer"])

            # The daemon keeps serving.
            served, _output = _exchange(path, _request("projects", {}))
            assert served is not None
            self.assertTrue(served["ok"], served)

            # The session stays usable with its dialogue context.
            history = session_store.conversation(
                self.ledger, "local", limit=20
            )
            self.assertEqual(
                [item["role"] for item in history], ["user"], history
            )
            second = _SayConnection(
                path,
                self._say_frame(self.project_a, "second message", "req-3"),
            )
            self.assertTrue(client.wait_started(2))
            client.release_one()
            second_result = second.finish()
            assert second_result is not None
            self.assertTrue(second_result["ok"], second_result)
            self.assertEqual(second_result["result"]["kind"], "answer")
            self.assertIn("The answer.", second_result["result"]["text"])
            self.assertEqual(client.answer_calls, 2)
            later = client.messages[-1]
            self.assertTrue(
                any("hello first" in str(item.content) for item in later)
            )

    def test_a_partially_delivered_answer_is_kept_and_marked_interrupted(
        self,
    ) -> None:
        client = _StreamingClient(
            "Part of the answer.", ' The rest of it."'
        )
        with _daemon(self.home, client=client) as path:
            say = _SayConnection(
                path,
                self._say_frame(
                    self.project_a, "stream please", "stream-1"
                ),
            )
            appeared = say.wait_output(
                lambda text: '"kind": "text"' in text
                and "Part of the answer." in text
            )
            self.assertTrue(
                appeared, f"the partial answer never arrived: {say.output}"
            )
            interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "stream-1", "project": self.project_a},
                ),
            )
            time.sleep(0.2)
            client.hold.set()
            interrupt_result = interrupt()
            say_result = say.finish()

            self.assertTrue(
                interrupt_result["result"]["interrupted"], interrupt_result
            )
            assert say_result is not None
            self.assertFalse(say_result["ok"])
            self.assertEqual(say_result["error"]["code"], "interrupted")
            inner = say_result["result"]
            self.assertEqual(inner["kind"], "interrupted")
            self.assertEqual(inner["text"], "Part of the answer.")
            output = "".join(say.output)
            self.assertNotIn("rest of it", output)
            lines = [
                json.loads(line)
                for line in output.splitlines()
                if line.strip()
            ]
            texts = [line for line in lines if line.get("kind") == "text"]
            self.assertEqual(
                "".join(item["text"] for item in texts),
                "Part of the answer.",
            )
            self.assertTrue(all(item["live"] for item in texts))

            history = session_store.conversation(
                self.ledger, "local", limit=20
            )
            assistants = [
                item for item in history if item["role"] == "assistant"
            ]
            self.assertEqual(len(assistants), 1, history)
            self.assertEqual(assistants[0]["text"], "Part of the answer.")
            self.assertTrue(assistants[0].get("interrupted"), assistants)

    def test_streamed_answer_text_names_the_project_it_belongs_to(self) -> None:
        client = _WholeStreamingClient("Answer in one piece.")
        with _daemon(self.home, client=client) as path:
            result, output = _exchange(
                path,
                self._say_frame(self.project_a, "stream please", "stream-2"),
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            lines = [
                json.loads(line)
                for line in output.splitlines()
                if line.strip()
            ]
            texts = [line for line in lines if line.get("kind") == "text"]
            self.assertTrue(texts, output)
            self.assertEqual(
                "".join(str(item.get("text") or "") for item in texts),
                "Answer in one piece.",
            )
            self.assertTrue(
                all(item.get("project") == self.project_a for item in texts),
                texts,
            )

    def test_interrupting_a_request_waiting_for_confirmation_keeps_it_undecided(
        self,
    ) -> None:
        set_entries(
            self.layout_a,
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
        repo = self.layout_a.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        readme = repo / "README.md"
        readme.write_text("# app\n", encoding="utf-8")
        client = _FileChangesClient()
        with _daemon(self.home, client=client) as path:
            frame = self._say_frame(
                self.project_a, "change the readme", "confirm-1"
            )
            frame["context"]["stdin"] = {
                "present": True,
                "isatty": False,
                "answerable": True,
            }
            say = _SayConnection(path, frame)
            self.assertTrue(
                say.wait_output(lambda text: '"kind": "proposal"' in text),
                f"the proposal never arrived: {say.output}",
            )
            # Other client operations are served while this request waits for
            # the owner's decision, without waiting for the request to end.
            started = time.monotonic()
            status, _output = _exchange(
                path, _request("status", {"project": self.project_a})
            )
            self.assertLess(time.monotonic() - started, 10.0)
            assert status is not None
            self.assertTrue(status["ok"], status)
            listing, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert listing is not None
            self.assertTrue(listing["ok"], listing)

            interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {
                        "request_id": "confirm-1",
                        "project": self.project_a,
                    },
                ),
            )
            interrupt_result = interrupt()
            say_result = say.finish()
            self.assertTrue(
                interrupt_result["result"]["interrupted"], interrupt_result
            )
            assert say_result is not None
            self.assertFalse(say_result["ok"])
            self.assertEqual(say_result["error"]["code"], "interrupted")
            inner = say_result["result"]
            self.assertEqual(inner["kind"], "interrupted")
            self.assertTrue(inner["interrupted"])
            self.assertEqual(
                readme.read_text(encoding="utf-8"),
                "# app\n",
                "the interrupted request applied no change",
            )
            output = "".join(say.output)
            self.assertNotIn('"kind": "decision"', output)
            # A decision delivered after the interruption changes no file.
            after = http_support.post_input(
                path,
                "confirm-1",
                "stdin",
                json.dumps({"decision": "accept", "proposal": "p1"}) + "\n",
            )
            self.assertTrue(after.get("ok"), after)
            time.sleep(0.1)
            self.assertEqual(readme.read_text(encoding="utf-8"), "# app\n")

    def test_interrupting_unknown_finished_or_other_project_changes_nothing(
        self,
    ) -> None:
        client = _HeldClient()
        with _daemon(self.home, client=client) as path:
            unknown, _output = _exchange(
                path,
                _request(
                    "interrupt",
                    {"request_id": "never-sent"},
                    request_id="i-0",
                ),
            )
            assert unknown is not None
            self.assertTrue(unknown["ok"], unknown)
            self.assertFalse(unknown["result"]["interrupted"])
            self.assertEqual(unknown["result"]["reason"], "unknown")
            self.assertIn(
                "Nothing was interrupted", unknown["result"]["text"]
            )

            # Another project's scope never interrupts a running request; the
            # request completes with its natural outcome.
            say = _SayConnection(
                path, self._say_frame(self.project_a, "first", "req-a")
            )
            self.assertTrue(client.wait_started(1))
            wrong = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-a", "project": self.project_b},
                    request_id="i-1",
                ),
            )
            time.sleep(0.2)
            client.release_one()
            wrong_result = wrong()
            say_result = say.finish()
            self.assertTrue(wrong_result["ok"], wrong_result)
            self.assertFalse(wrong_result["result"]["interrupted"])
            self.assertEqual(wrong_result["result"]["reason"], "unknown")
            assert say_result is not None
            self.assertTrue(say_result["ok"], say_result)
            self.assertEqual(say_result["result"]["kind"], "answer")

            finished, _output = _exchange(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-a", "project": self.project_a},
                ),
            )
            assert finished is not None
            self.assertTrue(finished["ok"], finished)
            self.assertFalse(finished["result"]["interrupted"])
            self.assertEqual(finished["result"]["reason"], "finished")

            # Repeating an interruption of a running request has no further
            # effect.
            second = _SayConnection(
                path, self._say_frame(self.project_a, "second", "req-b")
            )
            self.assertTrue(client.wait_started(2))
            first_interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-b", "project": self.project_a},
                ),
            )
            time.sleep(0.3)
            second_interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-b", "project": self.project_a},
                ),
            )
            time.sleep(0.3)
            client.release_one()
            first_result = first_interrupt()
            second_result = second_interrupt()
            second_say = second.finish()
            outcomes = [
                first_result["result"],
                second_result["result"],
            ]
            self.assertEqual(
                sorted(item["interrupted"] for item in outcomes),
                [False, True],
                outcomes,
            )
            repeated = [
                item for item in outcomes if not item["interrupted"]
            ][0]
            self.assertEqual(repeated["reason"], "already_interrupted")
            assert second_say is not None
            self.assertEqual(second_say["error"]["code"], "interrupted")

    def test_interruption_leaves_a_pending_question_and_never_resumes(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        client = _HeldClient()
        with _daemon(self.home, client=client) as path:
            say = _SayConnection(
                path, self._say_frame(self.project_a, "hello", "req-q")
            )
            self.assertTrue(client.wait_started(1))
            interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-q", "project": self.project_a},
                ),
            )
            time.sleep(0.2)
            client.release_one()
            interrupt_result = interrupt()
            say_result = say.finish()
            self.assertTrue(
                interrupt_result["result"]["interrupted"], interrupt_result
            )
            assert say_result is not None
            self.assertEqual(say_result["error"]["code"], "interrupted")

            self.assertEqual(
                [item.id for item in questions.pending(self.layout_a)],
                [asked.id],
            )
            self.assertIsNone(questions.get(self.layout_a, asked.id).answer)
            self.assertEqual(
                questions.deliveries(self.layout_a, questions.PRODUCT), []
            )

            answer, _output = _exchange(
                path,
                _request(
                    "answer",
                    {
                        "project": self.project_a,
                        "question_id": asked.id,
                        "options": ["Local file"],
                    },
                ),
            )
            assert answer is not None
            self.assertTrue(answer["ok"], answer)
            self.assertEqual(
                questions.get(self.layout_a, asked.id).status,
                questions.ANSWERED,
            )
            time.sleep(0.3)
            self.assertEqual(client.answer_calls, 1)
            ready = questions.deliveries(self.layout_a, questions.PRODUCT)
            self.assertEqual([item.id for item in ready], [asked.id])

    def test_a_message_accepted_after_an_interrupted_request_waits_for_it(
        self,
    ) -> None:
        client = _HeldClient()
        with _daemon(self.home, client=client) as path:
            first = _SayConnection(
                path,
                self._say_frame(self.project_a, "first message", "req-first"),
            )
            self.assertTrue(client.wait_started(1))
            second = _exchange_async(
                path, self._say_frame(self.project_a, "second message", "")
            )
            time.sleep(0.3)
            interrupt = _exchange_async(
                path,
                _request(
                    "interrupt",
                    {"request_id": "req-first", "project": self.project_a},
                ),
            )
            time.sleep(0.3)
            client.release_one()
            interrupt_result = interrupt()
            first_result = first.finish()
            self.assertTrue(
                interrupt_result["result"]["interrupted"], interrupt_result
            )
            assert first_result is not None
            self.assertEqual(first_result["error"]["code"], "interrupted")
            # The later message starts only once the interrupted outcome is
            # known, in its arrival order.
            self.assertEqual(client.answer_calls, 1)
            self.assertTrue(client.wait_started(2))
            client.release_one()
            second_result = second()
            self.assertTrue(second_result["ok"], second_result)
            self.assertEqual(second_result["result"]["kind"], "answer")
            history = session_store.conversation(
                self.ledger, "local", limit=20
            )
            self.assertIn(
                "first message",
                [item["text"] for item in history if item["role"] == "user"],
            )
            self.assertIn(
                "The answer.",
                [
                    item["text"]
                    for item in history
                    if item["role"] == "assistant"
                ],
            )

    def test_a_request_identifier_already_in_flight_is_refused(self) -> None:
        client = _HeldClient()
        with _daemon(self.home, client=client) as path:
            say = _SayConnection(
                path,
                self._say_frame(self.project_a, "hello", "req-dup"),
            )
            self.assertTrue(client.wait_started(1))
            duplicate = _exchange_async(
                path, _request("projects", {}, request_id="req-dup")
            )
            time.sleep(0.2)
            client.release_one()
            duplicate_result = duplicate()
            say_result = say.finish()
            self.assertFalse(duplicate_result["ok"], duplicate_result)
            self.assertEqual(
                duplicate_result["error"]["code"], "invalid_params"
            )
            self.assertIn(
                "already in flight", duplicate_result["error"]["message"]
            )
            self.assertEqual(duplicate_result["request_id"], "req-dup")
            assert say_result is not None
            self.assertTrue(say_result["ok"], say_result)
            self.assertEqual(say_result["result"]["kind"], "answer")

            # Once the earlier request ended its identifier is usable again.
            reused = _exchange_async(
                path, _request("projects", {}, request_id="req-dup")
            )
            reused_result = reused()
            self.assertTrue(reused_result["ok"], reused_result)
            self.assertEqual(reused_result["request_id"], "req-dup")

    def test_a_client_issued_request_carries_an_id_and_is_interrupted(
        self,
    ) -> None:
        client = _StreamingClient(
            "Part of the answer.", ' The rest of it."'
        )
        frames: list[dict[str, Any]] = []
        frames_lock = threading.Lock()
        real_send = forwarding._Sender.send

        def spy(sender: Any, item: dict[str, Any]) -> None:
            with frames_lock:
                frames.append(dict(item))
            real_send(sender, item)

        out, err = io.StringIO(), io.StringIO()
        outcome: dict[str, Any] = {}

        def run_client() -> None:
            with contextlib.redirect_stdout(
                out
            ), contextlib.redirect_stderr(err):
                outcome["code"] = forwarding.forward(
                    [
                        "say",
                        "--project",
                        self.project_a,
                        "--text",
                        "stream from the client",
                        "--json",
                        "--home",
                        str(self.home),
                    ]
                )

        with _daemon(self.home, client=client) as path:
            thread = threading.Thread(target=run_client, daemon=True)
            with mock.patch.object(forwarding._Sender, "send", spy):
                try:
                    thread.start()
                    # The client names its request in the frame it forwards.
                    request_id = ""
                    deadline = time.monotonic() + 20
                    while time.monotonic() < deadline:
                        with frames_lock:
                            for item in frames:
                                if (
                                    item.get("type") == "request"
                                    and item.get("operation") == "say"
                                ):
                                    request_id = str(
                                        item.get("request_id") or ""
                                    )
                        if request_id:
                            break
                        time.sleep(0.02)
                    self.assertTrue(
                        request_id,
                        (frames, out.getvalue(), err.getvalue()),
                    )
                    self.assertTrue(
                        client.first_taken.wait(10),
                        "the request never reached its first answer piece",
                    )
                    self.assertEqual(out.getvalue(), "")
                    self.assertEqual(err.getvalue(), "")

                    interrupt = _exchange_async(
                        path,
                        _request(
                            "interrupt",
                            {
                                "request_id": request_id,
                                "project": self.project_a,
                            },
                        ),
                    )
                    time.sleep(0.2)
                    client.hold.set()
                    interrupt_result = interrupt()
                finally:
                    client.hold.set()
                    thread.join(30)

            # The daemon keeps serving after the interruption.
            served, _output = _exchange(path, _request("projects", {}))
            assert served is not None
            self.assertTrue(served["ok"], served)

        self.assertIn("code", outcome)
        self.assertEqual(outcome["code"], 1, out.getvalue())
        self.assertTrue(interrupt_result["ok"], interrupt_result)
        payload = interrupt_result["result"]
        self.assertTrue(payload["interrupted"], payload)
        self.assertEqual(payload["request_id"], request_id)
        self.assertEqual(payload["operation"], "say")

        with frames_lock:
            results = [
                item
                for item in frames
                if item.get("type") == "result"
                and item.get("operation") == "say"
            ]
        self.assertEqual(len(results), 1, results)
        terminal = results[0]
        self.assertEqual(terminal["request_id"], request_id)
        self.assertFalse(terminal["ok"], terminal)
        self.assertEqual(terminal["error"]["code"], "interrupted")
        self.assertEqual(terminal["result"]["kind"], "interrupted")
        self.assertEqual(terminal["result"]["text"], "Part of the answer.")
        self.assertTrue(terminal["result"]["interrupted"])

        lines = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        self.assertEqual(len(lines), 1, out.getvalue())
        closing = lines[0]
        self.assertFalse(closing["ok"], closing)
        self.assertEqual(closing["kind"], "interrupted")
        self.assertEqual(closing["text"], "Part of the answer.")
        self.assertTrue(closing["interrupted"], closing)
        self.assertEqual(closing["error"], "the request was interrupted")
        self.assertNotIn("kind\": \"text", out.getvalue())
        self.assertNotIn("rest of it", out.getvalue())

    def test_interruption_outcomes_are_distinct_and_only_accepted_stops(
        self,
    ) -> None:
        registry = api_requests.Registry()
        busy = registry.begin("busy", "plan", self.project_a)
        not_interruptible = api_questions.interrupt_request(
            self.home,
            {"request_id": "busy", "project": self.project_a},
            registry,
        )
        self.assertTrue(not_interruptible["ok"], not_interruptible)
        self.assertFalse(not_interruptible["interrupted"])
        self.assertEqual(not_interruptible["reason"], "not_interruptible")
        self.assertEqual(not_interruptible["operation"], "plan")
        self.assertEqual(
            not_interruptible["project"],
            {"id": self.project_a, "name": "alpha"},
        )
        self.assertFalse(busy.stop.is_set())
        with self.assertRaises(api_requests.RequestConflict):
            registry.begin("busy", "say", self.project_a, interruptible=True)

        talking = registry.begin(
            "talk", "say", self.project_a, interruptible=True
        )
        accepted = api_questions.interrupt_request(
            self.home,
            {"request_id": "talk", "project": self.project_a},
            registry,
        )
        self.assertTrue(accepted["ok"], accepted)
        self.assertTrue(accepted["interrupted"])
        self.assertEqual(accepted["reason"], "")
        self.assertEqual(accepted["operation"], "say")
        self.assertTrue(talking.stop.is_set())
        again = api_questions.interrupt_request(
            self.home,
            {"request_id": "talk", "project": self.project_a},
            registry,
        )
        self.assertFalse(again["interrupted"])
        self.assertEqual(again["reason"], "already_interrupted")
        registry.finish(talking)
        finished = api_questions.interrupt_request(
            self.home,
            {"request_id": "talk", "project": self.project_a},
            registry,
        )
        self.assertFalse(finished["interrupted"])
        self.assertEqual(finished["reason"], "finished")
        self.assertEqual(finished["operation"], "say")
        unknown = api_questions.interrupt_request(
            self.home, {"request_id": "missing"}, registry
        )
        self.assertFalse(unknown["interrupted"])
        self.assertEqual(unknown["reason"], "unknown")
        self.assertNotIn("project", unknown)
        self.assertTrue(unknown["text"].startswith("Nothing was interrupted"))

    def test_structured_errors_and_version_mismatch_change_nothing(
        self,
    ) -> None:
        asked = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        with _daemon(self.home) as path:
            result, _output = _exchange(
                path, _request("interrupt", {})
            )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "invalid_params")

            result, _output = _exchange(
                path,
                _request("interrupt", {"request_id": "x", "project": 7}),
            )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "invalid_params")

            bad = _request("questions", {"project": self.project_a})
            bad["request_id"] = "   "
            result, _output = _exchange(path, bad)
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "invalid_params")

            result, _output = _exchange(
                path,
                _request(
                    "interrupt",
                    {"request_id": "x", "project": "missing-project"},
                ),
            )
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "operation_failed")
            self.assertIn("unknown project", result["error"]["message"])

            for frame in (
                {
                    **_request("questions", {"project": self.project_a}),
                    "api_version": 99,
                },
                {
                    **_request(
                        "answer",
                        {
                            "project": self.project_a,
                            "question_id": asked.id,
                            "options": ["Local file"],
                        },
                    ),
                    "api_version": 99,
                },
                {
                    **_request("interrupt", {"request_id": "x"}),
                    "api_version": 99,
                },
            ):
                result, _output = _exchange(path, frame)
                assert result is not None
                self.assertFalse(result["ok"])
                self.assertEqual(
                    result["error"]["code"], "version_mismatch"
                )
                self.assertEqual(result["error"]["client_version"], 99)
                self.assertEqual(result["error"]["supported_versions"], [1])
                self.assertIn("99", result["error"]["message"])
                self.assertIn("1", result["error"]["message"])
                self.assertIn("mismatch", result["error"]["message"])

            result, _output = _exchange(path, "not a json object")
            assert result is not None
            self.assertFalse(result["ok"])
            self.assertEqual(result["error"]["code"], "malformed_request")

            stored = questions.get(self.layout_a, asked.id)
            self.assertEqual(stored.status, questions.PENDING)
            self.assertIsNone(stored.answer)
            result, _output = _exchange(
                path, _request("questions", {"project": self.project_a})
            )
            assert result is not None
            self.assertTrue(result["ok"], result)
            self.assertEqual(
                [item["id"] for item in result["result"]["questions"]],
                [asked.id],
            )


class QuestionCommandSurfaceTest(_DaemonCase):
    """Work package 8: the existing questions command keeps its behaviour."""

    def _command(
        self, argv: list[str]
    ) -> tuple[int, str, str]:
        """Run one CLI command through the forwarding layer."""

        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(
            os.environ,
            {
                "FORGEL_HOME": str(self.home),
                "FORGEL_PEAK_POLICY": "always",
                "FORGEL_MODEL_API_KEY": "",
            },
            clear=False,
        ):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(
                err
            ):
                code = forwarding.forward(argv)
        return code, out.getvalue(), err.getvalue()

    def test_the_questions_command_keeps_its_project_scope(self) -> None:
        mine = questions.ask(
            self.layout_a, questions.PRODUCT, "Where?", OPTIONS
        )
        questions.ask(self.layout_b, questions.PRODUCT, "Beta?", OPTIONS)
        with _daemon(self.home) as path:
            self.assertTrue(path.exists())
            code, out, err = self._command(
                ["questions", "--json", "--home", str(self.home)]
            )
            self.assertEqual(code, 1, out)
            payload = json.loads(out.strip())
            self.assertFalse(payload["ok"])
            self.assertIn("no project selected", payload["error"])
            self.assertIn("error:", err)

            code, out, _err = self._command(
                [
                    "questions",
                    "--project",
                    self.project_a,
                    "--json",
                    "--home",
                    str(self.home),
                ]
            )
            self.assertEqual(code, 0, out)
            payload = json.loads(out.strip())
            self.assertTrue(payload["ok"], payload)
            self.assertEqual(
                [item["id"] for item in payload["questions"]], [mine.id]
            )
            # The parameterized command keeps its own entry shape: the API's
            # per-question project label belongs to the API operation only.
            self.assertNotIn("project", payload["questions"][0])
            self.assertEqual(
                payload["project"], {"id": self.project_a, "name": "alpha"}
            )


if __name__ == "__main__":
    unittest.main()
