from __future__ import annotations

import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any, Sequence
from unittest.mock import patch

from forgel import entry
from forgel.agent import load_history
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.live import LiveSession, open_session
from forgel.model import (
    ModelConfig,
    ModelError,
    ModelMessage,
    OpenAICompatibleClient,
    ScriptedModelClient,
)
from forgel.program_manifest import set_entries
from forgel.projects import ProjectError, create_project
from forgel.session import conversation
from forgel.tasks import list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]
CLASSIFY_MARKER = "You classify the owner's message"


def _answer(text: str) -> str:
    return json.dumps({"kind": "answer", "reply": text})


def _action(action: str, **args: Any) -> str:
    return json.dumps(
        {"kind": "action", "action": action, "action_args": args}
    )


def _classifying(messages: Sequence[ModelMessage]) -> bool:
    return bool(
        messages
        and messages[0].role == "system"
        and CLASSIFY_MARKER in messages[0].content
    )


class _GatedClient:
    """Answer the first round at once, hold the second until the test agrees."""

    def __init__(self, first: str, second: str) -> None:
        self.first = first
        self.second = second
        self.release = threading.Event()
        self.requests: list[list[ModelMessage]] = []
        self._rounds = 0

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.requests.append(list(messages))
        if _classifying(messages):
            return json.dumps({"kind": "question"})
        self._rounds += 1
        if self._rounds == 1:
            return self.first
        self.release.wait(timeout=20)
        return self.second


class _FlakyClient:
    """Fail a number of calls, then answer; records what it was asked."""

    def __init__(
        self,
        answer: str,
        failures: int,
        error: str = "the model is unavailable",
    ) -> None:
        self.answer = answer
        self.failures = failures
        self.error = error
        self.requests: list[list[ModelMessage]] = []

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.requests.append(list(messages))
        if _classifying(messages):
            return json.dumps({"kind": "question"})
        if self.failures:
            self.failures -= 1
            raise ModelError(self.error)
        return self.answer


class _StreamingClient:
    """Hand an answer over in the pieces its source produces, under test control.

    ``rounds`` holds one list of pieces per answer request; a value that is an
    exception is raised after the pieces before it were produced. ``hold_at``
    blocks before that piece until the test releases ``gate``.
    """

    supports_stream = True
    last_stream_whole = False

    def __init__(
        self,
        rounds: Sequence[Any],
        gate: threading.Event | None = None,
        hold_at: int = -1,
        whole: str = "",
        whole_stream: bool = False,
    ) -> None:
        self.rounds = list(rounds)
        self.gate = gate or threading.Event()
        self.hold_at = hold_at
        self.whole = whole
        self.whole_stream = whole_stream
        self.last_stream_whole = False
        self.requests: list[list[ModelMessage]] = []

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        self.requests.append(list(messages))
        if _classifying(messages):
            return json.dumps({"kind": "question"})
        if self.whole:
            return self.whole
        raise ModelError("the answer must arrive in parts")

    def stream(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ):
        self.requests.append(list(messages))
        self.last_stream_whole = self.whole_stream
        item = self.rounds.pop(0) if self.rounds else []
        if isinstance(item, BaseException):
            raise item
        for index, piece in enumerate(item):
            if isinstance(piece, BaseException):
                raise piece
            if index == self.hold_at:
                self.gate.wait(20)
            yield piece


class StubModelService:
    """Deterministic model service for replies delivered in parts.

    Each invocation consumes the next scripted reply and records the request.
    A reply is an iterable of text parts; an empty reply completes with no
    content. Tests can therefore assert the exact number of requests made
    after an empty streamed answer.
    """

    def __init__(self, replies: Sequence[Sequence[str]]) -> None:
        self._replies = [list(reply) for reply in replies]
        self.requests: list[tuple[tuple[Any, ...], dict[str, Any]]] = []

    def __call__(self, *args: Any, **kwargs: Any):
        self.requests.append((args, kwargs))
        if not self._replies:
            raise AssertionError("unexpected extra model-service request")
        yield from self._replies.pop(0)


class _ServiceClient:
    """A streaming client whose answers come from a model service."""

    supports_stream = True
    last_stream_whole = False

    def __init__(self, service: StubModelService) -> None:
        self.service = service

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        if _classifying(messages):
            return json.dumps({"kind": "question"})
        return ""

    def stream(self, messages: Sequence[ModelMessage], model: str | None = None):
        return self.service(messages, model=model)


class _JSONResponse:
    def __init__(self, body: dict[str, Any]) -> None:
        self._data = json.dumps(body).encode("utf-8")

    def __enter__(self) -> "_JSONResponse":
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def read(self) -> bytes:
        return self._data


class _SSEResponse:
    """A model answer written as server-sent events, held under test control."""

    def __init__(self, pieces: Sequence[str], gate: threading.Event) -> None:
        self.pieces = list(pieces)
        self.gate = gate

    def __enter__(self) -> "_SSEResponse":
        return self

    def __exit__(self, *exc_info: object) -> None:
        return None

    def __iter__(self):
        for index, piece in enumerate(self.pieces):
            if index == 1:
                self.gate.wait(20)
            body = {"choices": [{"delta": {"content": piece}}]}
            yield b"data: " + json.dumps(body).encode("utf-8") + b"\n\n"
        yield (
            b"data: "
            + json.dumps(
                {
                    "choices": [],
                    "usage": {
                        "prompt_tokens": 9,
                        "completion_tokens": 4,
                    },
                }
            ).encode("utf-8")
            + b"\n\n"
        )
        yield b"data: [DONE]\n\n"


def _reply_pieces(text: str, cuts: Sequence[int]) -> list[str]:
    """One JSON answer split at the given character positions."""

    raw = json.dumps({"kind": "answer", "reply": text})
    pieces: list[str] = []
    start = 0
    for cut in cuts:
        pieces.append(raw[start:cut])
        start = cut
    pieces.append(raw[start:])
    return pieces


class _Base(unittest.TestCase):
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
        self.project_id = self._project("Live")
        self.env = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }

    def _project(self, name: str) -> str:
        project_id = create_project(
            self.settings, self.ledger, name, "A brief.", mode="brownfield"
        )
        project = self.ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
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
        repo = layout.repo_path("main")
        repo.mkdir(parents=True, exist_ok=True)
        (repo / "README.md").write_text("# app\n", encoding="utf-8")
        return project_id

    def _layout(self, project_id: str) -> ProjectLayout:
        project = self.ledger.get_project(project_id)
        assert project is not None
        return ProjectLayout.detect(project["workspace"])

    def _script(self, *responses: str) -> None:
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": list(responses)}), encoding="utf-8"
        )

    def _open(
        self,
        project_id: str = "",
        client: Any = None,
        session: str = "local",
    ) -> LiveSession:
        return open_session(
            self.settings,
            self.ledger,
            project_id or self.project_id,
            session=session,
            client=client,
        )

    def _next(self, session: LiveSession) -> dict[str, Any]:
        event = session.next_event(timeout=30)
        self.assertIsNotNone(event, "the session ended before a request did")
        return event

    def _drain(self, session: LiveSession) -> list[dict[str, Any]]:
        events: list[dict[str, Any]] = []
        while True:
            event = session.next_event(timeout=30)
            if event is None:
                return events
            events.append(event)

    def _run(self, client: Any, *messages: str) -> list[dict[str, Any]]:
        session = self._open(client=client)
        for message in messages:
            session.send(message)
        session.close()
        return self._drain(session)

    def _outcomes(
        self, events: list[dict[str, Any]], request: str = ""
    ) -> list[dict[str, Any]]:
        return [
            item
            for item in events
            if item["event"] == "outcome"
            and (not request or item["request"] == request)
        ]

    def _texts(self, events: list[dict[str, Any]]) -> str:
        return "".join(
            item["text"] for item in events if item["event"] == "text"
        )

    def _run_until_outcome(
        self, session: LiveSession, request: str
    ) -> list[dict[str, Any]]:
        events: list[dict[str, Any]] = []
        while True:
            event = self._next(session)
            events.append(event)
            if event["event"] == "outcome" and event["request"] == request:
                return events


class LiveSessionTest(_Base):
    # ------------------------------------------------------- project binding

    def test_one_request_works_on_the_session_project(self) -> None:
        other = self._project("Elsewhere")
        with patch.dict(os.environ, self.env, clear=False):
            self._script(_answer("It is an app."))
            events = self._run(None, "what is this?")
        self.assertEqual(self._outcomes(events)[-1]["outcome"], "completed")
        self.assertTrue(load_history(self._layout(self.project_id), session="0"))
        self.assertEqual(load_history(self._layout(other), session="0"), [])

    def test_every_message_states_the_project_it_belongs_to(self) -> None:
        client = ScriptedModelClient(
            [_action("list_files", path="."), _answer("It is an app.")]
        )
        events = self._run(client, "inspect the repository")
        self.assertIn("step", {item["event"] for item in events})
        self.assertTrue(events)
        self.assertEqual(
            {item["project"] for item in events}, {self.project_id}
        )

    def test_a_stream_named_for_an_unknown_project_opens_no_stream(self) -> None:
        with self.assertRaises(ProjectError):
            open_session(self.settings, self.ledger, "missing-project")
        self.assertIsNone(self.ledger.get_session(0))

    def test_two_requests_run_in_the_same_session(self) -> None:
        client = ScriptedModelClient([_answer("First."), _answer("Second.")])
        events = self._run(client, "one", "two")
        outcomes = self._outcomes(events)
        self.assertEqual([item["outcome"] for item in outcomes], ["completed"] * 2)
        self.assertEqual({item["request"] for item in outcomes}, {"r1", "r2"})
        first = [
            item["text"]
            for item in events
            if item["event"] == "text" and item["request"] == "r1"
        ]
        second = [
            item["text"]
            for item in events
            if item["event"] == "text" and item["request"] == "r2"
        ]
        self.assertEqual("".join(first), "First.")
        self.assertEqual("".join(second), "Second.")

    def test_a_second_session_does_not_receive_the_first_one_s_work(self) -> None:
        other = self._project("Second")
        first = self._open(client=ScriptedModelClient([_answer("For one.")]))
        second = self._open(
            project_id=other,
            client=ScriptedModelClient([_answer("For two.")]),
            session="other",
        )
        first.send("first question")
        second.send("second question")
        first.close()
        second.close()
        one = self._drain(first)
        two = self._drain(second)
        self.assertEqual(self._texts(one), "For one.")
        self.assertEqual(self._texts(two), "For two.")
        self.assertEqual({item["request"] for item in two}, {"r1"})

    # -------------------------------------------------- work while it happens

    def test_the_sizing_statement_reaches_the_client_before_the_plan(
        self,
    ) -> None:
        from forgel.planner import PlanResult

        client = ScriptedModelClient(
            [
                _action("plan", goal="Add a page", title="Add a page"),
                _answer("Planned."),
            ]
        )
        planned = PlanResult(
            plan_id="plan-sized",
            goal="Add a page",
            notes="",
            tasks=[
                {
                    "title": "Add a page",
                    "repo_id": "main",
                    "task_id": "task-1",
                }
            ],
        )

        def fake_plan(*args: object, **kwargs: object):
            announce = kwargs.get("announce")
            self.assertIsNotNone(announce)
            announce("Sizing: this request is one release.")  # type: ignore[operator]
            return planned

        with patch("forgel.chat.plan_project", side_effect=fake_plan):
            events = self._run(client, "add a page")
        texts = [item["text"] for item in events if item["event"] == "text"]
        self.assertTrue(
            texts[0].startswith("Sizing: this request is one release.")
        )
        self.assertEqual(
            self._outcomes(events)[-1]["outcome"], "completed"
        )

    def test_text_and_a_step_arrive_before_the_outcome(self) -> None:
        client = ScriptedModelClient(
            [_action("list_files", path="."), _answer("Three files.")]
        )
        events = self._run(client, "what files are here?")
        kinds = [item["event"] for item in events]
        self.assertEqual(kinds[0], "request")
        self.assertEqual(kinds[1], "step")
        self.assertIn("text", kinds)
        self.assertEqual(kinds[-1], "outcome")
        started, finished = [
            item for item in events if item["event"] == "step"
        ]
        self.assertEqual(started["action"], "list_files")
        self.assertEqual(started["target"], ".")
        self.assertEqual(started["state"], "running")
        self.assertNotIn("ok", started)
        self.assertEqual(finished["step"], started["step"])
        self.assertEqual(finished["state"], "completed")
        self.assertTrue(finished["ok"])
        self.assertLess(events.index(started), events.index(finished))
        self.assertLess(events.index(finished), kinds.index("text"))
        self.assertEqual(self._texts(events), "Three files.")

    def test_a_whole_answer_is_shown_at_once_and_marked_whole(self) -> None:
        answer = "".join(
            f"Line {number} of the answer.\n" for number in range(200)
        )
        client = ScriptedModelClient([_answer(answer)])
        events = self._run(client, "write a long answer")
        pieces = [item for item in events if item["event"] == "text"]
        self.assertEqual(len(pieces), 1)
        self.assertFalse(pieces[0]["live"])
        self.assertEqual(pieces[0]["text"], answer.strip())
        self.assertEqual(self._outcomes(events)[-1]["outcome"], "completed")

    def test_a_stream_that_holds_a_whole_answer_marks_it_whole(self) -> None:
        client = _StreamingClient(
            [[json.dumps({"kind": "answer", "reply": "Held whole."})]],
            whole_stream=True,
        )
        events = self._run(client, "answer the question")
        pieces = [item for item in events if item["event"] == "text"]
        self.assertEqual(len(pieces), 1)
        self.assertFalse(pieces[0]["live"])
        self.assertEqual(pieces[0]["text"], "Held whole.")
        self.assertEqual(self._outcomes(events)[-1]["outcome"], "completed")

    def test_a_slowly_written_answer_arrives_in_pieces_before_it_ends(
        self,
    ) -> None:
        answer = "".join(
            f"Line {number} of the answer.\n" for number in range(200)
        )
        gate = threading.Event()
        raw = json.dumps({"kind": "answer", "reply": answer})
        pieces = [raw[:40], raw[40:91], raw[91:]]
        client = _StreamingClient([pieces], gate=gate, hold_at=1)
        session = self._open(client=client)
        request = session.send("write a long answer")
        self.assertEqual(self._next(session)["event"], "request")
        first = self._next(session)
        self.assertEqual(first["event"], "text")
        self.assertTrue(first["live"])
        # The source is still writing: it is held before its second piece.
        self.assertFalse(gate.is_set())
        gate.set()
        events = [first] + self._run_until_outcome(session, request)
        delivered = "".join(
            item["text"]
            for item in events
            if item["event"] == "text" and item["request"] == request
        )
        self.assertEqual(delivered, answer.strip())
        self.assertGreater(
            len(
                [
                    item
                    for item in events
                    if item["event"] == "text"
                    and item["request"] == request
                ]
            ),
            1,
        )
        self.assertEqual(events[-1]["outcome"], "completed")
        session.close()
        self._drain(session)

    def test_a_source_that_cannot_stream_is_answered_whole(self) -> None:
        client = _StreamingClient(
            [[ModelError("the source does not stream")]],
            whole=_answer("The whole answer."),
        )
        events = self._run(client, "answer the question")
        pieces = [item for item in events if item["event"] == "text"]
        self.assertEqual(len(pieces), 1)
        self.assertFalse(pieces[0]["live"])
        self.assertEqual(pieces[0]["text"], "The whole answer.")
        self.assertEqual(self._outcomes(events)[-1]["outcome"], "completed")

    def test_the_answer_uses_the_model_s_own_stream_while_it_is_written(
        self,
    ) -> None:
        answer = (
            "# Heading\n\n"
            "A **bold** claim and `inline code`.\n\n"
            "- one\n- two\n\n"
            "```py\nprint('x')\n```\n\n"
            "| a | b |\n|---|---|\n| 1 | 2 |\n\n"
            "> quoted\n\n"
            "An emoji 🙂 stays whole.\n"
        )
        raw = json.dumps({"kind": "answer", "reply": answer})
        cuts = sorted(
            {
                raw.index("**") + 1,
                raw.index("```") + 2,
                raw.rindex("```") + 2,
                raw.index("- two"),
                raw.index("> quoted"),
                # Between the two escapes of the emoji's surrogate pair.
                raw.index("\\ud83d") + 6,
            }
        )
        gate = threading.Event()
        pieces = _reply_pieces(answer, cuts)

        def opener(request, timeout=None):
            body = json.loads(request.data.decode("utf-8"))
            if not body.get("stream"):
                return _JSONResponse(
                    {
                        "choices": [
                            {
                                "message": {
                                    "content": json.dumps(
                                        {"kind": "question"}
                                    )
                                }
                            }
                        ]
                    }
                )
            return _SSEResponse(pieces, gate)

        client = OpenAICompatibleClient(
            ModelConfig(
                base_url="https://example.test/v1",
                api_key="secret-key",
                timeout=5,
                retries=0,
                total_timeout=0,
            ),
            opener=opener,
        )
        # Exercise the text streaming path: a tool-capable client takes the
        # native tool-calling path, which delivers its answer as a whole.
        client.supports_tools = False
        session = self._open(client=client)
        request = session.send("explain the change")
        self.assertEqual(self._next(session)["event"], "request")
        first = self._next(session)
        self.assertEqual(first["event"], "text")
        self.assertTrue(first["live"])
        self.assertTrue(answer.startswith(first["text"]))
        self.assertLess(len(first["text"]), len(answer))
        self.assertFalse(gate.is_set())
        gate.set()
        events = [first] + self._run_until_outcome(session, request)
        streamed = [
            item
            for item in events
            if item["event"] == "text" and item["request"] == request
        ]
        self.assertGreater(len(streamed), 1)
        self.assertTrue(all(item["live"] for item in streamed))
        self.assertEqual(
            "".join(item["text"] for item in streamed), answer.strip()
        )
        self.assertEqual(events[-1]["outcome"], "completed")
        session.close()
        self._drain(session)

    def test_a_failed_step_is_reported_with_its_reason(self) -> None:
        client = ScriptedModelClient(
            [_action("read_file", path="missing.py"), _answer("Not there.")]
        )
        events = self._run(client, "read missing.py")
        steps = [item for item in events if item["event"] == "step"]
        self.assertEqual(
            [item["state"] for item in steps], ["running", "failed"]
        )
        started, failed = steps
        self.assertEqual(failed["step"], started["step"])
        self.assertFalse(failed["ok"])
        self.assertEqual(failed["target"], "missing.py")
        self.assertIn("file not found", failed["detail"])
        # A failed action does not end the session: the answer still arrives.
        self.assertEqual(events[-1]["event"], "outcome")
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "Not there.")

    def test_every_action_appears_in_the_order_it_happened(self) -> None:
        client = ScriptedModelClient(
            [
                _action("read_file", path="README.md"),
                _action("read_file", path="missing.py"),
                _action("list_files", path="."),
                _answer("Two files were listed."),
            ]
        )
        events = self._run(client, "read what is in the repository")
        steps = [item for item in events if item["event"] == "step"]
        self.assertEqual(
            [
                (item["action"], item["target"], item["state"])
                for item in steps
            ],
            [
                ("read_file", "README.md", "running"),
                ("read_file", "README.md", "completed"),
                ("read_file", "missing.py", "running"),
                ("read_file", "missing.py", "failed"),
                ("list_files", ".", "running"),
                ("list_files", ".", "completed"),
            ],
        )
        self.assertEqual(
            [item.get("ok") for item in steps],
            [None, True, None, False, None, True],
        )
        self.assertIn("file not found", steps[3]["detail"])
        # Every action is reported before the answer, in the order it happened.
        answer_at = next(
            index
            for index, item in enumerate(events)
            if item["event"] == "text"
        )
        self.assertLess(
            max(index for index, item in enumerate(events) if item in steps),
            answer_at,
        )

    # ----------------------------------------------------------- interruption

    def test_interrupting_a_request_keeps_its_work_and_stops_it(self) -> None:
        client = _GatedClient(
            _action("list_files", path="."), _answer("The remaining work.")
        )
        session = self._open(client=client)
        request = session.send("list the files")
        events: list[dict[str, Any]] = []
        first = self._next(session)
        events.append(first)
        self.assertEqual(first["event"], "request")
        started = self._next(session)
        events.append(started)
        self.assertEqual(started["event"], "step")
        self.assertEqual(started["state"], "running")
        step = self._next(session)
        events.append(step)
        self.assertEqual(step["event"], "step")
        self.assertEqual(step["state"], "completed")
        self.assertTrue(step["ok"])
        self.assertTrue(session.interrupt(request))
        client.release.set()
        session.close()
        events.extend(self._drain(session))
        outcomes = self._outcomes(events)
        self.assertEqual(len(outcomes), 1)
        self.assertEqual(outcomes[0]["outcome"], "interrupted")
        self.assertIn(step, events)
        self.assertEqual(events[-1]["event"], "outcome")
        self.assertEqual(events[-1]["outcome"], "interrupted")
        self.assertEqual(
            [item for item in events if item["event"] == "text"], []
        )

    def test_a_message_sent_during_a_request_runs_after_it(self) -> None:
        client = _GatedClient(
            _action("list_files", path="."), _answer("Second answer.")
        )
        session = self._open(client=client)
        first = session.send("first question")
        self._next(session)
        self._next(session)
        second = session.send("second question")
        client.release.set()
        session.close()
        events = self._drain(session)
        first_outcome = next(
            index
            for index, item in enumerate(events)
            if item["event"] == "outcome" and item["request"] == first
        )
        first_work_of_second = min(
            index
            for index, item in enumerate(events)
            if item["request"] == second and item["event"] != "request"
        )
        self.assertGreater(first_work_of_second, first_outcome)
        self.assertEqual(events[first_outcome]["outcome"], "completed")
        self.assertEqual(
            [item["outcome"] for item in self._outcomes(events)],
            ["completed", "completed"],
        )
        self.assertEqual(
            "".join(
                item["text"]
                for item in events
                if item["event"] == "text" and item["request"] == second
            ),
            "Second answer.",
        )

    # ------------------------------------------------------- session survives

    def test_a_failed_request_ends_failed_and_the_session_continues(self) -> None:
        client = _FlakyClient(_answer("Recovered."), failures=3)
        session = self._open(client=client)
        with patch("forgel.agent.time.sleep"):
            failed = session.send("do the work")
            self.assertEqual(self._next(session)["event"], "request")
            outcome = self._next(session)
        self.assertEqual(outcome["request"], failed)
        self.assertEqual(outcome["event"], "outcome")
        self.assertEqual(outcome["outcome"], "failed")
        self.assertIn("the model is unavailable", outcome["reason"])
        self.assertIn("retry", outcome["reason"])
        second = session.send("try once more")
        events = self._run_until_outcome(session, second)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "Recovered.")
        session.close()
        self._drain(session)

    def test_a_slow_model_ends_failed_and_the_session_continues(self) -> None:
        client = _FlakyClient(
            _answer("Recovered."),
            failures=3,
            error="bridge timed out after 900s",
        )
        session = self._open(client=client)
        with patch("forgel.agent.time.sleep"):
            failed = session.send("do the work")
            self.assertEqual(self._next(session)["event"], "request")
            outcome = self._next(session)
        self.assertEqual(outcome["event"], "outcome")
        self.assertEqual(outcome["outcome"], "failed")
        self.assertIn("timed out", outcome["reason"])
        self.assertIn("retry", outcome["reason"])
        second = session.send("try once more")
        events = self._run_until_outcome(session, second)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "Recovered.")
        session.close()
        self._drain(session)

    def test_an_unreadable_answer_is_asked_again(self) -> None:
        client = ScriptedModelClient(
            ["", "", "", "", _answer("Recovered.")]
        )
        session = self._open(client=client)
        request = session.send("do the work")
        events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "Recovered.")
        session.close()
        self._drain(session)

    def test_an_empty_streamed_answer_is_asked_again_exactly_once(self) -> None:
        service = StubModelService(
            [[], [_answer("Recovered after the empty answer.")]]
        )
        session = self._open(client=_ServiceClient(service))
        request = session.send("do the work")
        events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(
            self._texts(events), "Recovered after the empty answer."
        )
        self.assertEqual(
            len(service.requests),
            2,
            "the empty streamed answer was asked again exactly once",
        )
        recorded = [
            turn["text"]
            for turn in load_history(
                self._layout(self.project_id), session="0"
            )
            if turn["role"] == "assistant"
        ]
        self.assertEqual(recorded, ["Recovered after the empty answer."])
        session.close()
        self._drain(session)

    def test_a_streamed_answer_with_content_is_not_asked_again(self) -> None:
        service = StubModelService(
            [[_answer("Answered in one request.")]]
        )
        session = self._open(client=_ServiceClient(service))
        request = session.send("answer the question")
        events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "Answered in one request.")
        self.assertEqual(len(service.requests), 1)
        session.close()
        self._drain(session)

    def test_a_streamed_structured_action_is_not_asked_again(self) -> None:
        service = StubModelService([[_action("status")]])
        session = self._open(client=_ServiceClient(service))
        request = session.send("show the status")
        events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(events[-1]["kind"], "action")
        self.assertEqual(len(service.requests), 1)
        session.close()
        self._drain(session)

    def test_dsml_markup_is_asked_again(self) -> None:
        client = ScriptedModelClient(
            [
                "<｜｜DSML｜｜tool_calls><invoke name=\"x\"></invoke>",
                _answer("Recovered."),
            ]
        )
        session = self._open(client=client)
        request = session.send("do the work")
        events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "Recovered.")
        session.close()
        self._drain(session)

    def test_each_kind_of_failure_keeps_the_session_open(self) -> None:
        cases = (
            (
                "unreachable",
                "the engine could not be reached",
                lambda: _FlakyClient(
                    _answer("Recovered."),
                    failures=3,
                    error="the engine could not be reached: connection refused",
                ),
            ),
            (
                "refused",
                "the provider refused the request",
                lambda: _FlakyClient(
                    _answer("Recovered."),
                    failures=3,
                    error="the provider refused the request",
                ),
            ),
            (
                "timed out",
                "timed out after 900s",
                lambda: _FlakyClient(
                    _answer("Recovered."),
                    failures=3,
                    error="the bridge timed out after 900s",
                ),
            ),
        )
        for kind, cause, build in cases:
            with self.subTest(kind=kind):
                session = self._open(client=build())
                with patch("forgel.agent.time.sleep"):
                    failing = session.send("do the work")
                    self.assertEqual(self._next(session)["event"], "request")
                    outcome = self._next(session)
                self.assertEqual(outcome["request"], failing)
                self.assertEqual(outcome["outcome"], "failed")
                # What happened, and what to do next, in the same session.
                self.assertIn(cause, outcome["reason"])
                self.assertIn("retry", outcome["reason"])
                second = session.send("try once more")
                events = self._run_until_outcome(session, second)
                self.assertEqual(events[-1]["outcome"], "completed")
                self.assertEqual(self._texts(events), "Recovered.")
                session.close()
                self._drain(session)

    def test_a_request_that_cannot_be_answered_ends_failed(self) -> None:
        with patch.dict(
            os.environ, {"FORGEL_MODEL_MODE": "off"}, clear=False
        ):
            events = self._run(None, "what is this?")
        outcomes = self._outcomes(events)
        self.assertEqual(len(outcomes), 1)
        self.assertEqual(outcomes[0]["outcome"], "failed")
        self.assertTrue(outcomes[0]["reason"])
        self.assertEqual(
            [item for item in events if item["event"] == "text"], []
        )

    def test_no_answer_piece_arrives_after_the_outcome(self) -> None:
        answer = "".join(
            f"Line {number} of the answer.\n" for number in range(80)
        )
        client = ScriptedModelClient([_answer(answer)])
        events = self._run(client, "write a long answer")
        outcome = self._outcomes(events)[-1]
        end = events.index(outcome)
        self.assertEqual(
            [
                item
                for item in events[end + 1 :]
                if item.get("request") == outcome["request"]
            ],
            [],
        )
        self.assertTrue(
            [item for item in events[:end] if item["event"] == "text"]
        )
        self.assertEqual(
            len(
                [
                    item
                    for item in events
                    if item["event"] == "outcome"
                    and item["request"] == outcome["request"]
                ]
            ),
            1,
        )

    def test_an_interrupted_answer_keeps_the_part_it_delivered(self) -> None:
        answer = "".join(
            f"Line {number:03d} of a long answer.\n" for number in range(600)
        )
        raw = json.dumps({"kind": "answer", "reply": answer})
        gate = threading.Event()
        client = _StreamingClient(
            [
                [raw[:60], raw[60:140], raw[140:]],
                [json.dumps({"kind": "answer", "reply": "Next answer."})],
            ],
            gate=gate,
            hold_at=1,
        )
        session = self._open(client=client)
        request = session.send("write a long answer")
        self.assertEqual(self._next(session)["event"], "request")
        first = self._next(session)
        self.assertEqual(first["event"], "text")
        self.assertTrue(first["live"])
        self.assertTrue(session.interrupt(request))
        gate.set()
        events = [first] + self._run_until_outcome(session, request)
        outcome = self._outcomes(events, request)[-1]
        self.assertEqual(outcome["outcome"], "interrupted")
        partial = self._texts(events)
        self.assertTrue(partial)
        self.assertLess(len(partial), len(answer.strip()))
        self.assertTrue(answer.strip().startswith(partial))

        # The delivered part is readable and marked interrupted.
        assistant = [
            turn
            for turn in load_history(
                self._layout(self.project_id), session="0"
            )
            if turn["role"] == "assistant"
        ]
        self.assertEqual(assistant[-1]["text"], partial)
        self.assertTrue(assistant[-1].get("interrupted"))

        # The session stays ready for the next request.
        second = session.send("the next question")
        after = self._run_until_outcome(session, second)
        self.assertEqual(after[-1]["outcome"], "completed")
        self.assertEqual(self._texts(after), "Next answer.")
        session.close()
        self._drain(session)

    def test_a_failure_mid_answer_keeps_what_was_read_and_does_not_splice(
        self,
    ) -> None:
        answer = "First paragraph that was read.\n\nAnd more text after it."
        raw = json.dumps({"kind": "answer", "reply": answer})
        gate = threading.Event()
        gate.set()
        client = _StreamingClient(
            [
                [raw[:50], ModelError("connection reset while answering")],
                [
                    json.dumps(
                        {
                            "kind": "answer",
                            "reply": "The answer after the retry.",
                        }
                    )
                ],
            ],
            gate=gate,
        )
        session = self._open(client=client)
        request = session.send("write an answer")
        self.assertEqual(self._next(session)["event"], "request")
        first = self._next(session)
        self.assertEqual(first["event"], "text")
        self.assertTrue(first["live"])
        events = [first] + self._run_until_outcome(session, request)
        outcome = self._outcomes(events, request)[-1]
        self.assertEqual(outcome["outcome"], "failed")
        self.assertIn("connection reset while answering", outcome["reason"])
        self.assertIn("retry", outcome["reason"])
        self.assertTrue(outcome.get("incomplete"))
        partial = self._texts(events)
        self.assertTrue(answer.startswith(partial))

        # The produced part stays readable and marked incomplete.
        assistant = [
            turn
            for turn in load_history(
                self._layout(self.project_id), session="0"
            )
            if turn["role"] == "assistant"
        ]
        self.assertEqual(assistant[0]["text"], partial)
        self.assertEqual(assistant[0]["state"], "incomplete")

        # The next request starts a fresh answer and does not continue it.
        second = session.send("answer once more")
        after = self._run_until_outcome(session, second)
        self.assertEqual(after[-1]["outcome"], "completed")
        self.assertEqual(
            self._texts(after), "The answer after the retry."
        )
        self.assertFalse(self._texts(after).startswith(partial))
        session.close()
        self._drain(session)

    def test_messages_sent_during_an_answer_run_after_it_in_order(self) -> None:
        answer = "".join(
            f"Line {number} of the first answer.\n" for number in range(200)
        )
        client = ScriptedModelClient(
            [_answer(answer), _answer("Answer two."), _answer("Answer three.")]
        )
        session = self._open(client=client)
        first = session.send("the first question")
        seen = [self._next(session), self._next(session)]
        self.assertEqual(seen[0]["event"], "request")
        self.assertEqual(seen[1]["event"], "text")
        second = session.send("the second question")
        third = session.send("the third question")
        events = self._run_until_outcome(session, first)
        events += self._run_until_outcome(session, second)
        events += self._run_until_outcome(session, third)
        events = seen + events

        outcomes = self._outcomes(events)
        self.assertEqual(
            [item["request"] for item in outcomes], [first, second, third]
        )
        self.assertEqual(
            [item["outcome"] for item in outcomes],
            ["completed", "completed", "completed"],
        )
        self.assertEqual(
            "".join(
                item["text"]
                for item in events
                if item["event"] == "text" and item["request"] == first
            ),
            answer.strip(),
        )
        self.assertEqual(
            "".join(
                item["text"]
                for item in events
                if item["event"] == "text" and item["request"] == second
            ),
            "Answer two.",
        )
        self.assertEqual(
            "".join(
                item["text"]
                for item in events
                if item["event"] == "text" and item["request"] == third
            ),
            "Answer three.",
        )
        session.close()
        self._drain(session)

    def test_the_dialogue_stays_readable_and_takes_input_while_an_answer_runs(
        self,
    ) -> None:
        earlier = "The earlier answer."
        answer = "".join(
            f"Line {number} of the running answer.\n" for number in range(120)
        )
        raw = json.dumps({"kind": "answer", "reply": answer})
        gate = threading.Event()
        client = _StreamingClient(
            [
                [json.dumps({"kind": "answer", "reply": earlier})],
                [raw[:60], raw[60:140], raw[140:]],
                [json.dumps({"kind": "answer", "reply": "The later answer."})],
            ],
            gate=gate,
            hold_at=1,
        )
        session = self._open(client=client)
        first = session.send("the earlier message")
        self._run_until_outcome(session, first)
        before = conversation(self.ledger, "local", limit=20)
        self.assertEqual(
            [turn["role"] for turn in before], ["user", "assistant"]
        )

        running = session.send("the message being answered")
        self.assertEqual(self._next(session)["event"], "request")
        first_piece = self._next(session)
        self.assertEqual(first_piece["event"], "text")
        self.assertTrue(first_piece["live"])
        # The answer is still being written: its source is held.
        self.assertFalse(gate.is_set())

        # The dialogue already held is readable, and unchanged, meanwhile.
        self.assertEqual(
            conversation(self.ledger, "local", limit=20)[: len(before)],
            before,
        )
        # The input line takes another message without touching the answer.
        waiting = session.send("a message sent while the answer runs")
        queued = self._next(session)
        self.assertEqual(queued["event"], "request")
        self.assertEqual(queued["request"], waiting)

        gate.set()
        events = [first_piece] + self._run_until_outcome(session, running)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(
            "".join(
                item["text"]
                for item in events
                if item["event"] == "text" and item["request"] == running
            ),
            answer.strip(),
        )
        later = self._run_until_outcome(session, waiting)
        self.assertEqual(later[-1]["outcome"], "completed")
        self.assertEqual(self._texts(later), "The later answer.")

        final = conversation(self.ledger, "local", limit=20)
        self.assertEqual(final[: len(before)], before)
        self.assertEqual(
            [turn["text"] for turn in final if turn["role"] == "user"],
            [
                "the earlier message",
                "the message being answered",
                "a message sent while the answer runs",
            ],
        )
        self.assertEqual(
            [turn["text"] for turn in final if turn["role"] == "assistant"],
            [earlier, answer.strip(), "The later answer."],
        )
        session.close()
        self._drain(session)

    def test_a_multiline_request_reaches_the_work_unaltered(self) -> None:
        request_text = (
            "\n".join(
                f"line {number}: " + "content " * 5
                for number in range(140)
            )
            + "\n\n"
        )
        self.assertGreater(len(request_text), 3000)
        client = ScriptedModelClient([_answer("First."), _answer("Second.")])
        events = self._run(client, request_text, "a short one")
        self.assertEqual(
            [item["outcome"] for item in self._outcomes(events)],
            ["completed", "completed"],
        )
        prompts = [
            messages[-1].content
            for messages in client.requests
            if not _classifying(messages)
        ]
        self.assertTrue(
            prompts[0].endswith("New message:\n" + request_text), prompts[0][-200:]
        )
        entries = [
            turn
            for turn in load_history(
                self._layout(self.project_id), session="0"
            )
            if turn["role"] == "user"
        ]
        self.assertEqual(
            [turn["text"] for turn in entries],
            [request_text, "a short one"],
        )

    def test_a_pasted_block_of_several_thousand_characters_arrives_whole(
        self,
    ) -> None:
        pasted = "\n".join(
            f"paragraph {number}: " + "word " * 40 for number in range(40)
        )
        self.assertGreater(len(pasted), 8000)
        client = ScriptedModelClient([_answer("Received.")])
        events = self._run(client, pasted)
        self.assertEqual(events[0]["event"], "request")
        self.assertEqual(events[0]["text"], pasted)
        self.assertEqual(self._outcomes(events)[-1]["outcome"], "completed")
        entries = [
            turn["text"]
            for turn in load_history(
                self._layout(self.project_id), session="0"
            )
            if turn["role"] == "user"
        ]
        self.assertEqual(entries, [pasted])
        # The engine worked from the block exactly as it was pasted.
        prompts = [
            messages[-1].content
            for messages in client.requests
            if not _classifying(messages)
        ]
        self.assertTrue(prompts[0].endswith("New message:\n" + pasted))

    def test_a_reported_action_is_kept_beside_its_answer(self) -> None:
        client = ScriptedModelClient(
            [_action("list_files", path="."), _answer("Three files.")]
        )
        events = self._run(client, "what files are here?")
        turns = conversation(self.ledger, "local", limit=20)
        self.assertEqual(
            [turn["role"] for turn in turns],
            ["user", "tool", "assistant"],
        )
        self.assertEqual(turns[1]["tool"], "list_files")
        self.assertEqual(turns[1]["path"], ".")
        self.assertEqual(turns[1]["state"], "completed")
        self.assertEqual(turns[2]["text"], "Three files.")
        self.assertEqual(self._texts(events), "Three files.")

    def test_after_a_restart_the_earlier_conversation_continues(self) -> None:
        first = self._open(client=ScriptedModelClient([_answer("First answer.")]))
        request = first.send("the first message")
        self._run_until_outcome(first, request)
        first.close()
        self._drain(first)
        before = conversation(self.ledger, "local", limit=20)
        self.assertEqual([turn["role"] for turn in before], ["user", "assistant"])

        client = ScriptedModelClient([_answer("Second answer.")])
        second = self._open(client=client)
        request = second.send("the second message")
        after = self._run_until_outcome(second, request)
        self.assertEqual(after[-1]["outcome"], "completed")
        second.close()
        self._drain(second)

        prompts = [
            messages[-1].content
            for messages in client.requests
            if not _classifying(messages)
        ]
        self.assertTrue(
            any(
                "the first message" in prompt
                and "First answer." in prompt
                and "the second message" in prompt
                for prompt in prompts
            ),
            prompts,
        )
        grown = conversation(self.ledger, "local", limit=20)
        self.assertEqual(grown[: len(before)], before)
        self.assertEqual(
            [turn["role"] for turn in grown[len(before) :]],
            ["user", "assistant"],
        )
        self.assertEqual(grown[-1]["text"], "Second answer.")

    def test_a_failure_is_readable_in_the_conversation(self) -> None:
        client = _FlakyClient(_answer("Recovered."), failures=3)
        session = self._open(client=client)
        with patch("forgel.agent.time.sleep"):
            request = session.send("do the work")
            events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "failed")
        turns = conversation(self.ledger, "local", limit=20)
        self.assertEqual([turn["role"] for turn in turns], ["user", "assistant"])
        self.assertIn("the model is unavailable", turns[-1]["text"])
        self.assertIn("retry", turns[-1]["text"])
        session.close()
        self._drain(session)

    def test_a_later_request_uses_the_earlier_dialogue_as_context(self) -> None:
        client = _GatedClient(
            _action("list_files", path="."), _answer("The first answer.")
        )
        session = self._open(client=client)
        request = session.send("the first question")
        self._next(session)
        self._next(session)
        self.assertTrue(session.interrupt(request))
        client.release.set()
        while True:
            event = self._next(session)
            if event["event"] == "outcome":
                break
        self.assertEqual(event["outcome"], "interrupted")
        second = session.send("the second question")
        events = self._run_until_outcome(session, second)
        self.assertEqual(events[-1]["outcome"], "completed")
        session.close()
        self._drain(session)
        prompts = [
            messages[-1].content
            for messages in client.requests
            if not _classifying(messages)
        ]
        self.assertTrue(
            any(
                "the first question" in prompt
                and "the second question" in prompt
                for prompt in prompts
            ),
            prompts,
        )


class LiveCommandTest(_Base):
    def _live(self, stdin: str) -> list[dict[str, Any]]:
        self._script(_answer("It is an app."))
        out = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with patch("sys.stdin", io.StringIO(stdin)):
                with redirect_stdout(out):
                    code = entry.main(
                        [
                            "live",
                            "--project",
                            self.project_id,
                            "--home",
                            str(self.home),
                        ]
                    )
        self.assertEqual(code, 0)
        return [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]

    def test_the_live_command_streams_ordered_events(self) -> None:
        events = self._live('{"action": "send", "text": "what is this?"}\n')
        kinds = [item["event"] for item in events]
        self.assertEqual(kinds[0], "request")
        self.assertIn("text", kinds)
        self.assertEqual(kinds[-1], "outcome")
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "It is an app.")

    def test_a_plain_line_is_a_message(self) -> None:
        events = self._live("what is this?\n")
        self.assertEqual(events[-1]["event"], "outcome")
        self.assertEqual(events[-1]["outcome"], "completed")

    def test_a_pasted_block_reaches_the_engine_through_the_command(
        self,
    ) -> None:
        pasted = "\n".join(
            f"line {number}: " + "text " * 40 for number in range(40)
        )
        self.assertGreater(len(pasted), 8000)
        events = self._live(
            json.dumps({"action": "send", "text": pasted}) + "\n"
        )
        self.assertEqual(events[0]["event"], "request")
        self.assertEqual(events[0]["text"], pasted)
        self.assertEqual(events[-1]["outcome"], "completed")

    def test_an_unknown_project_is_reported_and_writes_no_event(self) -> None:
        self._script(_answer("It is an app."))
        out = io.StringIO()
        errors = io.StringIO()
        with patch.dict(os.environ, self.env, clear=False):
            with patch("sys.stdin", io.StringIO("")):
                with redirect_stdout(out), redirect_stderr(errors):
                    code = entry.main(
                        [
                            "live",
                            "--project",
                            "missing-project",
                            "--home",
                            str(self.home),
                        ]
                    )
        self.assertNotEqual(code, 0)
        items = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        self.assertEqual(len(items), 1)
        self.assertFalse(items[0]["ok"])
        self.assertIn("unknown project", items[0]["error"])
        self.assertNotIn("event", items[0])
        self.assertIn("unknown project", errors.getvalue())


class ScriptSurfaceTest(_Base):
    """A script gets its normal result while a session is open and working."""

    def _cli(self, *argv: str, timeout: float = 60.0) -> tuple[int, str]:
        out = io.StringIO()
        result: dict[str, Any] = {}

        def run() -> None:
            try:
                with patch.dict(os.environ, self.env, clear=False):
                    with redirect_stdout(out):
                        # Carry out the operation on the daemon-side path so
                        # this session test starts no background daemon.
                        result["code"] = entry.execute(
                            [*argv, "--home", str(self.home)]
                        )
            except BaseException as exc:  # noqa: BLE001 - reported below
                result["error"] = exc

        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        thread.join(timeout)
        self.assertFalse(
            thread.is_alive(),
            f"{argv[0]} did not complete while a session was open",
        )
        self.assertNotIn("error", result, result.get("error"))
        return int(result.get("code", 1)), out.getvalue()

    def _working(self) -> tuple[LiveSession, _GatedClient, str]:
        """A session held in the middle of an answer."""

        client = _GatedClient(
            _action("list_files", path="."), _answer("The working answer.")
        )
        session = self._open(client=client, session="session-under-test")
        request = session.send("inspect the repository")
        self.assertEqual(self._next(session)["event"], "request")
        self.assertEqual(self._next(session)["event"], "step")
        self.assertEqual(self._next(session)["event"], "step")
        return session, client, request

    def _finish(
        self, session: LiveSession, client: _GatedClient, request: str
    ) -> None:
        client.release.set()
        events = self._run_until_outcome(session, request)
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(self._texts(events), "The working answer.")
        following = session.send("one more message")
        after = self._run_until_outcome(session, following)
        self.assertEqual(after[-1]["outcome"], "completed")
        self.assertEqual(self._texts(after), "The working answer.")
        session.close()
        self._drain(session)

    def test_a_script_gets_the_same_result_while_a_session_is_open(self) -> None:
        other = self._project("Scripted")
        seed = self._open(
            project_id=other,
            client=ScriptedModelClient([_answer("Seeded answer.")]),
        )
        seeded = seed.send("the seeded message")
        self._run_until_outcome(seed, seeded)
        seed.close()
        self._drain(seed)
        dialogue = conversation(self.ledger, "local", limit=20)
        self.assertTrue(dialogue)

        commands = (
            ("status", "--json", "--project", other),
            ("tasks", "--json", "--project", other),
            ("history", "--json"),
        )
        before = {
            command[0]: self._cli(*command) for command in commands
        }
        _, listed = self._cli("projects", "--json")
        other_entry = next(
            item
            for item in json.loads(listed)["projects"]
            if item["id"] == other
        )

        session, client, request = self._working()
        for command in commands:
            self.assertEqual(
                self._cli(*command), before[command[0]], command[0]
            )
        _, listed = self._cli("projects", "--json")
        self.assertEqual(
            next(
                item
                for item in json.loads(listed)["projects"]
                if item["id"] == other
            ),
            other_entry,
        )

        self._finish(session, client, request)
        # The script's invocation neither consumed nor altered the session's
        # own outcome, and the scripted project is as it was.
        self.assertEqual(conversation(self.ledger, "local", limit=20), dialogue)
        turns = conversation(self.ledger, "session-under-test", limit=20)
        self.assertEqual(
            [turn["role"] for turn in turns],
            ["user", "tool", "assistant", "user", "assistant"],
        )
        self.assertEqual(turns[2]["text"], "The working answer.")

    def test_a_script_queues_work_while_a_session_is_open(self) -> None:
        other = self._project("Queued")

        session, client, request = self._working()
        code, text = self._cli(
            "task",
            "add",
            "--project",
            other,
            "--title",
            "A scripted change",
            "--require",
            "The change is made",
            "--accept",
            "The change is visible",
            "--json",
        )

        self.assertEqual(code, 0, text)
        payload = json.loads(text)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["task"]["title"], "A scripted change")
        self.assertEqual(payload["task"]["status"], "pending")
        self.assertEqual(
            [task["title"] for task in list_tasks(self._layout(other))],
            ["A scripted change"],
        )
        self._finish(session, client, request)


if __name__ == "__main__":
    unittest.main()
