from __future__ import annotations

import io
import json
import os
import tempfile
import threading
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from typing import Any, Sequence
from unittest.mock import patch

from forgel import entry
from forgel.agent import load_history
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.live import LiveSession, open_session
from forgel.model import ModelError, ModelMessage, ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.session import conversation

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

    def test_a_long_answer_arrives_in_pieces_and_in_full(self) -> None:
        answer = "".join(
            f"Line {number} of the answer.\n" for number in range(200)
        )
        client = ScriptedModelClient([_answer(answer)])
        events = self._run(client, "write a long answer")
        pieces = [item["text"] for item in events if item["event"] == "text"]
        self.assertGreaterEqual(len(pieces), 2)
        self.assertEqual("".join(pieces), answer.strip())
        self.assertEqual(self._outcomes(events)[-1]["outcome"], "completed")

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

    def test_an_unreadable_answer_ends_failed_and_the_session_continues(
        self,
    ) -> None:
        client = ScriptedModelClient(
            ["", "", "", "", _answer("Recovered.")]
        )
        session = self._open(client=client)
        failed = session.send("do the work")
        self.assertEqual(self._next(session)["event"], "request")
        outcome = self._next(session)
        self.assertEqual(outcome["event"], "outcome")
        self.assertEqual(outcome["outcome"], "failed")
        self.assertIn("no readable answer", outcome["reason"])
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
        client = ScriptedModelClient([_answer(answer), _answer("Next answer.")])
        session = self._open(client=client)
        request = session.send("write a long answer")
        self.assertEqual(self._next(session)["event"], "request")
        first = self._next(session)
        self.assertEqual(first["event"], "text")
        self.assertTrue(session.interrupt(request))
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


if __name__ == "__main__":
    unittest.main()
