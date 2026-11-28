from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from forgel.artifacts import write_json
from forgel.layout import ProjectLayout
from forgel.runtime_model import (
    HANDOFFS,
    HANDOFF_ACTORS,
    HANDOFF_RULE,
    ROLES,
    process_model,
)


class RuntimeModelTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.layout = ProjectLayout.detect(self._tmp.name)

    def test_the_map_covers_every_main_stage_and_gate(self) -> None:
        text = process_model(self.layout, {"id": "demo"})

        for stage in (
            "intake and control",
            "project setup",
            "planning",
            "execution",
            "verification",
            "release",
            "deploy",
            "external changes",
        ):
            self.assertIn(stage, text)
        self.assertIn("Control and gates:", text)
        self.assertIn("Release policy:", text)
        self.assertIn("published tag is immutable", text)
        self.assertIn("never by an agent", text)
        self.assertIn("without its audit is not published", text)
        self.assertNotIn("Current releases:", text)

    def test_the_map_lists_the_current_releases(self) -> None:
        write_json(
            self.layout.artifact(
                "docs/program/releases/20260101000000_demo/release.json"
            ),
            {
                "id": "20260101000000_demo",
                "title": "Demo release",
                "status": "released",
                "repos": {"code": {"version": "1.2.3"}},
            },
        )

        text = process_model(self.layout, {"id": "demo"})

        self.assertIn("Current releases:", text)
        self.assertIn("Demo release: released (code 1.2.3)", text)

    def test_every_handoff_names_a_known_actor(self) -> None:
        for source, _outcome, target in HANDOFFS:
            self.assertIn(source, HANDOFF_ACTORS)
            self.assertIn(target, HANDOFF_ACTORS)

    def test_every_role_is_reachable_from_the_entry_points(self) -> None:
        reached = {"project agent", "runtime"}
        changed = True
        while changed:
            changed = False
            for source, _outcome, target in HANDOFFS:
                if source in reached and target not in reached:
                    reached.add(target)
                    changed = True
        self.assertEqual(set(ROLES) - reached, set())

    def test_the_release_audit_has_one_edge_for_each_finding_kind(self) -> None:
        edges = {
            target: outcome
            for source, outcome, target in HANDOFFS
            if source == "release audit"
        }
        self.assertEqual(
            set(edges), {"runtime release train", "requirements writer",
                         "coding agent", "project agent"}
        )
        self.assertIn("behaviour gap", edges["requirements writer"])
        self.assertIn("code defect", edges["coding agent"])
        self.assertIn("process defect", edges["project agent"])

    def test_a_role_sees_where_it_is_and_its_next_handoff(self) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="coding agent"
        )
        self.assertIn("You are the coding agent.", text)
        self.assertIn("Where you are:", text)
        self.assertIn("you hand control to qa when the work is finished", text)
        self.assertIn(
            "control comes to you from reviewer when a concrete defect "
            "is found",
            text,
        )
        self.assertIn(HANDOFF_RULE, text)

    def test_a_role_without_an_owned_stage_is_located_where_it_is_called(
        self,
    ) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="controlling agent"
        )
        self.assertIn(
            "across stages, at the point the runtime hands control to you",
            text,
        )


if __name__ == "__main__":
    unittest.main()
