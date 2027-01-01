from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from forgel.artifacts import write_json
from forgel.layout import ProjectLayout
from forgel.runtime_model import (
    DEFAULT_ROLE,
    E2E_RULES,
    HANDOFFS,
    HANDOFF_ACTORS,
    HANDOFF_RULE,
    ROLES,
    process_model,
)

E2E_BOUND_ROLES = (
    "planner",
    "requirements writer",
    "coding agent",
    "qa",
    "reviewer",
    "release audit",
    "controlling agent",
)

E2E_BINDING_REACH = (
    "every plan, specification, acceptance criterion, implementation, "
    "verification, review and release audit"
)

DETERMINISTIC_OUTCOME_FRAGMENTS = (
    "deterministic and can be verified reliably",
    "criterion is changed to one that can be verified reliably",
    "removed from the declared end-to-end set",
    "recorded together with its justification",
    E2E_BINDING_REACH,
)

STATE_ISOLATION_FRAGMENTS = (
    "fully reset between end-to-end scenarios, or between related groups",
    "order in which scenarios run cannot affect any outcome",
    "proportionate to the goal it serves",
    "approach must change instead of the cost being accepted",
    E2E_BINDING_REACH,
)

NO_DURATION_BUDGET_FRAGMENTS = (
    "No duration or time budget or limit may ever be introduced anywhere",
    "requirements, acceptance criteria, specifications, checks, gates or code",
    "duration protection is already provided by the runtime's existing "
    "liveness supervision",
    "any new duration limit is redundant and harmful",
    E2E_BINDING_REACH,
)

EXISTING_E2E_FRAGMENTS = (
    "real user experience on the full product stack",
    "never replaced by a stub",
    "genuinely external call",
    "A product with a UI is verified through that UI",
    "several independent user surfaces",
    "no UI at all",
    "skipped end-to-end check is never a pass",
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
        self.assertIn("release tag points at the release's own commit", text)
        self.assertIn("never by an agent", text)
        self.assertIn("without its audit is not published", text)
        self.assertNotIn("Current releases:", text)

    def test_every_role_receives_the_e2e_rules(self) -> None:
        for role in ROLES:
            text = process_model(
                self.layout, {"id": "demo"}, role=role
            )
            self.assertIn(
                "End-to-end verification rules", text, role
            )
            self.assertIn(
                "never replaced by a stub", text, role
            )
            self.assertIn(
                "skipped end-to-end check is never a pass",
                text,
                role,
            )
            self.assertIn(
                "several independent user surfaces", text, role
            )
            for fragment in (
                DETERMINISTIC_OUTCOME_FRAGMENTS
                + STATE_ISOLATION_FRAGMENTS
                + NO_DURATION_BUDGET_FRAGMENTS
            ):
                self.assertIn(fragment, text, role)

    def test_every_role_receives_the_step_level_owner_message_rule(self) -> None:
        for role in (DEFAULT_ROLE, *ROLES):
            text = process_model(self.layout, {"id": "demo"}, role=role)
            self.assertIn("Owner messages:", text, role)
            for fragment in (
                "between the individual steps of whichever agent is working",
                "one model call, one tool call or one command",
                "at every stage of the work",
                "not only at a handover between agents",
            ):
                self.assertIn(fragment, text, role)

    def test_rules_require_deterministic_outcomes_and_both_remedies(
        self,
    ) -> None:
        rules = " ".join(E2E_RULES)
        for fragment in DETERMINISTIC_OUTCOME_FRAGMENTS:
            self.assertIn(fragment, rules)

    def test_rules_require_state_isolation_and_proportionate_cost(
        self,
    ) -> None:
        rules = " ".join(E2E_RULES)
        for fragment in STATE_ISOLATION_FRAGMENTS:
            self.assertIn(fragment, rules)

    def test_rules_forbid_duration_and_time_budgets(self) -> None:
        rules = " ".join(E2E_RULES)
        for fragment in NO_DURATION_BUDGET_FRAGMENTS:
            self.assertIn(fragment, rules)

    def test_every_role_receives_each_e2e_rule_unchanged(self) -> None:
        for role in (DEFAULT_ROLE, *ROLES):
            text = process_model(self.layout, {"id": "demo"}, role=role)
            for rule in E2E_RULES:
                self.assertIn(rule, text, role)
            for fragment in (
                NO_DURATION_BUDGET_FRAGMENTS
                + STATE_ISOLATION_FRAGMENTS
                + DETERMINISTIC_OUTCOME_FRAGMENTS
                + EXISTING_E2E_FRAGMENTS
            ):
                self.assertIn(fragment, text, role)

    def test_named_roles_receive_both_obligations_intact(self) -> None:
        for role in E2E_BOUND_ROLES:
            text = process_model(
                self.layout, {"id": "demo"}, role=role
            )
            self.assertIn(
                "End-to-end verification rules (binding on "
                + E2E_BINDING_REACH + ")",
                text,
                role,
            )
            for fragment in (
                DETERMINISTIC_OUTCOME_FRAGMENTS
                + STATE_ISOLATION_FRAGMENTS
            ):
                self.assertIn(fragment, text, role)

    def test_named_roles_keep_every_existing_e2e_rule(self) -> None:
        for role in E2E_BOUND_ROLES:
            text = process_model(
                self.layout, {"id": "demo"}, role=role
            )
            for fragment in EXISTING_E2E_FRAGMENTS:
                self.assertIn(fragment, text, role)

    def test_the_process_model_states_review_as_the_last_stage(self) -> None:
        for role in (DEFAULT_ROLE, *ROLES):
            text = " ".join(process_model(
                self.layout, {"id": "demo"}, role=role
            ).split())
            self.assertNotIn("accept a task", text, role)
            self.assertNotIn("acceptance:", text, role)
        owner = " ".join(process_model(
            self.layout, {"id": "demo"}, role=DEFAULT_ROLE
        ).split())
        self.assertIn("A green review completes the task", owner)
        for phrase in (
            "accept a task",
            "acceptance stage",
            "acceptance state",
            "acceptance:",
        ):
            self.assertNotIn(phrase, owner.casefold())

    def test_the_gate_may_not_narrow_a_recorded_decision(self) -> None:
        text = process_model(
            self.layout,
            {"id": "demo"},
            role="release requirements gate",
        )
        self.assertIn("recorded owner decision is binding", text)
        self.assertIn(
            "never accept a specification that narrows", text
        )

    def test_the_map_states_where_e2e_tests_live(self) -> None:
        text = process_model(self.layout, {"id": "demo"})
        self.assertIn("E2E location: repository e2e", text)

    def test_the_e2e_flag_is_rendered_in_the_map(self) -> None:
        (self.layout.control / "forgel.toml").write_text(
            "[e2e]\nenabled = false\n", encoding="utf-8"
        )
        text = process_model(self.layout, {"id": "demo"})
        self.assertIn("End-to-end verification: disabled", text)
        self.assertIn("do not require, plan or add e2e", text)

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

    def test_the_release_audit_sends_every_finding_back_to_work(self) -> None:
        edges = [
            (outcome, target)
            for source, outcome, target in HANDOFFS
            if source == "release audit"
        ]
        self.assertEqual(
            {target for _outcome, target in edges},
            {"audit verdict gate"},
        )
        self.assertIn(
            (
                "release audit",
                "the audit returns its result",
                "audit verdict gate",
            ),
            HANDOFFS,
        )
        gate_edges = [
            (outcome, target)
            for source, outcome, target in HANDOFFS
            if source == "audit verdict gate"
        ]
        self.assertEqual(
            {target for _outcome, target in gate_edges},
            {
                "release audit",
                "release finalizer",
                "requirements writer",
                "coding agent",
                "product agent",
            },
        )
        self.assertIn(
            (
                "audit verdict gate",
                "the audit result is incorrect; correct the findings and "
                "audit again",
                "release audit",
            ),
            HANDOFFS,
        )
        self.assertIn(
            (
                "release finalizer",
                "every internal alpha version is replaced by the release "
                "version",
                "runtime release train",
            ),
            HANDOFFS,
        )
        outcomes = " ".join(outcome for outcome, _target in gate_edges)
        self.assertIn("behaviour gap", outcomes)
        self.assertIn("code defect", outcomes)
        self.assertIn("process violation", outcomes)
        self.assertNotIn("blocked", outcomes)
        self.assertNotIn("owner", outcomes)

    def test_a_long_attempt_hands_over_and_can_continue(self) -> None:
        self.assertIn(
            (
                "coding agent",
                "the task cannot be completed, or the attempt reaches its "
                "progress checkpoint",
                "controlling agent",
            ),
            HANDOFFS,
        )
        self.assertIn(
            (
                "controlling agent",
                "the attempt is healthy; continue from the same place",
                "coding agent",
            ),
            HANDOFFS,
        )

    def test_a_role_sees_where_it_is_and_its_next_handoff(self) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="coding agent"
        )
        self.assertIn("You are the coding agent.", text)
        self.assertIn("Where you are:", text)
        self.assertIn(
            "you hand control to completion step when the work is finished",
            text,
        )
        self.assertIn(
            "control comes to you from reviewer when a concrete defect "
            "is found",
            text,
        )
        self.assertIn(HANDOFF_RULE, text)

    def test_the_project_agent_never_restates_a_work_request(self) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="project agent"
        )
        self.assertIn(
            "never returned to the owner as an answer", text
        )

    def test_the_owner_answers_one_clarification_batch(self) -> None:
        edges = set(HANDOFFS)
        self.assertIn(
            (
                "project agent",
                "the request needs one batch of material clarifications",
                "human gate",
            ),
            edges,
        )
        self.assertIn(
            (
                "human gate",
                "the owner answered the clarification batch",
                "project agent",
            ),
            edges,
        )

    def test_the_release_audit_compares_with_the_owner_statement(
        self,
    ) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="release audit"
        )
        self.assertIn("owner's original statement", text)
        self.assertIn("requirement_gap", text)

    def test_the_release_gate_verifies_against_the_conversation(
        self,
    ) -> None:
        text = process_model(
            self.layout,
            {"id": "demo"},
            role="release requirements gate",
        )
        self.assertIn("real conversation history", text)
        self.assertIn("semantic paraphrase", text)
        self.assertIn("sends the plan back", text)
        self.assertIn("Decomposition", text)

    def test_the_completion_step_owns_only_the_change_set(self) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="completion step"
        )
        self.assertIn(
            "You decide, for every uncommitted product file", text
        )
        self.assertIn(
            "generated or downloaded artifact is never committed", text
        )

    def test_the_controller_does_not_send_artifact_instructions(
        self,
    ) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="controlling agent"
        )
        self.assertIn("completion step owns the commit set", text)
        self.assertIn("never ask the coder to commit", text)

    def test_the_coding_agent_does_not_own_the_commit_or_the_review(
        self,
    ) -> None:
        text = process_model(
            self.layout, {"id": "demo"}, role="coding agent"
        )
        self.assertIn("completion step", text)
        self.assertIn("do not judge the review", text)
        self.assertIn("do not clean, revert, stage or inspect", text)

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


class ReplanHandoffTest(unittest.TestCase):
    def test_the_project_agent_can_hand_a_replan(self) -> None:
        edges = set(HANDOFFS)
        self.assertIn(
            (
                "project agent",
                "the owner asks to re-plan a release",
                "runtime release train",
            ),
            edges,
        )
        self.assertIn(
            (
                "runtime release train",
                "a release is re-planned, carrying a partially done task",
                "planner",
            ),
            edges,
        )

    def test_the_project_agent_can_stop_or_change_running_work(self) -> None:
        edges = set(HANDOFFS)
        self.assertIn(
            (
                "project agent",
                "the owner asks to stop a release",
                "runtime release train",
            ),
            edges,
        )
        self.assertIn(
            (
                "project agent",
                "the owner asks to cancel a task or change its requirements",
                "runtime release train",
            ),
            edges,
        )
