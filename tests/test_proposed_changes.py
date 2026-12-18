from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from typing import Any
from unittest.mock import patch

from forgel import entry
from forgel.agent import load_history
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.live import LiveSession, open_session
from forgel.model import ScriptedModelClient
from forgel.program_manifest import set_entries
from forgel.projects import create_project
from forgel.session import conversation
from forgel.tasks import list_tasks

REPO_ROOT = Path(__file__).resolve().parents[1]

README_BEFORE = "# app\n"
README_AFTER = "# the app\n\n## Greeting\n\nThe app greets a visitor.\n"
GREETING = "def greet() -> str:\n    return 'hi'\n"


def _answer(text: str) -> str:
    return json.dumps({"kind": "answer", "reply": text})


def _changes(reply: str, files: list[dict[str, Any]]) -> str:
    return json.dumps(
        {
            "kind": "file_changes",
            "reply": reply,
            "repo_id": "main",
            "files": files,
        }
    )


def _greeting_proposal(reply: str = "Adds a greeting module.") -> str:
    return _changes(
        reply,
        [
            {"path": "app/greeting.py", "content": GREETING},
            {"path": "README.md", "content": README_AFTER},
        ],
    )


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
        self.project_id = create_project(
            self.settings, self.ledger, "Proposals", "A brief.", mode="brownfield"
        )
        project = self.ledger.get_project(self.project_id)
        assert project is not None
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
        self.repo = self.layout.repo_path("main")
        self.repo.mkdir(parents=True, exist_ok=True)
        (self.repo / "README.md").write_text(README_BEFORE, encoding="utf-8")
        (self.repo / "notes.txt").write_text("notes\n", encoding="utf-8")

    # ------------------------------------------------------------- utilities

    def _open(self, client: Any, session: str = "local") -> LiveSession:
        return open_session(
            self.settings,
            self.ledger,
            self.project_id,
            session=session,
            client=client,
        )

    def _next(self, session: LiveSession) -> dict[str, Any]:
        event = session.next_event(timeout=30)
        self.assertIsNotNone(event, "the session ended before it answered")
        return event

    def _until(
        self, session: LiveSession, kind: str, **match: Any
    ) -> list[dict[str, Any]]:
        events: list[dict[str, Any]] = []
        while True:
            event = self._next(session)
            events.append(event)
            if event["event"] == kind and all(
                event.get(key) == value for key, value in match.items()
            ):
                return events

    def _drain(self, session: LiveSession) -> list[dict[str, Any]]:
        events: list[dict[str, Any]] = []
        while True:
            event = session.next_event(timeout=30)
            if event is None:
                return events
            events.append(event)

    def _proposal_events(
        self, events: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        return [item for item in events if item["event"] == "proposal"]

    def _text(self, path: str) -> str:
        return (self.repo / path).read_text(encoding="utf-8")

    def _exists(self, path: str) -> bool:
        return (self.repo / path).exists()

    def _recorded(self, status: str) -> list[dict[str, Any]]:
        return [
            item
            for item in self.ledger.events(self.project_id)
            if item["stage"] == "proposal" and item["status"] == status
        ]


class ProposalTest(_Base):
    # ------------------------------------------------ the proposal itself

    def test_a_product_request_shows_the_change_before_any_file_changes(self) -> None:
        session = self._open(
            ScriptedModelClient([_greeting_proposal("Adds a greeting module.")])
        )
        request = session.send("add a greeting module")
        events = self._until(session, "outcome", request=request)
        proposals = self._proposal_events(events)

        # Each change of the answer is shown as its own proposal, in order.
        self.assertEqual(len(proposals), 2)
        self.assertEqual(
            [item["files"][0]["path"] for item in proposals],
            ["app/greeting.py", "README.md"],
        )
        first, second = proposals
        self.assertEqual(first["request"], request)
        self.assertEqual(first["status"], "awaiting_confirmation")
        self.assertEqual(first["files_count"], 1)
        greeting = first["files"][0]
        self.assertEqual(greeting["change"], "created")
        self.assertEqual(greeting["added"], GREETING.splitlines())
        readme = second["files"][0]
        self.assertEqual(readme["change"], "modified")
        self.assertIn("# the app", readme["added"])
        self.assertIn("# app", readme["removed"])
        self.assertGreater(readme["removed_lines"], 0)

        # Nothing is applied and the request is not done.
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(self._text("README.md"), README_BEFORE)
        self.assertEqual(events[-1]["outcome"], "awaiting_confirmation")
        self.assertEqual(
            events[-1]["proposals"], [first["proposal"], second["proposal"]]
        )
        self.assertEqual(list_tasks(self.layout), [])

        # The dialogue is still there and the session still reads it.
        turns = load_history(self.layout, session=str(0))
        self.assertTrue(
            any("add a greeting module" in item["text"] for item in turns)
        )
        self.assertTrue(
            any("Adds a greeting module." in item["text"] for item in turns)
        )
        self.assertEqual(len(session.pending_proposals()), 2)
        session.close()
        self._drain(session)

    def test_a_question_produces_no_proposal(self) -> None:
        session = self._open(ScriptedModelClient([_answer("It is an app.")]))
        request = session.send("what is this?")
        events = self._until(session, "outcome", request=request)
        self.assertEqual(self._proposal_events(events), [])
        self.assertEqual(events[-1]["outcome"], "completed")
        self.assertEqual(
            "".join(
                item["text"] for item in events if item["event"] == "text"
            ),
            "It is an app.",
        )
        self.assertEqual(session.pending_proposals(), [])
        session.close()
        self._drain(session)

    def test_a_deleted_file_is_part_of_the_proposal(self) -> None:
        (self.repo / "old.txt").write_text("old line\nkept line\n", encoding="utf-8")
        session = self._open(
            ScriptedModelClient(
                [
                    _changes(
                        "Removes the old file.",
                        [{"path": "old.txt", "delete": True}],
                    )
                ]
            )
        )
        request = session.send("remove the old file")
        proposal = self._proposal_events(
            self._until(session, "outcome", request=request)
        )[0]
        files = {item["path"]: item for item in proposal["files"]}
        self.assertEqual(files["old.txt"]["change"], "deleted")
        self.assertEqual(
            files["old.txt"]["removed"], ["old line", "kept line"]
        )
        self.assertEqual(files["old.txt"]["added"], [])
        self.assertTrue(self._exists("old.txt"))

        session.decide(proposal["proposal"], accepted=True)
        decision = self._until(
            session, "decision", proposal=proposal["proposal"]
        )[-1]
        self.assertTrue(decision["ok"], decision)
        self.assertFalse(self._exists("old.txt"))
        self.assertEqual(decision["files"][0]["state"], "deleted")
        session.close()
        self._drain(session)

    def test_every_event_states_the_project_it_belongs_to(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        events = self._until(session, "outcome", request=request)
        first = self._proposal_events(events)[0]
        session.decide(first["proposal"], accepted=True)
        events += self._until(
            session, "decision", proposal=first["proposal"]
        )
        session.close()
        events += self._drain(session)
        self.assertTrue(
            {"request", "text", "proposal", "decision", "outcome"}
            <= {item["event"] for item in events}
        )
        self.assertEqual(
            {item["project"] for item in events}, {self.project_id}
        )

    def test_a_change_outside_the_repository_is_refused(self) -> None:
        session = self._open(
            ScriptedModelClient(
                [
                    _changes(
                        "Writes elsewhere.",
                        [{"path": "../outside.txt", "content": "x\n"}],
                    ),
                    _answer("It is an app."),
                ]
            )
        )
        request = session.send("write outside the repository")
        events = self._until(session, "outcome", request=request)
        self.assertEqual(self._proposal_events(events), [])
        self.assertEqual(events[-1]["outcome"], "failed")
        self.assertIn("leave the repository", events[-1]["reason"])
        self.assertFalse((self.repo.parent / "outside.txt").exists())

        second = session.send("what is this?")
        self.assertEqual(
            self._until(session, "outcome", request=second)[-1]["outcome"],
            "completed",
        )
        session.close()
        self._drain(session)

    # ----------------------------------------------------- decision: exactly

    def test_confirming_applies_exactly_what_was_shown(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        first, second = self._proposal_events(
            self._until(session, "outcome", request=request)
        )

        states: dict[str, str] = {}
        for proposal in (first, second):
            session.decide(proposal["proposal"], accepted=True)
            decision = self._until(
                session, "decision", proposal=proposal["proposal"]
            )[-1]
            self.assertTrue(decision["ok"], decision)
            self.assertEqual(decision["decision"], "accepted")
            self.assertTrue(decision["text"])
            states.update(
                {item["path"]: item["state"] for item in decision["files"]}
            )

        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_AFTER)
        # No file outside the proposals was touched.
        self.assertEqual(self._text("notes.txt"), "notes\n")
        self.assertEqual(
            states, {"app/greeting.py": "applied", "README.md": "applied"}
        )
        # The engine recorded the accepted result of each change as its own work.
        accepted = self._recorded("accepted")
        self.assertEqual(
            sorted(json.loads(item["payload"])["files"][0] for item in accepted),
            ["README.md", "app/greeting.py"],
        )
        self.assertEqual(session.pending_proposals(), [])
        session.close()
        self._drain(session)

    def test_an_outdated_proposal_applies_nothing_and_a_fresh_one_appears(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        greeting, readme = self._proposal_events(
            self._until(session, "outcome", request=request)
        )
        (self.repo / "README.md").write_text(
            "# app\n\nEdited by hand.\n", encoding="utf-8"
        )

        session.decide(readme["proposal"], accepted=True)
        decision = self._until(
            session, "decision", proposal=readme["proposal"]
        )[-1]
        self.assertFalse(decision["ok"])
        self.assertEqual(decision["decision"], "superseded")
        self.assertIn("README.md", decision["text"])
        # Nothing of the outdated change was applied, and the other change of
        # the same request is still waiting for its own decision.
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(
            self._text("README.md"), "# app\n\nEdited by hand.\n"
        )
        fresh = self._next(session)
        self.assertEqual(fresh["event"], "proposal")
        self.assertEqual(fresh["request"], request)
        self.assertNotEqual(fresh["proposal"], readme["proposal"])
        self.assertEqual(fresh["status"], "awaiting_confirmation")
        self.assertEqual(
            [item["path"] for item in fresh["files"]], ["README.md"]
        )

        session.decide(greeting["proposal"], accepted=True)
        applied = self._until(
            session, "decision", proposal=greeting["proposal"]
        )[-1]
        self.assertTrue(applied["ok"], applied)
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(
            self._text("README.md"), "# app\n\nEdited by hand.\n"
        )

        session.decide(fresh["proposal"], accepted=True)
        renewed = self._until(
            session, "decision", proposal=fresh["proposal"]
        )[-1]
        self.assertTrue(renewed["ok"], renewed)
        self.assertEqual(self._text("README.md"), README_AFTER)
        session.close()
        self._drain(session)

    def test_a_confirmation_with_nothing_left_to_change_applies_nothing(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        proposals = self._proposal_events(
            self._until(session, "outcome", request=request)
        )
        # The same content arrives by hand before the decisions are taken.
        (self.repo / "app").mkdir()
        (self.repo / "app/greeting.py").write_text(GREETING, encoding="utf-8")
        (self.repo / "README.md").write_text(README_AFTER, encoding="utf-8")

        for proposal in proposals:
            session.decide(proposal["proposal"], accepted=True)
            decision = self._until(
                session, "decision", proposal=proposal["proposal"]
            )[-1]
            self.assertFalse(decision["ok"])
            self.assertEqual(decision["decision"], "superseded")
            self.assertTrue(decision["text"])
        self.assertEqual(session.pending_proposals(), [])
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_AFTER)
        session.close()
        self._drain(session)

    def test_a_repeated_decision_changes_nothing(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        proposal = self._proposal_events(
            self._until(session, "outcome", request=request)
        )[0]
        session.decide(proposal["proposal"], accepted=True)
        self._until(session, "decision", proposal=proposal["proposal"])

        session.decide(proposal["proposal"], accepted=True)
        again = self._until(
            session, "decision", proposal=proposal["proposal"]
        )[-1]
        self.assertFalse(again["ok"])
        self.assertEqual(again["decision"], "accepted")
        self.assertTrue(again["text"])
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_BEFORE)
        self.assertEqual(len(self._recorded("accepted")), 1)
        session.close()
        self._drain(session)

    # ------------------------------------------------- rejection and restart

    def test_a_decision_is_readable_in_the_conversation(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        proposals = self._proposal_events(
            self._until(session, "outcome", request=request)
        )
        decisions = []
        for proposal in proposals:
            session.decide(proposal["proposal"], accepted=True)
            decisions.append(
                self._until(
                    session, "decision", proposal=proposal["proposal"]
                )[-1]
            )
        turns = conversation(self.ledger, "local", limit=20)
        self.assertEqual(
            [turn["role"] for turn in turns],
            ["user", "assistant", "assistant", "assistant"],
        )
        self.assertTrue(turns[0]["text"].startswith("add a greeting module"))
        for decision in decisions:
            self.assertEqual(
                sum(1 for turn in turns if turn["text"] == decision["text"]), 1
            )
            self.assertIn(
                decision["files"][0]["path"], decision["text"]
            )

        # A repeated decision changes nothing, the record included.
        session.decide(proposals[0]["proposal"], accepted=True)
        self._until(
            session, "decision", proposal=proposals[0]["proposal"]
        )
        self.assertEqual(
            conversation(self.ledger, "local", limit=20), turns
        )
        session.close()
        self._drain(session)

    def test_a_rejection_applies_nothing_and_the_session_continues(self) -> None:
        session = self._open(
            ScriptedModelClient([_greeting_proposal(), _answer("It is an app.")])
        )
        request = session.send("add a greeting module")
        proposals = self._proposal_events(
            self._until(session, "outcome", request=request)
        )

        for proposal in proposals:
            session.decide(proposal["proposal"], accepted=False)
            decision = self._until(
                session, "decision", proposal=proposal["proposal"]
            )[-1]
            self.assertTrue(decision["ok"], decision)
            self.assertEqual(decision["decision"], "rejected")
            self.assertTrue(decision["text"])
            self.assertEqual(
                {item["path"]: item["state"] for item in decision["files"]},
                {proposal["files"][0]["path"]: "unchanged"},
            )
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(self._text("README.md"), README_BEFORE)
        # A rejection is a normal outcome, recorded as such.
        self.assertEqual(len(self._recorded("rejected")), 2)
        self.assertFalse(self._recorded("failed"))

        # The session accepts the next message.
        second = session.send("what is this?")
        events = self._until(session, "outcome", request=second)
        self.assertEqual(events[-1]["outcome"], "completed")
        session.close()
        self._drain(session)

    def test_a_pending_proposal_survives_a_client_restart(self) -> None:
        first = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = first.send("add a greeting module")
        proposals = self._proposal_events(
            self._until(first, "outcome", request=request)
        )
        first.close()
        self._drain(first)

        second = self._open(ScriptedModelClient([_answer("It is an app.")]))
        restored = [self._next(second), self._next(second)]
        self.assertEqual([item["event"] for item in restored], ["proposal"] * 2)
        self.assertEqual(
            [item["proposal"] for item in restored],
            [item["proposal"] for item in proposals],
        )
        for item in restored:
            self.assertEqual(item["status"], "awaiting_confirmation")
            self.assertEqual(len(item["files"]), 1)
        files = {item["files"][0]["path"]: item["files"][0] for item in restored}
        self.assertEqual(set(files), {"app/greeting.py", "README.md"})
        self.assertIn("# the app", files["README.md"]["added"])
        self.assertIn("# app", files["README.md"]["removed"])

        for proposal in proposals:
            second.decide(proposal["proposal"], accepted=True)
            decision = self._until(
                second, "decision", proposal=proposal["proposal"]
            )[-1]
            self.assertTrue(decision["ok"], decision)
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_AFTER)

        # A restarted session does not repeat a decided request id.
        later = second.send("what is this?")
        self.assertNotEqual(later, request)
        self.assertEqual(
            self._until(second, "outcome", request=later)[-1]["outcome"],
            "completed",
        )
        second.close()
        self._drain(second)

    # ----------------------------------------- one answer, several changes

    def test_each_change_of_one_answer_is_decided_on_its_own(self) -> None:
        session = self._open(ScriptedModelClient([_greeting_proposal()]))
        request = session.send("add a greeting module")
        greeting, readme = self._proposal_events(
            self._until(session, "outcome", request=request)
        )

        session.decide(greeting["proposal"], accepted=True)
        accepted = self._until(
            session, "decision", proposal=greeting["proposal"]
        )[-1]
        self.assertTrue(accepted["ok"], accepted)
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_BEFORE)

        session.decide(readme["proposal"], accepted=False)
        rejected = self._until(
            session, "decision", proposal=readme["proposal"]
        )[-1]
        self.assertTrue(rejected["ok"], rejected)
        self.assertEqual(rejected["decision"], "rejected")
        self.assertEqual(self._text("README.md"), README_BEFORE)

        outcome = self._until(session, "outcome", request=request)[-1]
        self.assertEqual(outcome["outcome"], "completed")
        self.assertEqual(
            [
                (item["path"], item["decision"], item["state"])
                for item in outcome["changes"]
            ],
            [
                ("app/greeting.py", "accepted", "applied"),
                ("README.md", "rejected", "unchanged"),
            ],
        )
        session.close()
        self._drain(session)

    def test_a_message_sent_while_a_change_is_undecided_runs_after_it(self) -> None:
        session = self._open(
            ScriptedModelClient([_greeting_proposal(), _answer("It is an app.")])
        )
        request = session.send("add a greeting module")
        greeting, readme = self._proposal_events(
            self._until(session, "outcome", request=request)
        )

        # The message is accepted while the change is undecided, and kept.
        second = session.send("what is this?")
        session.decide(greeting["proposal"], accepted=True)
        self._until(session, "decision", proposal=greeting["proposal"])
        session.decide(readme["proposal"], accepted=False)
        self._until(session, "decision", proposal=readme["proposal"])

        # Only then is it answered, and both changes are in effect.
        outcome = self._until(session, "outcome", request=second)[-1]
        self.assertEqual(outcome["outcome"], "completed")
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_BEFORE)
        session.close()
        self._drain(session)

    # -------------------------------------------------------- failed applying

    def test_a_failed_application_keeps_the_session_open(self) -> None:
        session = self._open(
            ScriptedModelClient(
                [
                    _changes(
                        "Adds a note and a nested file.",
                        [
                            {"path": "notes.txt", "content": "notes changed\n"},
                            {
                                "path": "README.md/inner.txt",
                                "content": "cannot be written\n",
                            },
                        ],
                    ),
                    _answer("It is an app."),
                ]
            )
        )
        request = session.send("change the notes")
        proposals = self._proposal_events(
            self._until(session, "outcome", request=request)
        )
        self.assertEqual(
            [item["files"][0]["path"] for item in proposals],
            ["notes.txt", "README.md/inner.txt"],
        )

        session.decide(proposals[0]["proposal"], accepted=True)
        applied = self._until(
            session, "decision", proposal=proposals[0]["proposal"]
        )[-1]
        self.assertTrue(applied["ok"], applied)
        self.assertEqual(self._text("notes.txt"), "notes changed\n")

        session.decide(proposals[1]["proposal"], accepted=True)
        decision = self._until(
            session, "decision", proposal=proposals[1]["proposal"]
        )[-1]
        self.assertFalse(decision["ok"], decision)
        self.assertEqual(decision["decision"], "accepted")
        self.assertIn("README.md/inner.txt", decision["text"])
        self.assertIn("send the request again", decision["text"])
        self.assertEqual(decision["files"][0]["state"], "missing")
        self.assertTrue(self._recorded("failed"))

        # The request completes as failed, naming what happened to each change.
        outcome = self._until(session, "outcome", request=request)[-1]
        self.assertEqual(outcome["outcome"], "failed")
        self.assertIn("README.md/inner.txt", outcome.get("reason", ""))
        self.assertEqual(
            [
                (item["path"], item["decision"])
                for item in outcome["changes"]
            ],
            [
                ("notes.txt", "accepted"),
                ("README.md/inner.txt", "failed"),
            ],
        )

        # The session stays open for the next message.
        second = session.send("what is this?")
        after = self._until(session, "outcome", request=second)
        self.assertEqual(after[-1]["outcome"], "completed")
        session.close()
        self._drain(session)


class ScriptedCommandTest(_Base):
    def _say(self, responses: list[str], text: str) -> dict[str, Any]:
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": responses}), encoding="utf-8"
        )
        out = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
            # The sequence below is the plan flow itself: the agent's plan
            # action, the plan, the specification, the requirements gate and
            # the closing answer. The product stage runs ahead of planning when
            # the environment enables it, which would spend one of those
            # answers, so the check states the stages its sequence describes
            # instead of inheriting them.
            "FORGEL_PRODUCT_AGENT": "0",
        }
        with patch.dict(os.environ, environment, clear=False):
            with redirect_stdout(out):
                code = entry.execute(
                    [
                        "say",
                        "--project",
                        self.project_id,
                        "--text",
                        text,
                        "--json",
                        "--home",
                        str(self.home),
                    ]
                )
        self.assertEqual(code, 0, out.getvalue())
        return json.loads(out.getvalue().strip().splitlines()[-1])

    def test_a_scripted_command_keeps_its_previous_outcome(self) -> None:
        agent = {
            "kind": "action",
            "reply": "Planning.",
            "action": "plan",
            "action_args": {
                "goal": "Add a health endpoint",
                "requirements": ["Expose a health endpoint"],
                "acceptance": ["The endpoint answers"],
            },
        }
        plan = {
            "notes": "One step.",
            "tasks": [
                {
                    "title": "Add a health endpoint",
                    "summary": "Expose a health endpoint",
                    "repo_id": "main",
                }
            ],
        }
        spec = {
            "problem": "No health endpoint",
            "outcome": "The endpoint answers",
            "scope": ["the health endpoint"],
            "non_goals": [],
            "requirements": ["Expose a health endpoint"],
            "acceptance": ["The endpoint answers"],
            "constraints": [],
            "assumptions": [],
            "risks": [],
        }
        critic = {"sufficient": True, "findings": []}
        data = self._say(
            [
                json.dumps(agent),
                json.dumps(plan),
                json.dumps(spec),
                json.dumps(critic),
                json.dumps({"kind": "answer", "reply": "Planned."}),
            ],
            "add a health endpoint",
        )
        self.assertTrue(data["ok"], data)
        self.assertEqual(data["kind"], "plan")
        self.assertEqual(data["actions"][0]["action"], "plan")
        self.assertEqual(len(list_tasks(self.layout)), 1)
        self.assertNotIn("proposal", data)

    def test_a_scripted_command_writes_nothing_for_a_proposed_change(self) -> None:
        data = self._say([_greeting_proposal()], "add a greeting module")
        self.assertTrue(data["ok"], data)
        self.assertEqual(data["kind"], "answer")
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(self._text("README.md"), README_BEFORE)


class LiveCommandTest(_Base):
    def test_the_caller_decides_each_change_in_the_stream(self) -> None:
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [_greeting_proposal()]}), encoding="utf-8"
        )
        stdin = (
            '{"action": "send", "text": "add a greeting module"}\n'
            '{"action": "accept", "proposal": "p1"}\n'
            '{"action": "reject", "proposal": "p2"}\n'
        )
        out = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }
        with patch.dict(os.environ, environment, clear=False):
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
        events = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        kinds = [item["event"] for item in events]
        self.assertEqual(kinds.count("proposal"), 2)
        self.assertEqual(kinds.count("decision"), 2)
        self.assertLess(kinds.index("proposal"), kinds.index("decision"))
        decisions = {
            item["proposal"]: item
            for item in events
            if item["event"] == "decision"
        }
        self.assertTrue(decisions["p1"]["ok"], decisions["p1"])
        self.assertEqual(decisions["p1"]["decision"], "accepted")
        self.assertTrue(decisions["p2"]["ok"], decisions["p2"])
        self.assertEqual(decisions["p2"]["decision"], "rejected")
        self.assertEqual(self._text("app/greeting.py"), GREETING)
        self.assertEqual(self._text("README.md"), README_BEFORE)
        done = [
            item
            for item in events
            if item["event"] == "outcome" and item.get("changes")
        ][-1]
        self.assertEqual(done["outcome"], "completed")
        self.assertEqual(
            [(item["path"], item["decision"]) for item in done["changes"]],
            [("app/greeting.py", "accepted"), ("README.md", "rejected")],
        )


class ScriptedProposalDecisionTest(_Base):
    """One request of the client offers its change and takes its decision."""

    def _say(self, response: str, answer: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [response]}), encoding="utf-8"
        )
        out = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }
        with patch.dict(os.environ, environment, clear=False):
            with patch("sys.stdin", io.StringIO(answer)):
                with redirect_stdout(out):
                    code = entry.execute(
                        [
                            "say",
                            "--project",
                            self.project_id,
                            "--text",
                            "add a greeting module",
                            "--json",
                            "--home",
                            str(self.home),
                        ]
                    )
        self.assertEqual(code, 0, out.getvalue())
        objects = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        return objects[-1], objects[:-1]

    def test_the_shown_change_is_offered_before_anything_is_written(self) -> None:
        data, events = self._say(_greeting_proposal(), "")
        offered = [item for item in events if item.get("kind") == "proposal"]
        self.assertEqual(
            [(item["id"], item["files"][0]["path"]) for item in offered],
            [("p1", "app/greeting.py"), ("p2", "README.md")],
        )
        self.assertEqual(
            offered[0]["files"][0]["added"], GREETING.splitlines()
        )
        self.assertEqual(
            offered[1]["files"][0]["added"], README_AFTER.splitlines()
        )
        self.assertEqual(
            offered[1]["files"][0]["removed"], [README_BEFORE.strip()]
        )
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(self._text("README.md"), README_BEFORE)
        self.assertEqual(
            [item["decision"] for item in data["proposal"]],
            ["undecided", "undecided"],
        )

    def test_an_accepted_change_is_applied_exactly_as_it_was_shown(self) -> None:
        data, _events = self._say(
            _greeting_proposal(), json.dumps({"proposal": "p1", "decision": "accept"})
        )
        self.assertTrue(data["ok"], data)
        self.assertEqual(data["proposal"][0]["decision"], "accept")
        self.assertEqual(self._text("app/greeting.py"), GREETING)

    def test_a_rejected_change_leaves_the_files_as_they_were(self) -> None:
        data, _events = self._say(
            _greeting_proposal(), json.dumps({"proposal": "p1", "decision": "reject"})
        )
        self.assertEqual(data["proposal"][0]["decision"], "reject")
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(self._text("README.md"), README_BEFORE)

    def test_a_command_that_cannot_answer_keeps_its_previous_outcome(self) -> None:
        (self.home / "model-script.json").write_text(
            json.dumps({"responses": [_greeting_proposal()]}), encoding="utf-8"
        )
        out = io.StringIO()
        environment = {
            "FORGEL_MODEL_MODE": "script",
            "FORGEL_MODEL_API_KEY": "",
            "FORGEL_PEAK_POLICY": "always",
        }
        with patch.dict(os.environ, environment, clear=False):
            with open(os.devnull, encoding="utf-8") as no_input:
                with patch("sys.stdin", no_input):
                    with redirect_stdout(out):
                        code = entry.execute(
                            [
                                "say",
                                "--project",
                                self.project_id,
                                "--text",
                                "add a greeting module",
                                "--json",
                                "--home",
                                str(self.home),
                            ]
                        )
        self.assertEqual(code, 0, out.getvalue())
        objects = [
            json.loads(line)
            for line in out.getvalue().splitlines()
            if line.strip()
        ]
        self.assertEqual(len(objects), 1, out.getvalue())
        self.assertEqual(objects[0]["kind"], "answer")
        self.assertNotIn("proposal", objects[0])
        self.assertFalse(self._exists("app/greeting.py"))
        self.assertEqual(self._text("README.md"), README_BEFORE)


if __name__ == "__main__":
    unittest.main()
