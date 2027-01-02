from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from forgel import command_output
from forgel import product
from forgel import questions
from forgel import transcripts
from forgel.artifacts import write_text
from forgel.config import Settings
from forgel.console import _release_fallback
from forgel.controller import Decision, OPERATIONS, decision_operations
from forgel.daemon import next_retry_wait, run_once
from forgel.layout import ProjectLayout
from forgel.ledger import Ledger
from forgel.model import (
    ModelError,
    ModelReply,
    ScriptedModelClient,
    ToolCall,
    project_model_name,
)
from forgel.program_manifest import set_entries, write_program
from forgel.projects import create_project
from forgel.providers.github import GithubProvider
from forgel.providers.github_api import GithubAPIError
from forgel.providers.github_auth import GithubCredentialMissingError
from forgel.release_train import (
    AUDIT_DECLARATION,
    AUDIT_PROMPT,
    AUDIT_VERDICT_GATE_DECLARATION,
    AUDIT_VERDICT_GATE_PROMPT,
    INITIAL_VERSION,
    UNRESOLVED_RELEASE_DETAIL,
    ReleaseError,
    _aggregate_findings,
    _audit_chunk_message,
    _audit_chunk_tokens,
    _audit_diff_fits,
    _audit_observation,
    _parse_audit,
    _publish_dirty_paths,
    _render_release_record,
    _route_findings,
    _slice_lines,
    _split_audit_diff,
    _write_audit_coverage,
    _task_revision,
    _audit_exclude,
    ReleaseConflict,
    attach_blocked_release,
    audit_release,
    discover_base,
    eligible_pending_task,
    finalize_release,
    list_releases,
    load_release,
    next_version,
    plan_release,
    process_releases,
    release_task_ids,
    release_tasks,
    sync_release_tasks,
    resume_release,
    save_release,
    stop_release,
)
from forgel.tasks import create_task, get_task, update_task
from forgel.tokens import count_tokens

REPO_ROOT = Path(__file__).resolve().parents[1]

PASS_AUDIT = json.dumps(
    {
        "verdict": "pass",
        "summary": "The change set is coherent and tested.",
        "findings": [],
    }
)
FAIL_AUDIT = json.dumps(
    {
        "verdict": "fail",
        "summary": "The widget has no test.",
        "findings": [
            {
                "kind": "requirement_gap",
                "severity": "critical",
                "repo_id": "web",
                "issue": "The widget has no test",
                "suggestion": "Add a test that renders the widget",
                "action": "new_task",
                "task": {
                    "title": "Prove the widget renders",
                    "request": "The widget renders the saved value.",
                    "acceptance": ["The rendered widget shows the value."],
                    "repo_id": "web",
                },
            }
        ],
    }
)
RESPEC_SPEC = {
    "problem": "The work is missing.",
    "outcome": "The work is done.",
    "scope": ["the work"],
    "non_goals": [],
    "requirements": ["The work is done."],
    "acceptance": ["The work works."],
    "constraints": [],
    "assumptions": [],
    "risks": [],
    "goals": ["The work exists."],
    "user_decisions": [],
    "user_stories": [],
    "open_questions": [],
    "related_documents": [],
    "revision_history": ["1.0.0 — initial"],
    "external_dependencies": [],
}
MINOR_AUDIT = json.dumps(
    {
        "verdict": "fail",
        "summary": "Only style issues remain.",
        "findings": [
            {
                "severity": "minor",
                "repo_id": "web",
                "issue": "The widget import is unused",
                "suggestion": "Remove the unused import",
            }
        ],
    }
)
GATE_AGREE = json.dumps(
    {
        "decision": "agree",
        "reason": "The audit result is correct.",
        "errors": [],
    }
)
GATE_RETURN = json.dumps(
    {
        "decision": "return",
        "reason": "The audit result is incorrect.",
        "errors": ["The finding is outside the bounded scope."],
    }
)


class _BrokenClient:
    """A model client whose transport fails, for the resume test."""

    def complete(self, messages, model=None):  # noqa: ANN001
        raise ModelError("model unavailable")


class _GateToolClient:
    """A tool-capable client for the native auditor and the verdict gate."""

    supports_tools = True
    answers_local = True

    def __init__(
        self,
        audit_replies: list[ModelReply],
        gate_replies: list[ModelReply],
        reviewer_responses: list[str] | None = None,
        reviewer_replies: list[ModelReply] | None = None,
    ) -> None:
        self.audit_replies = list(audit_replies)
        self.gate_replies = list(gate_replies)
        self.reviewer_responses = list(reviewer_responses or [])
        self.reviewer_replies = list(reviewer_replies or [])
        self.audit_requests: list[list] = []
        self.audit_tools: list[list] = []
        self.gate_requests: list[tuple[list, list]] = []
        self.reviewer_requests: list[list] = []
        self.reviewer_tools: list[list] = []
        self.last_usage: dict | None = None

    def complete(self, messages, model=None):  # noqa: ANN001
        self.reviewer_requests.append(list(messages))
        if not self.reviewer_responses:
            raise AssertionError("no reviewer response left")
        return self.reviewer_responses.pop(0)

    def complete_with_tools(
        self, messages, tools, model=None
    ):  # noqa: ANN001
        system = str(messages[0].content) if messages else ""
        names = [
            str(tool.get("function", {}).get("name") or "")
            for tool in tools
        ]
        if "report_findings" in names:
            self.reviewer_requests.append(list(messages))
            self.reviewer_tools.append(list(tools))
            if not self.reviewer_replies:
                raise AssertionError("no reviewer reply left")
            return self.reviewer_replies.pop(0)
        if system == AUDIT_PROMPT:
            self.audit_requests.append(list(messages))
            self.audit_tools.append(list(tools))
            if not self.audit_replies:
                raise AssertionError("no audit reply left")
            return self.audit_replies.pop(0)
        if system == AUDIT_VERDICT_GATE_PROMPT:
            self.gate_requests.append((list(messages), list(tools)))
            if not self.gate_replies:
                raise AssertionError("no gate reply left")
            return self.gate_replies.pop(0)
        raise AssertionError("unexpected system prompt")


def _submit_reply(call_id: str, payload: str) -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(ToolCall(call_id, "submit_audit", payload),),
    )


def _gate_agree_reply(call_id: str = "gate-agree") -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                "agree",
                json.dumps({"reason": "The audit result is correct."}),
            ),
        ),
    )


def _run(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True,
    )


class FakeGithub(GithubProvider):
    def parse(self, url: str):  # noqa: ANN201 - test double
        return SimpleNamespace(slug="owner/repo")

    def release(self, *args, **kwargs):  # noqa: ANN002, ANN003
        tag = args[2]
        return {
            "html_url": f"https://github.com/owner/repo/releases/tag/{tag}"
        }


class RejectingGithub(FakeGithub):
    def release(self, *args, **kwargs):  # noqa: ANN002, ANN003
        raise GithubAPIError(403, "Resource not accessible by integration")


class FakeAuth:
    def __init__(self, home: Path) -> None:
        self.home = home

    def resolve(self, mode: str = "auto"):  # noqa: ANN201
        return SimpleNamespace(token="ghp_test")


class MissingAuth:
    def __init__(self, home: Path) -> None:
        self.home = home

    def resolve(self, mode: str = "auto"):  # noqa: ANN201
        raise GithubCredentialMissingError()


class ControlFinalizerClient(ScriptedModelClient):
    """Commit every candidate the release control finalizer is asked about."""

    def complete(self, messages, model=None):  # noqa: ANN001
        system = str(messages[0].content) if messages else ""
        user = str(messages[-1].content) if messages else ""
        if (
            "You are the completion step" in system
            and "including project control records" in system
        ):
            paths: list[str] = []
            marker = "Uncommitted product files:\n"
            block = user.split(marker, 1)[1] if marker in user else ""
            for line in block.splitlines():
                if not line.startswith("- "):
                    if line.strip():
                        break
                    continue
                value = line[2:].strip()
                if value == "none":
                    continue
                if value.endswith(" (tracked)"):
                    value = value[: -len(" (tracked)")]
                elif value.endswith(" (untracked)"):
                    value = value[: -len(" (untracked)")]
                paths.append(value)
            self.requests.append(list(messages))
            return json.dumps(
                {"commit": paths, "revert": [], "ignore": []}
            )
        return super().complete(messages, model=model)


class ReleaseTrainTest(unittest.TestCase):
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
        project_id = create_project(
            self.settings,
            self.ledger,
            "release-train",
            "A two-repository project.",
            mode="brownfield",
        )
        self.project = self.ledger.get_project(project_id)
        assert self.project is not None
        self.layout = ProjectLayout.detect(self.project["workspace"])
        self.remotes: dict[str, Path] = {}
        for repo_id in ("api", "web"):
            bare = self.home / f"{repo_id}.git"
            _run(self.home, "init", "--bare", "-q", str(bare))
            _run(bare, "symbolic-ref", "HEAD", "refs/heads/main")
            self.remotes[repo_id] = bare
        set_entries(
            self.layout,
            [
                {
                    "id": "api",
                    "role": "application",
                    "provider": "local",
                    "url": str(self.remotes["api"]),
                    "depends_on": [],
                },
                {
                    "id": "web",
                    "role": "frontend",
                    "provider": "local",
                    "url": str(self.remotes["web"]),
                    "depends_on": ["api"],
                },
            ],
        )
        write_program(self.layout, "release-train", "")
        for repo_id in ("api", "web"):
            repo = self.layout.repo_path(repo_id)
            _run(self.home, "clone", "-q", str(self.remotes[repo_id]), str(repo))
            write_text(repo / "README.md", f"{repo_id}\n")
            _run(repo, "add", "-A")
            _run(
                repo,
                "-c",
                "user.name=T",
                "-c",
                "user.email=t@example.com",
                "commit",
                "-q",
                "-m",
                "initial",
            )
            _run(repo, "push", "origin", "main")
        web = self.layout.repo_path("web")
        write_text(
            web / "CHANGELOG.md",
            "# Changelog\n\n## [1.8.5] - 2026-11-01\n\n### Fixed\n\n- one\n",
        )
        _run(web, "add", "CHANGELOG.md")
        _run(
            web,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "changelog",
        )
        _run(web, "tag", "-a", "v1.8.5", "-m", "v1.8.5")
        _run(web, "push", "origin", "main", "--tags")

    def _release(
        self,
        repo_id: str = "web",
        release_class: str = "minor",
        release_id: str = "20261120120000_widget",
        title: str = "Add a widget",
    ) -> tuple[dict, dict]:
        task = create_task(
            self.layout,
            title,
            ["Add a widget"],
            ["The widget is rendered"],
            repo_id=repo_id,
            release_id=release_id,
            release_class=release_class,
            summary="Adds a widget to the page",
        )
        repo = self.layout.repo_path(repo_id)
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        update_task(
            self.layout,
            str(task["id"]),
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-20T00:00:00+00:00",
                    "notes": "",
                },
                "files_changed": [],
                "git": {"base": sha, "head": sha},
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        release = plan_release(
            self.layout,
            self.project,
            release_id,
            title=title,
            request=title,
            release_class=release_class,
            task_items=[stored],
            ledger=self.ledger,
            settings=self.settings,
        )
        return release, stored

    def _audit_with_results(
        self,
        release: dict,
        task: dict,
        client,
        units: tuple[str, list] = ("", []),
        e2e: tuple[str, list] = ("", []),
    ) -> bool:
        with patch(
            "forgel.release_train._run_program_units",
            return_value=units,
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=e2e,
        ):
            return audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

    def _audited(self, release: dict, **audit: object) -> dict:
        """Record an audit verdict that covers this release's change set."""

        items = release_tasks(self.layout, str(release["id"]))
        record: dict = {
            "verdict": "pass",
            "summary": "The change set is coherent and tested.",
            "findings": [],
            "task_ids": [str(task["id"]) for task in items],
            "revisions": {
                str(task["id"]): _task_revision(task) for task in items
            },
            "verdict_gate": {
                "decision": "agree",
                "reason": "The audit result is correct.",
                "errors": [],
                "at": "2026-11-20T00:00:00+00:00",
            },
        }
        record.update(audit)
        release["audit"] = record
        save_release(self.layout, release)
        return release

    def _tags(self, repo_id: str = "web") -> str:
        return _run(self.remotes[repo_id], "tag", "--list").stdout

    def test_version_rules(self) -> None:
        self.assertEqual(next_version(None, "minor"), INITIAL_VERSION)
        self.assertEqual(next_version(None, "patch"), INITIAL_VERSION)
        self.assertEqual(next_version("0.1.0", "patch"), "0.1.1")
        self.assertEqual(next_version("0.1.0", "minor"), "0.2.0")
        self.assertEqual(next_version("1.8.5", "minor"), "1.9.0")
        self.assertEqual(next_version("1.8.5", "patch"), "1.8.6")
        self.assertEqual(next_version("0.5.0", "major"), "1.0.0")
        self.assertEqual(next_version("1.8.5", "major"), "2.0.0")

    def test_a_tagged_release_resumes_its_missing_provider_release(
        self,
    ) -> None:
        release_id = "20260101000000_tagged"
        save_release(
            self.layout,
            {
                "id": release_id,
                "title": "A tagged release",
                "status": "tagged",
                "repos": {
                    "main": {
                        "version": "0.2.0",
                        "status": "tagged",
                        "tag": "v0.2.0",
                        "release": "",
                    }
                },
                "tasks": [],
                "provider_retry_at": "2099-01-01T00:00:00+00:00",
            },
        )
        self.assertIsNotNone(next_retry_wait(self.ledger))
        resumed = resume_release(self.layout, release_id)
        self.assertEqual(resumed["status"], "tagged")
        self.assertEqual(resumed["provider_retry_at"], "")
        self.assertIsNone(next_retry_wait(self.ledger))

        save_release(
            self.layout,
            {
                **resumed,
                "repos": {
                    "main": {
                        **resumed["repos"]["main"],
                        "status": "released",
                        "release": "https://example.test/release",
                    }
                },
            },
        )
        with self.assertRaises(ValueError):
            resume_release(self.layout, release_id)

    def test_the_audit_refreshes_the_coverage_matrix(self) -> None:
        parsed = _parse_audit(
            json.dumps(
                {
                    "verdict": "pass",
                    "summary": "ok",
                    "coverage": [
                        {
                            "requirement": "Installability",
                            "tasks": [0],
                            "acceptance": ["The copy runs"],
                            "evidence": "install test",
                        }
                    ],
                    "findings": [],
                }
            )
        )
        self.assertEqual(
            parsed["coverage"][0]["requirement"], "Installability"
        )
        _write_audit_coverage(
            self.layout,
            {"id": "audit-coverage"},
            {
                "rounds": 2,
                "at": "2026-12-02T00:00:00+00:00",
                "coverage": parsed["coverage"],
            },
        )
        text = self.layout.artifact(
            "docs/program/releases/audit-coverage/coverage.md"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "| Installability | 0 | The copy runs | install test |",
            text,
        )

    def test_each_replan_records_its_own_release_plan_event(self) -> None:
        release_id = "20261120120000_widget"
        task = create_task(
            self.layout,
            "Add a widget",
            ["Add a widget"],
            ["The widget is rendered"],
            repo_id="web",
            release_id=release_id,
            release_class="minor",
            summary="Adds a widget to the page",
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        for plan_id in ("plan-1", "plan-2"):
            plan_release(
                self.layout,
                self.project,
                release_id,
                title="Add a widget",
                request="Add a widget",
                release_class="minor",
                task_items=[stored],
                plan_id=plan_id,
                ledger=self.ledger,
                settings=self.settings,
            )
        rows = [
            event
            for event in self.ledger.events(str(self.project["id"]))
            if event["stage"] == "release_plan"
        ]
        self.assertEqual(len(rows), 2)
        self.assertIn("plan-1", rows[0]["idempotency_key"])
        self.assertIn("plan-2", rows[1]["idempotency_key"])

    def test_release_task_ids_derive_the_current_plan(self) -> None:
        release_id = "20261120120000_widget"
        plan_id = "20261201000000_plan"
        first = create_task(
            self.layout,
            "First",
            ["A"],
            ["B"],
            repo_id="web",
            release_id=release_id,
            plan_id=plan_id,
            order=1,
        )
        second = create_task(
            self.layout,
            "Second",
            ["A"],
            ["B"],
            repo_id="web",
            release_id=release_id,
            plan_id=plan_id,
            order=2,
        )
        ghost = create_task(
            self.layout,
            "Abandoned plan",
            ["A"],
            ["B"],
            repo_id="web",
            release_id=release_id,
            plan_id="20261130000000_old",
            task_id="20260101000000_ghost",
            order=9,
        )
        update_task(self.layout, str(ghost["id"]), status="blocked")
        listed = create_task(
            self.layout,
            "Listed superseded",
            ["A"],
            ["B"],
            repo_id="web",
            release_id=release_id,
            plan_id=plan_id,
            task_id="20260101000001_listed",
            order=0,
        )
        reworked = create_task(
            self.layout,
            "Result superseded",
            ["A"],
            ["B"],
            repo_id="web",
            release_id=release_id,
            plan_id=plan_id,
            task_id="20260101000002_reworked",
            order=0,
        )
        update_task(
            self.layout,
            str(reworked["id"]),
            status="cancelled",
            result={"superseded_by": "release_replan"},
        )
        release = {
            "id": release_id,
            "title": "A release",
            "status": "planned",
            "plan_id": plan_id,
            "repos": {},
            "tasks": [],
            "superseded_tasks": [str(listed["id"])],
        }
        self.assertEqual(
            release_task_ids(self.layout, release),
            [str(first["id"]), str(second["id"])],
        )
        sync_release_tasks(self.layout, release)
        self.assertEqual(
            release["tasks"], [str(first["id"]), str(second["id"])]
        )
        stored = get_task(self.layout, str(ghost["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "cancelled")
        self.assertEqual(
            (stored.get("result") or {}).get("superseded_by"),
            "release_replan",
        )
        self.assertIn(
            str(ghost["id"]), release["superseded_tasks"]
        )

    def test_a_published_version_never_moves(self) -> None:
        release, _task = self._release()
        repo = self.layout.repo_path("web")
        published = _run(repo, "rev-parse", "HEAD").stdout.strip()
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "tag",
            "-a",
            "v1.9.0",
            "-m",
            "v1.9.0",
            published,
        )
        before = _run(repo, "rev-parse", "v1.9.0").stdout.strip()

        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        self.assertIn(f"released:{release['id']}", actions)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["repos"]["web"]["version"], "1.10.0")
        self.assertEqual(
            _run(repo, "rev-parse", "v1.9.0").stdout.strip(), before
        )
        self.assertIn(
            "v1.10.0", _run(repo, "tag", "--list").stdout
        )

    def test_base_version_comes_from_tags_or_changelog(self) -> None:
        api_base, _ = discover_base(self.layout.repo_path("api"))
        web_base, source = discover_base(self.layout.repo_path("web"))
        self.assertIsNone(api_base)
        self.assertEqual(web_base, "1.8.5")
        self.assertIn("1.8.5", source)

    def test_a_passing_audit_publishes_one_version_per_repository(self) -> None:
        release, _task = self._release()

        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        self.assertIn(f"released:{release['id']}", actions)
        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "tagged")
        self.assertEqual(stored["repos"]["web"]["version"], "1.9.0")
        tags = _run(self.remotes["web"], "tag", "--list").stdout
        self.assertIn("v1.9.0", tags)
        changelog = (
            self.layout.repo_path("web") / "CHANGELOG.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## [1.9.0]", changelog)
        self.assertIn("Add a widget", changelog)
        self.assertIn("## [1.8.5]", changelog)
        release_record = self.layout.artifact(
            f"docs/program/releases/{release['id']}/release.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## Release audit", release_record)
        self.assertIn("- Verdict: pass", release_record)
        self.assertIn("- Gate decision: agree", release_record)
        self.assertIn("## Final versioning", release_record)
        plan = (
            self.layout.repo_path("web")
            / "releases"
            / "1.9.0"
            / "plan.md"
        )
        self.assertTrue(plan.exists())
        audit = (
            self.layout.artifact(
                f"docs/program/releases/{release['id']}/audit.md"
            )
        )
        self.assertTrue(audit.exists())
        self.assertIn("pass", audit.read_text(encoding="utf-8"))

    def test_finalization_decides_uncommitted_files(self) -> None:
        release, _task = self._release()
        repo = self.layout.repo_path("web")
        write_text(repo / "product.py", "value = 1\n")
        self._audited(release)
        decision = json.dumps(
            {
                "commit": ["product.py"],
                "revert": [],
                "ignore": [],
                "escalate": [],
            }
        )
        finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            client=ScriptedModelClient([decision]),
            ledger=self.ledger,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertNotEqual(
            stored["repos"]["web"]["status"], "failed"
        )
        self.assertEqual(
            _run(
                repo, "status", "--porcelain", "--", "product.py"
            ).stdout.strip(),
            "",
        )

    def test_finalization_discards_task_transcripts(self) -> None:
        release, task = self._release()
        self._audited(release)
        path = transcripts.transcript_path(
            self.layout, str(task["id"])
        )
        write_text(path, '{"step": 1, "action": "read_file"}\n')
        stored = finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            client=ControlFinalizerClient([]),
            ledger=self.ledger,
        )
        self.assertIn(stored["status"], {"tagged", "released"})
        self.assertFalse(path.exists())

    def _control_remote(self) -> tuple[Path, Path]:
        control = self.layout.control
        _run(control, "init", "-q", "-b", "main")
        _run(control, "add", "-A")
        _run(
            control,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "control",
        )
        remote = self.home / "control.git"
        _run(self.home, "init", "--bare", "-q", "-b", "main", str(remote))
        _run(control, "remote", "add", "origin", str(remote))
        _run(control, "push", "-q", "origin", "main")
        return control, remote

    def test_publication_replaces_internal_versions_before_publishing(
        self,
    ) -> None:
        repo = self.layout.repo_path("api")
        write_text(
            repo / "pyproject.toml",
            '[project]\nname = "api"\nversion = "0.1.0-alpha.1"\n',
        )
        _run(repo, "add", "-A")
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "internal version",
        )
        _run(repo, "push", "origin", "main")
        release, _task = self._release(repo_id="api")
        self._audited(release)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "replacements": [
                            {
                                "repo": "api",
                                "path": "pyproject.toml",
                                "from": "0.1.0-alpha.1",
                                "to": "0.1.0",
                            }
                        ]
                    }
                )
            ]
        )

        stored = finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            client=client,
            ledger=self.ledger,
        )

        self.assertEqual(stored["repos"]["api"]["status"], "tagged")
        self.assertTrue(stored.get("versions_finalized"))
        text = (repo / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('version = "0.1.0"', text)
        self.assertNotIn("alpha", text)
        self.assertIn(
            "v0.1.0", _run(self.remotes["api"], "tag", "--list").stdout
        )

    def test_publication_is_refused_while_an_internal_version_remains(
        self,
    ) -> None:
        repo = self.layout.repo_path("api")
        write_text(
            repo / "pyproject.toml",
            '[project]\nname = "api"\nversion = "0.1.0-alpha.1"\n',
        )
        _run(repo, "add", "-A")
        _run(
            repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "internal version",
        )
        _run(repo, "push", "origin", "main")
        release, _task = self._release(repo_id="api")
        self._audited(release)
        release["versions_finalized"] = True

        stored = finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            ledger=self.ledger,
        )

        self.assertNotIn(stored["status"], {"tagged", "released"})
        self.assertIn("internal pre-release versions remain", stored["detail"])
        self.assertNotIn(
            "v0.1.0", _run(self.remotes["api"], "tag", "--list").stdout
        )
        self.assertIn(
            "0.1.0-alpha.1",
            (repo / "pyproject.toml").read_text(encoding="utf-8"),
        )

    def test_publication_finishes_with_a_clean_pushed_control_repository(
        self,
    ) -> None:
        release, _task = self._release()
        self._audited(release)
        control, remote = self._control_remote()
        record = f"docs/program/releases/{release['id']}/release.json"

        stored = finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            client=ControlFinalizerClient([]),
            ledger=self.ledger,
        )

        self.assertEqual(stored["status"], "tagged", stored.get("detail"))
        self.assertEqual(stored.get("detail"), "")
        self.assertEqual(stored.get("next_at"), "")
        self.assertEqual(stored.get("control_push"), {})
        self.assertEqual(
            _run(control, "status", "--porcelain").stdout.strip(), ""
        )
        self.assertEqual(
            _run(control, "rev-parse", "HEAD").stdout.strip(),
            _run(remote, "rev-parse", "refs/heads/main").stdout.strip(),
        )
        published = json.loads(
            _run(remote, "show", f"main:{record}").stdout
        )
        self.assertEqual(published.get("status"), "tagged")
        self.assertTrue(published.get("versions_finalized"))

    def test_a_failed_control_push_does_not_report_publication(
        self,
    ) -> None:
        release, _task = self._release()
        self._audited(release)
        control, remote = self._control_remote()
        hook = remote / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)

        stored = finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            client=ControlFinalizerClient([]),
            ledger=self.ledger,
        )

        self.assertNotIn(stored["status"], {"tagged", "released"})
        self.assertTrue(stored.get("detail"))
        self.assertTrue(stored.get("next_at"))
        push_record = dict(stored.get("control_push") or {})
        self.assertEqual(push_record.get("status"), "failed")
        self.assertTrue(push_record.get("detail"))
        self.assertTrue(push_record.get("next_at"))
        self.assertNotEqual(
            _run(control, "rev-parse", "HEAD").stdout.strip(),
            _run(remote, "rev-parse", "refs/heads/main").stdout.strip(),
        )
        hook.unlink()
        retried = finalize_release(
            self.settings,
            self.layout,
            self.project,
            load_release(self.layout, str(release["id"])) or stored,
            log=lambda _m: None,
            client=ControlFinalizerClient([]),
            ledger=self.ledger,
        )
        self.assertEqual(retried["status"], "tagged", retried.get("detail"))
        self.assertEqual(retried.get("next_at"), "")
        self.assertEqual(
            _run(control, "status", "--porcelain").stdout.strip(), ""
        )
        self.assertEqual(
            _run(control, "rev-parse", "HEAD").stdout.strip(),
            _run(remote, "rev-parse", "refs/heads/main").stdout.strip(),
        )

    def test_the_control_push_retry_path_completes_or_records_incomplete(
        self,
    ) -> None:
        release, _task = self._release()
        self._audited(release)
        control, remote = self._control_remote()
        finalize_release(
            self.settings,
            self.layout,
            self.project,
            release,
            log=lambda _m: None,
            client=ControlFinalizerClient([]),
            ledger=self.ledger,
        )
        record = f"docs/program/releases/{release['id']}/release.json"
        stored = load_release(self.layout, str(release["id"])) or release
        stored["control_push"] = {"status": "failed", "next_at": ""}
        stored["provider_retry_at"] = "2099-01-01T00:00:00+00:00"
        save_release(self.layout, stored)
        hook = remote / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )

        failed = load_release(self.layout, str(release["id"])) or {}
        self.assertNotIn(failed.get("status"), {"tagged", "released"})
        self.assertTrue(failed.get("detail"))
        self.assertTrue(failed.get("next_at"))
        self.assertEqual(
            (failed.get("control_push") or {}).get("status"), "failed"
        )
        self.assertTrue((failed.get("control_push") or {}).get("next_at"))
        self.assertNotEqual(
            _run(control, "rev-parse", "HEAD").stdout.strip(),
            _run(remote, "rev-parse", "refs/heads/main").stdout.strip(),
        )

        hook.unlink()
        failed["status"] = "tagged"
        failed["detail"] = ""
        failed["next_at"] = ""
        failed["control_push"] = {"status": "failed", "next_at": ""}
        failed["provider_retry_at"] = "2099-01-01T00:00:00+00:00"
        save_release(self.layout, failed)
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )

        retried = load_release(self.layout, str(release["id"])) or {}
        self.assertEqual(retried.get("status"), "tagged")
        self.assertEqual(retried.get("control_push"), {})
        self.assertEqual(
            _run(control, "status", "--porcelain").stdout.strip(), ""
        )
        self.assertEqual(
            _run(control, "rev-parse", "HEAD").stdout.strip(),
            _run(remote, "rev-parse", "refs/heads/main").stdout.strip(),
        )
        published = json.loads(
            _run(remote, "show", f"main:{record}").stdout
        )
        self.assertEqual(published.get("status"), "tagged")

    def test_a_failed_audit_without_blocking_findings_publishes(self) -> None:
        release, _task = self._release()

        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([MINOR_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        self.assertIn(f"released:{release['id']}", actions)
        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "tagged")
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(len(audit.get("findings") or []), 1)

    def test_publication_without_an_audit_verdict_is_refused(self) -> None:
        release, _task = self._release()
        before = dict(release)

        with self.assertRaises(ValueError) as raised:
            finalize_release(
                self.settings,
                self.layout,
                self.project,
                release,
                log=lambda _m: None,
            )

        self.assertIn("release audit", str(raised.exception))
        self.assertIn("no verdict", str(raised.exception))
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], before["status"])
        self.assertNotIn("v1.9.0", self._tags())

    def test_the_release_operation_refuses_publication_without_an_audit(
        self,
    ) -> None:
        from forgel import runtime_ops

        release, _task = self._release()

        with self.assertRaises(ValueError) as raised:
            runtime_ops.run_operation(
                self.settings,
                self.ledger,
                self.project,
                "release_finalize",
                {"release_id": str(release["id"])},
                None,
                lambda _m: None,
            )

        self.assertIn("release audit", str(raised.exception))
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertNotIn(stored["status"], {"tagged", "released"})
        self.assertNotIn("v1.9.0", self._tags())

    def test_an_audit_without_a_completed_verdict_is_refused(self) -> None:
        release, _task = self._release()
        for verdict in ("error", "skipped", ""):
            with self.subTest(verdict=verdict):
                self._audited(release, verdict=verdict)
                with self.assertRaises(ValueError) as raised:
                    finalize_release(
                        self.settings,
                        self.layout,
                        self.project,
                        release,
                        log=lambda _m: None,
                    )
                self.assertIn("release audit", str(raised.exception))
        self.assertNotIn("v1.9.0", self._tags())

    def test_an_audit_for_another_change_set_is_refused(self) -> None:
        release, task = self._release()
        self._audited(release, task_ids=["another-task"])

        with self.assertRaises(ValueError) as raised:
            finalize_release(
                self.settings,
                self.layout,
                self.project,
                release,
                log=lambda _m: None,
            )
        self.assertIn("another change set", str(raised.exception))

        # The same verdict stops covering the change set once the work moves.
        self._audited(release)
        stored_task = get_task(self.layout, str(task["id"]))
        assert stored_task is not None
        update_task(
            self.layout,
            str(task["id"]),
            result={**dict(stored_task.get("result") or {}), "attempts": 2},
        )
        with self.assertRaises(ValueError) as raised:
            finalize_release(
                self.settings,
                self.layout,
                self.project,
                release,
                log=lambda _m: None,
            )
        self.assertIn("another change set", str(raised.exception))
        self.assertNotIn("v1.9.0", self._tags())

    def test_a_blocking_finding_publishes_nothing(self) -> None:
        release, _task = self._release()
        self._audited(
            release,
            verdict="fail",
            findings=[
                {
                    "severity": "major",
                    "repo_id": "web",
                    "issue": "The widget has no test",
                }
            ],
        )

        with self.assertRaises(ValueError) as raised:
            finalize_release(
                self.settings,
                self.layout,
                self.project,
                release,
                log=lambda _m: None,
            )

        self.assertIn("returns to work", str(raised.exception))
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertNotIn(stored["status"], {"tagged", "released"})
        self.assertNotIn("v1.9.0", self._tags())

    def test_a_conflicting_tag_is_moved_to_the_current_release_commit(
        self,
    ) -> None:
        first, _task = self._release()
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )
        repo = self.layout.repo_path("web")
        published = _run(
            repo, "rev-parse", "v1.9.0^{commit}"
        ).stdout.strip()
        remote_published = _run(
            self.remotes["web"], "rev-parse", "v1.9.0^{commit}"
        ).stdout.strip()
        self.assertEqual(remote_published, published)

        again, _other_task = self._release(
            release_class="patch",
            release_id="20261120120001_widget_again",
            title="Fix the widget",
        )
        again["repos"]["web"]["version"] = "1.9.0"
        self._audited(again)

        finalize_release(
            self.settings,
            self.layout,
            self.project,
            again,
            log=lambda _m: None,
        )

        moved = load_release(self.layout, str(again["id"]))
        assert moved is not None
        self.assertIn(
            moved["repos"]["web"]["status"], {"tagged", "released"}
        )
        new_sha = _run(
            repo, "rev-parse", "v1.9.0^{commit}"
        ).stdout.strip()
        self.assertNotEqual(new_sha, published)
        self.assertEqual(new_sha, moved["repos"]["web"]["sha"])
        self.assertEqual(
            _run(
                self.remotes["web"],
                "rev-parse",
                "v1.9.0^{commit}",
            ).stdout.strip(),
            new_sha,
        )
        kept = load_release(self.layout, str(first["id"]))
        assert kept is not None
        self.assertEqual(kept["repos"]["web"]["version"], "1.9.0")
        self.assertEqual(_run(repo, "status", "--porcelain").stdout.strip(), "")

    def test_the_reported_outcome_states_the_version_and_publication_state(
        self,
    ) -> None:
        release, _task = self._release()
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        repo_report = stored["repos"]["web"]
        reported = _release_fallback("en", stored)

        self.assertEqual(repo_report["version"], "1.9.0")
        self.assertIn(repo_report["version"], reported)
        self.assertIn(repo_report["status"], reported)
        self.assertIn("v1.9.0", self._tags())

        unpublished, _other = self._release(
            release_id="20261120120002_widget_later",
            title="A later change",
        )
        waiting = load_release(self.layout, str(unpublished["id"]))
        assert waiting is not None
        text = _release_fallback("en", waiting)
        self.assertNotIn("released", text)
        self.assertIn("pending", text)

    def test_a_cancelled_task_does_not_block_the_release(self) -> None:
        release, _task = self._release()
        cancelled = create_task(
            self.layout,
            "Drop the banner",
            ["Drop the banner"],
            ["The banner is gone"],
            repo_id="web",
            release_id=str(release["id"]),
        )
        update_task(
            self.layout,
            cancelled["id"],
            status="cancelled",
            result={"summary": "cancelled by the user"},
        )

        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        self.assertIn(f"released:{release['id']}", actions)
        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "tagged")

    def test_a_release_with_only_cancelled_tasks_is_cancelled(self) -> None:
        release, task = self._release()
        update_task(self.layout, task["id"], status="cancelled")

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "cancelled")

    def test_a_request_across_two_repositories_releases_both(self) -> None:
        api_task = create_task(
            self.layout,
            "Expose the widget API",
            ["Add the endpoint"],
            ["The endpoint answers"],
            repo_id="api",
            release_id="20261120120000_widget",
            release_class="minor",
            summary="Adds the endpoint",
        )
        web_task = create_task(
            self.layout,
            "Render the widget",
            ["Render the widget"],
            ["The widget is rendered"],
            repo_id="web",
            release_id="20261120120000_widget",
            release_class="minor",
            summary="Renders the widget",
        )
        for task in (api_task, web_task):
            repo = self.layout.repo_path(str(task["repo_id"]))
            sha = subprocess.run(
                ["git", "rev-parse", "HEAD"],
                cwd=repo,
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
            update_task(
                self.layout,
                str(task["id"]),
                status="done",
                result={
                    "acceptance": {
                        "status": "accepted",
                        "actor": "auto",
                        "at": "2026-11-20T00:00:00+00:00",
                        "notes": "",
                    },
                    "files_changed": [],
                    "git": {"base": sha, "head": sha},
                    "qa": {"status": "pass"},
                    "review": {"status": "pass"},
                },
            )
        items = [
            get_task(self.layout, str(task["id"])) for task in (api_task, web_task)
        ]
        release = plan_release(
            self.layout,
            self.project,
            "20261120120000_widget",
            title="Widget across the stack",
            request="Widget across the stack",
            release_class="minor",
            task_items=[item for item in items if item],
            ledger=self.ledger,
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["repos"]["api"]["version"], "0.1.0")
        self.assertEqual(stored["repos"]["web"]["version"], "1.9.0")
        self.assertEqual(stored["repos"]["api"]["status"], "tagged")
        self.assertEqual(stored["repos"]["web"]["status"], "tagged")
        self.assertIn(
            "v0.1.0",
            _run(self.remotes["api"], "tag", "--list").stdout,
        )
        self.assertIn(
            "v1.9.0",
            _run(self.remotes["web"], "tag", "--list").stdout,
        )

    def test_a_github_release_is_created_when_a_provider_is_available(self) -> None:
        release, _task = self._release()

        with patch(
            "forgel.release_train.get_provider",
            return_value=FakeGithub(),
        ), patch("forgel.release_train.GithubAuth", FakeAuth):
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
                log=lambda _m: None,
            )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "released")
        self.assertEqual(
            stored["repos"]["web"]["release"],
            "https://github.com/owner/repo/releases/tag/v1.9.0",
        )

    def test_a_github_release_without_a_credential_fails_clearly(
        self,
    ) -> None:
        release, _task = self._release()
        self._audited(release)

        def unexpected_request(*_args, **_kwargs):
            raise AssertionError(
                "the test reached the GitHub API without a credential"
            )

        with patch(
            "forgel.release_train.get_provider", return_value=FakeGithub()
        ), patch("forgel.release_train.GithubAuth", MissingAuth), patch(
            "urllib.request.urlopen", side_effect=unexpected_request
        ):
            stored = finalize_release(
                self.settings,
                self.layout,
                self.project,
                release,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertEqual(stored["status"], "failed")
        self.assertEqual(stored["repos"]["web"]["status"], "failed")
        detail = stored["repos"]["web"]["detail"]
        self.assertIn("missing or not configured", detail)
        self.assertIn("FORGEL_GITHUB_TOKEN", detail)
        self.assertNotIn("v1.9.0", self._tags())

    def test_a_rejected_credential_keeps_its_own_explanation(self) -> None:
        release, _task = self._release()
        self._audited(release)
        with patch(
            "forgel.release_train.get_provider",
            return_value=RejectingGithub(),
        ), patch("forgel.release_train.GithubAuth", FakeAuth):
            stored = finalize_release(
                self.settings,
                self.layout,
                self.project,
                release,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertEqual(stored["status"], "tagged")
        detail = stored["repos"]["web"]["detail"]
        self.assertIn("Resource not accessible by integration", detail)
        self.assertNotIn("missing or not configured", detail)
        self.assertNotIn("FORGEL_GITHUB_TOKEN", detail)

    def test_the_daemon_publishes_a_ready_release(self) -> None:
        release, _task = self._release()

        processed = run_once(
            self.settings,
            self.ledger,
            client=ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        self.assertIn(self.project["id"], processed)
        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["id"], release["id"])
        self.assertEqual(stored["status"], "tagged")
        self.assertIn(
            "v1.9.0",
            _run(self.remotes["web"], "tag", "--list").stdout,
        )

    def test_an_unreleased_changelog_version_is_used(self) -> None:
        web = self.layout.repo_path("web")
        text = (web / "CHANGELOG.md").read_text(encoding="utf-8")
        write_text(
            web / "CHANGELOG.md",
            text.replace(
                "## [1.8.5]",
                "## [2.4.0] - Unreleased\n\n### Added\n\n- next\n\n## [1.8.5]",
            ),
        )
        _run(web, "add", "CHANGELOG.md")
        _run(
            web,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "next version",
        )
        release, _task = self._release(release_class="patch")

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["repos"]["web"]["version"], "2.4.0")
        self.assertEqual(stored["repos"]["web"]["base_version"], "1.8.5")
        text = (web / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## [2.4.0] - ", text)
        self.assertNotIn("Unreleased", text)
        self.assertIn("- next", text)
        self.assertIn("Add a widget", text)

    def test_a_blocked_release_blocks_only_its_repository(self) -> None:
        blocked_release, blocked_task = self._release(
            repo_id="web",
            release_id="20261120120000_web",
            title="Blocked web change",
        )
        blocked_release["status"] = "blocked"
        save_release(self.layout, blocked_release)
        api_task = create_task(
            self.layout,
            "API change",
            ["Change the API"],
            ["The API changed"],
            repo_id="api",
            release_id="20261120130000_api",
            release_class="minor",
        )
        plan_release(
            self.layout,
            self.project,
            "20261120130000_api",
            title="API change",
            request="API change",
            release_class="minor",
            task_items=[api_task],
            ledger=self.ledger,
        )

        eligible = eligible_pending_task(self.layout)

        assert eligible is not None
        self.assertEqual(eligible["repo_id"], "api")
        self.assertNotEqual(eligible["id"], blocked_task["id"])

    def test_a_new_task_joins_a_blocked_release_for_the_same_repository(
        self,
    ) -> None:
        release, _task = self._release(
            repo_id="web",
            release_id="20261120120000_web",
            title="Blocked web change",
        )
        release["status"] = "blocked"
        save_release(self.layout, release)
        follow_up = create_task(
            self.layout,
            "Fix the audit finding",
            ["Fix it"],
            ["It is fixed"],
            repo_id="web",
            release_id="20261120130000_follow",
            release_class="patch",
        )

        attached = attach_blocked_release(
            self.layout, self.project, follow_up
        )

        self.assertEqual(attached, release["id"])
        stored = get_task(self.layout, str(follow_up["id"]))
        assert stored is not None
        self.assertEqual(stored["release_id"], release["id"])
        reopened = list_releases(self.layout)[0]
        self.assertEqual(reopened["status"], "running")
        self.assertIn(
            str(follow_up["id"]),
            [str(task["id"]) for task in release_tasks(self.layout, release["id"])],
        )

    def test_a_disjoint_release_publishes_while_another_waits(self) -> None:
        web_task = create_task(
            self.layout,
            "Pending web work",
            ["Do web work"],
            ["Web work is done"],
            repo_id="web",
            release_id="20261120120000_web",
            release_class="minor",
        )
        plan_release(
            self.layout,
            self.project,
            "20261120120000_web",
            title="Web work",
            request="Web work",
            release_class="minor",
            task_items=[web_task],
            ledger=self.ledger,
        )
        api_release, _api_task = self._release(
            repo_id="api",
            release_id="20261120130000_api",
            title="API work",
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        releases = {
            release["id"]: release for release in list_releases(self.layout)
        }
        self.assertEqual(releases["20261120120000_web"]["status"], "planned")
        self.assertIn(
            releases[api_release["id"]]["status"], {"tagged", "released"}
        )

    def test_a_release_updates_the_runtime_preset_manifest(self) -> None:
        api = self.layout.repo_path("api")
        write_text(
            api / "package.json",
            json.dumps({"name": "api", "version": "1.2.3"}) + "\n",
        )
        write_text(
            api / "README.md",
            "curl https://example/v1.2.3/install.sh | sh\n",
        )
        _run(api, "add", "package.json", "README.md")
        _run(
            api,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "package manifest",
        )
        _run(api, "push", "origin", "main")
        _run(api, "tag", "-a", "v1.2.3", "-m", "v1.2.3")
        _run(api, "push", "origin", "--tags")
        old_tag = _run(api, "rev-parse", "v1.2.3").stdout.strip()
        release, _task = self._release(
            repo_id="api",
            release_id="20261120140000_api",
            title="API change",
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["repos"]["api"]["preset"], "node")
        self.assertEqual(stored["repos"]["api"]["version"], "1.3.0")
        self.assertIn(
            '"version": "1.3.0"',
            (api / "package.json").read_text(encoding="utf-8"),
        )
        remote = _run(
            self.remotes["api"],
            "show",
            "main:package.json",
        ).stdout
        self.assertIn('"version": "1.3.0"', remote)
        self.assertEqual(
            _run(api, "rev-parse", "v1.2.3").stdout.strip(), old_tag
        )
        self.assertIn(
            "v1.3.0", (api / "README.md").read_text(encoding="utf-8")
        )
        self.assertEqual(release["id"], stored["id"])

    def _controller_settings(self) -> Settings:
        return Settings(
            home=self.settings.home,
            registry_path=self.settings.registry_path,
            templates_path=self.settings.templates_path,
            jurisdiction_path=self.settings.jurisdiction_path,
            qa_runtime="local",
        )

    def test_a_blocking_finding_queues_a_task(self) -> None:
        release, _task = self._release()
        client = ScriptedModelClient([FAIL_AUDIT, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "running")
        fix_tasks = [
            task
            for task in release_tasks(self.layout, str(release["id"]))
            if task.get("status") == "pending"
            and str(task.get("title") or "") == "Prove the widget renders"
        ]
        self.assertEqual(len(fix_tasks), 1)
        self.assertEqual(
            fix_tasks[0]["requirements"],
            ["The widget renders the saved value."],
        )
        prompts = " ".join(
            message.content
            for request in client.requests
            for message in request
        )
        self.assertIn("You are the release audit.", prompts)
        self.assertIn("Control handoffs:", prompts)
        self.assertIn("You review one release audit result", prompts)
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_an_unroutable_audit_finding_is_sent_back_to_the_auditor(
        self,
    ) -> None:
        _release, _task = self._release()
        finding = {
            "kind": "requirement_gap",
            "severity": "critical",
            "repo_id": "forgel",
            "issue": "A missing behaviour",
            "behavior": "The behaviour is present.",
            "action": "new_task",
            "task": {
                "title": "Add the missing behaviour",
                "request": "The behaviour is present.",
                "acceptance": ["The behaviour is present."],
                "repo_id": "forgel",
            },
        }
        audit = json.dumps(
            {
                "verdict": "fail",
                "summary": "The change set has a finding.",
                "findings": [finding],
            }
        )
        fixed = dict(finding)
        fixed["repo_id"] = "web"
        fixed["task"] = dict(finding["task"], repo_id="web")
        corrected = json.dumps(
            {
                "verdict": "fail",
                "summary": "The change set has a finding.",
                "findings": [fixed],
            }
        )
        client = ScriptedModelClient([audit, corrected, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "running")
        self.assertEqual(stored["audit"]["rounds"], 1)
        self.assertEqual(stored["audit"]["verdict"], "fail")
        self.assertEqual(
            stored["audit"]["findings"][0]["task"]["repo_id"], "web"
        )
        created = [
            task
            for task in release_tasks(self.layout, str(stored["id"]))
            if str(task.get("title") or "")
            == "Add the missing behaviour"
        ]
        self.assertEqual(len(created), 1)
        self.assertEqual(created[0]["status"], "pending")
        self.assertEqual(len(client.requests), 3)
        correction = " ".join(
            message.content for message in client.requests[1]
        )
        self.assertIn("You are the release audit.", correction)
        self.assertIn("not one of the project repositories", correction)
        self.assertIn("unknown repository: 'forgel'", correction)
        self.assertIn("known repositories: api, web", correction)

    def test_a_code_defect_returns_its_task_to_implementation(self) -> None:
        release, task = self._release()
        audit = json.dumps(
            {
                "verdict": "fail",
                "summary": "The widget renders the previous value.",
                "findings": [
                    {
                        "kind": "code_defect",
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "The widget renders the previous value",
                        "task_id": task["id"],
                        "evidence": "widget.py line 12 reads the cached value",
                        "action": "rework",
                        "feedback": [
                            "Render the current value, not the cached one"
                        ],
                    }
                ],
            }
        )
        client = ScriptedModelClient([audit, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertIn(
            "Render the current value, not the cached one",
            " ".join(stored["result"].get("feedback") or []),
        )
        self.assertEqual(stored["requirements"], task["requirements"])
        gap_tasks = [
            item
            for item in release_tasks(self.layout, str(release["id"]))
            if str(item.get("title") or "")
            == "Prove the widget renders"
        ]
        self.assertEqual(gap_tasks, [])

    def test_a_gap_queues_a_task_with_behaviour_only(self) -> None:
        release, _task = self._release()
        behavior = (
            "The install completes without a pre-installed engine."
        )
        audit = json.dumps(
            {
                "verdict": "fail",
                "summary": "The combined install cannot complete.",
                "findings": [
                    {
                        "kind": "requirement_gap",
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "The combined install cannot complete",
                        "behavior": behavior,
                        "suggestion": "call install.sh --resolve",
                        "action": "new_task",
                        "task": {
                            "title": "Complete the combined install",
                            "request": behavior,
                            "acceptance": [behavior],
                            "repo_id": "web",
                        },
                    }
                ],
            }
        )
        client = ScriptedModelClient([audit, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        gap_tasks = [
            item
            for item in release_tasks(self.layout, str(release["id"]))
            if str(item.get("title") or "")
            == "Complete the combined install"
        ]
        self.assertEqual(len(gap_tasks), 1)
        self.assertEqual(gap_tasks[0]["requirements"], [behavior])
        self.assertEqual(gap_tasks[0]["summary"], behavior)
        self.assertEqual(gap_tasks[0]["acceptance"], [behavior])
        self.assertNotIn("install.sh", json.dumps(gap_tasks[0]))

    def test_a_process_defect_is_routed_back_to_work(self) -> None:
        release, _task = self._release()
        behavior = (
            "The engine run loop continues an active release after a "
            "restart decision."
        )
        audit = json.dumps(
            {
                "verdict": "fail",
                "summary": "The change set is not attributed to a task.",
                "findings": [
                    {
                        "kind": "process_defect",
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "The change set is not attributed to a task",
                        "behavior": behavior,
                        "action": "new_task",
                        "task": {
                            "title": "Keep an active release running",
                            "request": behavior,
                            "acceptance": [behavior],
                            "repo_id": "web",
                        },
                    }
                ],
            }
        )
        client = ScriptedModelClient([audit, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "running")
        gap_tasks = [
            item
            for item in release_tasks(self.layout, str(release["id"]))
            if str(item.get("title") or "")
            == "Keep an active release running"
        ]
        self.assertEqual(len(gap_tasks), 1)
        self.assertEqual(gap_tasks[0]["requirements"], [behavior])

    def test_findings_for_one_task_are_merged_into_one_rework(self) -> None:
        release, task = self._release()
        audit = json.dumps(
            {
                "verdict": "fail",
                "summary": "Two findings on the same task.",
                "findings": [
                    {
                        "kind": "code_defect",
                        "severity": "critical",
                        "repo_id": "web",
                        "task_id": task["id"],
                        "issue": "The widget renders the previous value",
                        "evidence": "widget.py line 12 reads the cache",
                        "action": "rework",
                    },
                    {
                        "kind": "process_defect",
                        "severity": "major",
                        "repo_id": "web",
                        "task_id": task["id"],
                        "issue": "The acceptance is proven only against a "
                        "stand-in",
                        "evidence": "tests/stub_widget.py",
                        "action": "rework",
                    },
                ],
            }
        )
        client = ScriptedModelClient([audit, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        feedback = " ".join(stored["result"].get("feedback") or [])
        self.assertIn("widget.py line 12 reads the cache", feedback)
        self.assertIn("tests/stub_widget.py", feedback)
        self.assertNotIn(
            "controller_retry", list_releases(self.layout)[0]
        )

    def test_a_finding_on_a_cancelled_task_becomes_a_new_task(self) -> None:
        release, task = self._release()
        update_task(self.layout, task["id"], status="cancelled")
        finding = {
            "kind": "code_defect",
            "severity": "critical",
            "repo_id": "web",
            "task_id": task["id"],
            "issue": "The widget renders the previous value",
            "behavior": "The widget shows the current value.",
            "action": "new_task",
            "task": {
                "title": "Show the current widget value",
                "request": "The widget shows the current value.",
                "acceptance": ["The widget renders the current value."],
                "repo_id": "web",
            },
        }

        changed = _route_findings(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            release,
            [finding],
            ScriptedModelClient([]),
            lambda _m: None,
        )

        self.assertTrue(changed)
        stored = get_task(self.layout, task["id"])
        assert stored is not None
        self.assertEqual(stored["status"], "cancelled")
        gap_tasks = [
            item
            for item in release_tasks(self.layout, str(release["id"]))
            if str(item.get("title") or "")
            == "Show the current widget value"
        ]
        self.assertEqual(len(gap_tasks), 1)
        self.assertEqual(
            gap_tasks[0]["requirements"],
            ["The widget shows the current value."],
        )

    def test_a_finding_without_an_action_creates_no_task(self) -> None:
        release, _task = self._release()
        before = len(release_tasks(self.layout, str(release["id"])))
        finding = {
            "kind": "requirement_gap",
            "severity": "critical",
            "repo_id": "web",
            "issue": "The widget has no test",
            "behavior": "The widget renders the saved value.",
        }

        with self.assertRaises(ReleaseError):
            _route_findings(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                release,
                [finding],
                ScriptedModelClient([]),
                lambda _m: None,
            )

        self.assertEqual(
            len(release_tasks(self.layout, str(release["id"]))),
            before,
        )

    def test_an_untyped_finding_is_queued_as_a_gap(self) -> None:
        release, _task = self._release()
        client = ScriptedModelClient([FAIL_AUDIT, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "running")
        fix_tasks = [
            task
            for task in release_tasks(self.layout, str(release["id"]))
            if task.get("status") == "pending"
            and str(task.get("title") or "") == "Prove the widget renders"
        ]
        self.assertEqual(len(fix_tasks), 1)

    def test_an_audit_decision_keeps_the_release_running(self) -> None:
        release, _task = self._release()
        client = ScriptedModelClient(
            [
                FAIL_AUDIT,
                GATE_AGREE,
                json.dumps(
                    {"operation": "release_audit", "reason": "re-check"}
                ),
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")

    def test_an_audit_failure_does_not_consult_the_controller(self) -> None:
        release, _task = self._release()
        client = ScriptedModelClient([FAIL_AUDIT, GATE_AGREE])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(len(client.requests), 2)
        self.assertIn(
            "You review one release audit result",
            " ".join(
                message.content
                for message in client.requests[1]
            ),
        )
        fix_tasks = [
            task
            for task in release_tasks(self.layout, str(release["id"]))
            if str(task.get("title") or "") == "Prove the widget renders"
        ]
        self.assertEqual(len(fix_tasks), 1)

    def test_run_results_reach_the_auditor_without_forced_findings(
        self,
    ) -> None:
        release, _task = self._release()
        client = ScriptedModelClient(
            [
                PASS_AUDIT,
                GATE_AGREE,
            ]
        )

        with patch(
            "forgel.release_train._run_program_units",
            return_value=(
                "the unit suite failed",
                [("python3 -m unittest", 1, "FAILED")],
            ),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=(
                "the program e2e failed",
                [("python3 tests/e2e.py", 1, "FAILED")],
            ),
        ):
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "pass")
        self.assertEqual(audit.get("findings"), [])
        self.assertEqual(audit.get("calls"), 1)
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        prompt = " ".join(
            message.content
            for request in client.requests
            for message in request
        )
        self.assertIn("the unit suite failed", prompt)
        self.assertIn("the program e2e failed", prompt)

    def test_a_malformed_controller_answer_ends_the_decision(
        self,
    ) -> None:
        release, task = self._release()
        data = dict(task.get("result") or {})
        data["failure"] = {"kind": "agent", "message": "bad"}
        update_task(
            self.layout,
            task["id"],
            status="failed",
            result=data,
        )
        client = ScriptedModelClient(
            [
                "I cannot decide.",
                json.dumps(
                    {
                        "operation": "task_retry",
                        "reason": "run it again",
                    }
                ),
            ]
        )
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "failed")
        self.assertIn("no answer could be obtained", stored["detail"])
        queued = get_task(self.layout, str(task["id"]))
        assert queued is not None
        self.assertEqual(queued["status"], "failed")
        self.assertEqual(len(client.requests), 1)

    def test_a_stop_reply_cannot_stop_an_audit_finding(self) -> None:
        release, _task = self._release()
        client = ScriptedModelClient(
            [
                FAIL_AUDIT,
                GATE_AGREE,
                json.dumps(
                    {"operation": "stop", "reason": "no viable fix"}
                ),
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(len(client.requests), 2)

    def test_an_ask_user_reply_cannot_stop_an_audit_finding(self) -> None:
        release, _task = self._release()
        client = ScriptedModelClient(
            [
                FAIL_AUDIT,
                GATE_AGREE,
                json.dumps(
                    {
                        "operation": "ask_user",
                        "question": "Which widget behavior is wanted?",
                    }
                ),
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(len(client.requests), 2)

    def test_an_unowned_escalation_reaches_the_controller(self) -> None:
        release, task = self._release()
        repo = self.layout.repo_path("web")
        write_text(repo / "blocked.txt", "left for another task\n")
        update_task(
            self.layout,
            str(task["id"]),
            status="review",
            result={
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
                "acceptance": {
                    "status": "pending",
                    "reason": "the task escalated files",
                },
                "escalated": [
                    {
                        "path": "blocked.txt",
                        "reason": "belongs to another task",
                    }
                ],
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "stop",
                        "reason": "the file needs a decision",
                    }
                )
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "done")
        self.assertEqual(
            [item["path"] for item in stored["result"]["escalated"]],
            ["blocked.txt"],
        )
        created = [
            item
            for item in release_tasks(
                self.layout, str(release["id"])
            )
            if str(item["id"]) != str(task["id"])
        ]
        self.assertEqual(created, [])
        self.assertEqual(len(client.requests), 1)

    def test_an_escalated_hold_reaches_the_controller_immediately(
        self,
    ) -> None:
        release, task = self._release()
        repo = self.layout.repo_path("web")
        write_text(repo / "blocked.txt", "left behind\n")
        update_task(
            self.layout,
            str(task["id"]),
            status="review",
            result={
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
                "acceptance": {
                    "status": "pending",
                    "reason": "the task escalated files",
                },
                "escalated": [
                    {
                        "path": "blocked.txt",
                        "reason": "no task owns it",
                    }
                ],
            },
        )
        create_task(
            self.layout,
            "Still queued",
            ["Do the next thing"],
            ["It exists"],
            repo_id="web",
            release_id=str(release["id"]),
        )
        decision = Decision(
            operation="block", reason="the file needs a decision"
        )
        with patch(
            "forgel.controller.decide", return_value=decision
        ) as decide:
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                ScriptedModelClient([]),
                log=lambda _m: None,
            )
        decide.assert_called_once()

    def test_a_review_error_is_not_an_acceptance_wait(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="review",
            result={
                "qa": {"status": "pass"},
                "review": {
                    "status": "error",
                    "summary": "the reviewer produced no verdict",
                },
                "acceptance": {
                    "status": "pending",
                    "reason": "the reviewer could not produce a verdict",
                },
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "task_review",
                        "reason": "run the review again",
                    }
                )
            ]
        )
        with patch(
            "forgel.runtime_ops.run_operation",
            return_value="the review ran again",
        ) as operation:
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )
        operation.assert_called_once()
        self.assertEqual(
            operation.call_args.args[3], "task_review"
        )
        self.assertEqual(
            operation.call_args.args[4]["task_id"], task["id"]
        )
        updated = load_release(self.layout, str(release["id"]))
        assert updated is not None
        self.assertEqual(updated["status"], "running")

    def test_a_review_verdict_sends_the_task_back_to_work(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "qa": {"status": "pass"},
                "review": {
                    "status": "fail",
                    "summary": "tests were removed",
                    "blocking": ["restore the removed test"],
                },
                "failure": {
                    "kind": "review",
                    "message": "tests were removed",
                },
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "task_review",
                        "reason": "recover the failed task",
                    }
                )
            ]
        )

        def operation(*args, **kwargs):  # type: ignore[no-untyped-def]
            if args[3] == "task_rework":
                update_task(
                    self.layout, str(task["id"]), status="pending"
                )
            return "queued"

        with patch(
            "forgel.runtime_ops.run_operation", side_effect=operation
        ) as run:
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )
        self.assertEqual(run.call_args.args[3], "task_rework")
        self.assertEqual(
            run.call_args.args[4]["feedback"],
            ["restore the removed test"],
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        updated = load_release(self.layout, str(release["id"]))
        assert updated is not None
        self.assertEqual(updated["status"], "running")

    def test_an_unrelated_pending_task_runs_while_another_is_paused(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout, str(task["id"]), status="paused"
        )
        other = create_task(
            self.layout,
            "Unrelated work",
            ["Do it"],
            ["It is done"],
            repo_id="web",
            release_id=str(release["id"]),
            release_class="minor",
            order=2,
        )
        eligible = eligible_pending_task(self.layout)
        assert eligible is not None
        self.assertEqual(eligible["id"], other["id"])

    def test_a_stopped_release_starts_no_further_task(self) -> None:
        release, task = self._release()
        update_task(self.layout, str(task["id"]), status="pending")
        stop_release(self.layout, str(release["id"]))

        self.assertIsNone(eligible_pending_task(self.layout))
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "stopped")

    def test_the_train_does_not_advance_a_stopped_release(self) -> None:
        release, _task = self._release()
        stop_release(self.layout, str(release["id"]))

        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )

        self.assertFalse(
            [action for action in actions if action.startswith("released:")]
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "stopped")

    def test_a_handover_task_runs_while_its_source_is_paused(self) -> None:
        release, task = self._release()
        update_task(
            self.layout, str(task["id"]), status="paused"
        )
        handover = create_task(
            self.layout,
            "Fix the blocker",
            ["Fix it"],
            ["It is fixed"],
            repo_id="web",
            release_id=str(release["id"]),
            release_class="minor",
            carry_over={
                "from_tasks": [str(task["id"])],
                "files": [],
                "diff": "",
            },
        )
        eligible = eligible_pending_task(self.layout)
        assert eligible is not None
        self.assertEqual(eligible["id"], handover["id"])

    def test_a_paused_task_holds_the_release_until_the_controller_resumes_it(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="paused",
            result={
                "pause_reason": "waiting for another task",
                "paused_from": "failed",
                "qa": {"status": "fail"},
                "failure": {"kind": "check", "message": "red"},
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "task_retry",
                        "reason": "the hold can be lifted",
                    }
                )
            ]
        )
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(stored["result"]["resume_stage"], "qa")
        updated = load_release(self.layout, str(release["id"]))
        assert updated is not None
        self.assertEqual(updated["status"], "running")

    def test_a_paused_task_keeps_its_release_unaudited(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="paused",
            result={"pause_reason": "waiting for another task"},
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "block",
                        "reason": "the paused task must be resumed",
                    }
                )
            ]
        )
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        # Only an explicit retry, rework or restart lifts the pause.
        self.assertEqual(stored["status"], "paused")
        updated = load_release(self.layout, str(release["id"]))
        assert updated is not None
        # The release is handed to the controlling agent and stays unaudited
        # until the task is resumed or the release is stopped.
        self.assertEqual(updated["status"], "blocked")
        self.assertEqual(
            updated.get("detail"), "the paused task must be resumed"
        )
        self.assertEqual(
            str(dict(updated.get("audit") or {}).get("verdict") or ""), ""
        )

    def test_the_release_state_tree(self) -> None:
        defined = {
            "planned",
            "running",
            "failed",
            "partial",
            "ready",
            "finalizing",
            "tagged",
            "released",
            "blocked",
            "cancelled",
        }
        for release_status in (
            "planned",
            "running",
            "failed",
            "blocked",
            "released",
            "tagged",
        ):
            for task_state in (
                "pending", "review", "paused", "failed", "done"
            ):
                self.setUp()
                release, task = self._release()
                release["status"] = release_status
                save_release(self.layout, release)
                if task_state != "done":
                    update_task(
                        self.layout,
                        str(task["id"]),
                        status=task_state,
                    )
                client = ScriptedModelClient(
                    [
                        PASS_AUDIT,
                        GATE_AGREE,
                        json.dumps(
                            {"operation": "rework", "reason": "again"}
                        ),
                    ]
                )

                process_releases(
                    self.settings,
                    self.ledger,
                    self.project,
                    self.layout,
                    client,
                    log=lambda _m: None,
                )

                stored = load_release(
                    self.layout, str(release["id"])
                )
                assert stored is not None
                self.assertIn(
                    stored["status"],
                    defined,
                    f"{release_status}/{task_state}",
                )

    def test_every_operation_leaves_a_valid_release_on_audit_findings(
        self,
    ) -> None:
        for operation in OPERATIONS:
            self.setUp()
            release, _task = self._release()
            client = ScriptedModelClient(
                [
                    FAIL_AUDIT,
                    GATE_AGREE,
                    json.dumps(
                        {
                            "operation": operation,
                            "reason": "a reason",
                            "question": "a question",
                        }
                    ),
                ]
            )

            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )

            stored = load_release(self.layout, str(release["id"]))
            assert stored is not None
            self.assertIn(
                stored["status"],
                {"running", "blocked"},
                operation,
            )

    def test_every_operation_leaves_a_valid_release_on_a_failed_task(
        self,
    ) -> None:
        offered = set(decision_operations("release_failed_task"))
        for operation in OPERATIONS:
            self.setUp()
            release, task = self._release()
            before = str(release.get("status") or "")
            update_task(
                self.layout,
                str(task["id"]),
                status="failed",
                result={
                    "summary": "broken",
                    "failure": {
                        "kind": "qa",
                        "message": "the test failed",
                    },
                },
            )
            refused_task = get_task(self.layout, str(task["id"]))
            assert refused_task is not None
            client = ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": operation,
                            "reason": "a reason",
                            "question": "a question",
                        }
                    )
                ]
            )

            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )

            stored = load_release(self.layout, str(release["id"]))
            assert stored is not None
            again = get_task(self.layout, str(task["id"]))
            assert again is not None
            if operation in offered:
                self.assertIn(
                    stored["status"],
                    {"running", "blocked", "failed"},
                    operation,
                )
                self.assertIn(
                    again["status"],
                    {"pending", "failed", "blocked"},
                    operation,
                )
            else:
                self.assertEqual(stored["status"], before, operation)
                self.assertEqual(again["status"], "failed", operation)
                self.assertEqual(
                    again.get("result") or {},
                    refused_task.get("result") or {},
                    operation,
                )

    def test_the_release_controller_receives_inactive_task_specs(
        self,
    ) -> None:
        done = create_task(
            self.layout,
            "Finished work",
            ["Ship the finished work"],
            ["The finished work runs"],
            repo_id="web",
            spec="docs/program/specs/done.md",
            release_id="20261125120000_blocked-spec",
            release_class="minor",
        )
        write_text(
            self.layout.artifact("docs/program/specs/done.md"),
            "DONE-SPEC-MARKER",
        )
        update_task(
            self.layout,
            str(done["id"]),
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-25T00:00:00+00:00",
                    "notes": "",
                }
            },
        )
        done_stored = get_task(self.layout, str(done["id"]))
        assert done_stored is not None
        task = create_task(
            self.layout,
            "Blocked installer",
            ["Ship the installer"],
            ["The installer runs"],
            repo_id="web",
            spec="docs/program/specs/blocked.md",
            release_id="20261125120000_blocked-spec",
            release_class="minor",
        )
        write_text(
            self.layout.artifact("docs/program/specs/blocked.md"),
            "RELEASE-SPEC-MARKER",
        )
        update_task(
            self.layout,
            str(task["id"]),
            status="blocked",
            result={
                "summary": (
                    "blocked: the dependency scout exceeded its step limit"
                ),
                "blocked_by": "decision",
            },
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        release = plan_release(
            self.layout,
            self.project,
            "20261125120000_blocked-spec",
            title="Blocked installer",
            request="Blocked installer",
            release_class="minor",
            task_items=[done_stored, stored],
            ledger=self.ledger,
            settings=self.settings,
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"operation": "stop", "reason": "seen the spec"}
                )
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        prompt = client.requests[0][1].content
        self.assertIn("DONE-SPEC-MARKER", prompt)
        self.assertIn("RELEASE-SPEC-MARKER", prompt)
        stored_release = load_release(
            self.layout, str(release["id"])
        )
        assert stored_release is not None
        self.assertEqual(stored_release["status"], "blocked")

    def test_the_release_context_separates_stopped_from_done_tasks(
        self,
    ) -> None:
        release_id = "20261125120000_context-split"
        done = create_task(
            self.layout,
            "Finished work",
            ["Ship it"],
            ["It runs"],
            repo_id="web",
            spec="docs/program/specs/done-split.md",
            release_id=release_id,
            release_class="minor",
        )
        write_text(
            self.layout.artifact("docs/program/specs/done-split.md"),
            "DONE-SPLIT",
        )
        update_task(
            self.layout,
            str(done["id"]),
            status="done",
            result={
                "acceptance": {
                    "status": "accepted",
                    "actor": "auto",
                    "at": "2026-11-25T00:00:00+00:00",
                    "notes": "",
                },
                "last_failure": {
                    "kind": "spec",
                    "message": "STALE-DONE-FAILURE",
                },
            },
        )
        stopped_task = create_task(
            self.layout,
            "Stopped work",
            ["Fit it"],
            ["It is fitted"],
            repo_id="web",
            spec="docs/program/specs/stopped-split.md",
            release_id=release_id,
            release_class="minor",
        )
        write_text(
            self.layout.artifact("docs/program/specs/stopped-split.md"),
            "STOPPED-SPLIT",
        )
        update_task(
            self.layout,
            str(stopped_task["id"]),
            status="failed",
            result={
                "summary": "red",
                "failure": {
                    "kind": "qa",
                    "message": "ACTIVE-FAILURE",
                },
            },
        )
        done_stored = get_task(self.layout, str(done["id"]))
        stopped_stored = get_task(
            self.layout, str(stopped_task["id"])
        )
        assert done_stored is not None and stopped_stored is not None
        plan_release(
            self.layout,
            self.project,
            release_id,
            title="Context split",
            request="Context split",
            release_class="minor",
            task_items=[done_stored, stopped_stored],
            ledger=self.ledger,
            settings=self.settings,
        )
        decision = Decision(operation="stop", reason="seen")
        with patch(
            "forgel.controller.decide", return_value=decision
        ) as decide:
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                ScriptedModelClient([]),
                log=lambda _m: None,
            )
        decide.assert_called_once()
        context = decide.call_args.args[5]
        self.assertEqual(
            context["stopped"], [str(stopped_task["id"])]
        )
        entries = {
            str(entry["id"]): entry for entry in context["tasks"]
        }
        # A finished task's historical failure is not presented as the
        # failure the release acts on.
        self.assertNotIn("failure", entries[str(done["id"])])
        self.assertEqual(
            entries[str(stopped_task["id"])]["failure"]["message"],
            "ACTIVE-FAILURE",
        )

    def test_a_respec_decision_rewrites_and_requeues_the_task(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {
                    "kind": "qa",
                    "message": "the specification is incomplete",
                },
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "respec",
                        "issue": (
                            "The specification must describe the widget "
                            "behavior."
                        ),
                        "reason": "the current specification is incomplete",
                    }
                ),
                json.dumps(RESPEC_SPEC),
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(
            stored["requirements"], RESPEC_SPEC["requirements"]
        )
        spec_path = self.layout.artifact(
            f"docs/program/specs/{task['id']}.md"
        )
        self.assertIn(
            "The work is done.", spec_path.read_text(encoding="utf-8")
        )
        stored_release = load_release(
            self.layout, str(release["id"])
        )
        assert stored_release is not None
        self.assertEqual(stored_release["status"], "running")
        self.assertIn(
            "The current specification is",
            client.requests[1][-1].content,
        )
        self.assertIn(
            "The specification must describe the widget behavior.",
            client.requests[1][-1].content,
        )

    def test_process_releases_builds_a_client_for_the_controller(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "retry the task",
                    }
                )
            ]
        )
        with patch(
            "forgel.release_train.build_model_client",
            return_value=client,
        ) as build:
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                None,
                log=lambda _m: None,
            )
        build.assert_called_once()
        stored_release = load_release(
            self.layout, str(release["id"])
        )
        assert stored_release is not None
        self.assertEqual(stored_release["status"], "running")
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")

    def test_a_controller_handoff_keeps_the_runtime_active(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="blocked",
            result={
                "summary": "blocked: the dependency scout stopped",
                "blocked_by": "decision",
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "respec",
                        "issue": "rewrite the task scope",
                    }
                )
            ]
        )
        with patch(
            "forgel.runtime_ops.run_operation",
            side_effect=RuntimeError("RESPEC-ERROR-MARKER"),
        ):
            processed = run_once(
                self.settings,
                self.ledger,
                client=client,
                log=lambda _m: None,
            )

        self.assertIn(self.project["id"], processed)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(stored["last_error"]["stage"], "respec")

    def test_a_controller_retry_is_applied(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "task_retry",
                            "reason": "run it again",
                        }
                    )
                ]
            ),
            log=lambda _m: None,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        queued = get_task(self.layout, str(task["id"]))
        assert queued is not None
        self.assertEqual(queued["status"], "pending")
        self.assertIn(f"task_retry:{task['id']}", actions)

    def test_a_failed_task_waits_for_unfinished_work(self) -> None:
        release, task = self._release()
        release["status"] = "failed"
        release["next_at"] = "2099-01-01T00:00:00+00:00"
        save_release(self.layout, release)
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "failure": {"kind": "qa", "message": "red"},
                "qa": {"status": "fail"},
            },
        )
        create_task(
            self.layout,
            "Unfinished work",
            ["Do it"],
            ["It is done"],
            repo_id="web",
            release_id=str(release["id"]),
            release_class="minor",
            order=2,
        )
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "failed")

    def test_a_failed_task_is_picked_up_during_controller_backoff(
        self,
    ) -> None:
        release, task = self._release()
        release["status"] = "failed"
        release["next_at"] = "2099-01-01T00:00:00+00:00"
        save_release(self.layout, release)
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "failure": {"kind": "qa", "message": "red"},
                "qa": {"status": "fail"},
            },
        )
        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        queued = get_task(self.layout, str(task["id"]))
        assert queued is not None
        self.assertEqual(queued["status"], "pending")
        self.assertEqual(queued["result"]["resume_stage"], "qa")
        self.assertIn(f"retry:{task['id']}", actions)

    def test_an_unresolved_release_block_is_retried(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        release["status"] = "blocked"
        release["detail"] = UNRESOLVED_RELEASE_DETAIL
        save_release(self.layout, release)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "retry the task",
                    }
                )
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        stored_task = get_task(self.layout, str(task["id"]))
        assert stored_task is not None
        self.assertEqual(stored_task["status"], "pending")

    def test_an_unoffered_failed_task_decision_changes_nothing(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        before_release = load_release(self.layout, str(release["id"]))
        before_task = get_task(self.layout, str(task["id"]))
        assert before_release is not None
        assert before_task is not None
        logs: list[str] = []
        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient(
                [
                    json.dumps(
                        {
                            "operation": "accept",
                            "reason": "the task is done",
                        }
                    )
                ]
            ),
            log=logs.append,
        )
        stored_release = load_release(self.layout, str(release["id"]))
        stored_task = get_task(self.layout, str(task["id"]))
        assert stored_release is not None
        assert stored_task is not None
        self.assertEqual(stored_release, before_release)
        self.assertEqual(stored_task, before_task)
        self.assertIn(f"refused:{release['id']}", actions)
        self.assertTrue(
            any("accept" in line and "refused" in line for line in logs),
            logs,
        )

    def test_an_unoffered_audit_decision_changes_nothing(self) -> None:
        release, _task = self._release()
        release["controller_retry"] = True
        save_release(self.layout, release)
        before = load_release(self.layout, str(release["id"]))
        assert before is not None
        client = ScriptedModelClient(
            [
                json.dumps(
                    {"operation": "accept", "reason": "the task is done"}
                )
            ]
        )
        logs: list[str] = []
        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=logs.append,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored, before)
        self.assertIn(f"refused:{release['id']}", actions)
        self.assertTrue(
            any("accept" in line and "refused" in line for line in logs),
            logs,
        )

    def test_a_release_without_a_model_blocks_with_a_clear_reason(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        with patch(
            "forgel.release_train.build_model_client",
            return_value=None,
        ):
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                None,
                log=lambda _m: None,
            )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "blocked")
        self.assertIn(
            "no model is configured", str(stored.get("detail"))
        )

    def test_a_failed_respec_is_handed_to_the_controller(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="blocked",
            result={
                "summary": "blocked: the dependency scout stopped",
                "blocked_by": "decision",
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "respec",
                        "issue": "rewrite the task scope",
                    }
                )
            ]
        )
        with patch(
            "forgel.runtime_ops.run_operation",
            side_effect=RuntimeError("RESPEC-ERROR-MARKER"),
        ):
            actions = process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertFalse(stored.get("next_at"))
        self.assertEqual(stored["last_error"]["stage"], "respec")
        self.assertIn(
            "RESPEC-ERROR-MARKER", stored["last_error"]["message"]
        )
        self.assertIn(f"controller:{release['id']}", actions)
        again = get_task(self.layout, str(task["id"]))
        assert again is not None
        self.assertEqual(again["status"], "blocked")
        second = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "try another step",
                    }
                )
            ]
        )
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            second,
            log=lambda _m: None,
        )
        self.assertIn(
            "RESPEC-ERROR-MARKER", second.requests[0][-1].content
        )

    def test_the_controller_can_stop_after_an_internal_error(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="blocked",
            result={
                "summary": "blocked: the dependency scout stopped",
                "blocked_by": "decision",
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "respec",
                        "issue": "rewrite the task scope",
                    }
                )
            ]
        )
        with patch(
            "forgel.runtime_ops.run_operation",
            side_effect=RuntimeError("RESPEC-ERROR-MARKER"),
        ):
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )
        reason = "the same writer failure is unavoidable"
        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient(
                [
                    json.dumps(
                        {"operation": "block", "reason": reason}
                    )
                ]
            ),
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "blocked")
        self.assertEqual(stored["detail"], reason)
        self.assertFalse(stored.get("next_at"))
        self.assertNotIn("last_error", stored)

    def test_the_controller_receives_the_last_internal_error(
        self,
    ) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "agent", "message": "failed"},
            },
        )
        release["last_error"] = {
            "stage": "respec",
            "task": str(task["id"]),
            "message": "LAST-ERROR-MARKER",
            "retries": 1,
            "at": "2026-11-25T17:02:26+00:00",
        }
        save_release(self.layout, release)
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "try another step",
                    }
                )
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        self.assertIn(
            "LAST-ERROR-MARKER", client.requests[0][-1].content
        )

    def test_a_failed_release_task_goes_back_to_work(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "rework",
                        "reason": "redo the work",
                        "feedback": ["Fix the failing test"],
                    }
                )
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        again = get_task(self.layout, str(task["id"]))
        assert again is not None
        self.assertEqual(again["status"], "pending")
        self.assertEqual(
            again["result"]["feedback"], ["Fix the failing test"]
        )

    def test_a_failed_release_task_can_be_stopped(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                "summary": "broken",
                "failure": {"kind": "qa", "message": "the test failed"},
            },
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "operation": "stop",
                        "reason": "the work cannot be fixed",
                    }
                )
            ]
        )

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            client,
            log=lambda _m: None,
        )

        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "blocked")
        self.assertEqual(stored["detail"], "the work cannot be fixed")

    def test_a_release_waits_for_its_own_tasks(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="pending",
            result={},
        )
        actions = process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
            log=lambda _m: None,
        )
        self.assertEqual(actions, [])
        stored = list_releases(self.layout)[0]
        self.assertEqual(stored["status"], "planned")

    def test_a_stopped_release_returns_to_the_train(self) -> None:
        release, _task = self._release()
        release["status"] = "blocked"
        release["detail"] = "the audit could not run"
        release["audit"] = {
            "rounds": 2,
            "verdict": "error",
            "summary": "the audit could not run",
        }
        save_release(self.layout, release)

        resumed = resume_release(
            self.layout, str(release["id"])
        )

        self.assertEqual(resumed["status"], "running")
        self.assertEqual(resumed["detail"], "")
        self.assertEqual(resumed["audit"]["rounds"], 0)
        self.assertEqual(resumed["audit"]["verdict"], "")
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")

    def test_a_resume_reworks_a_failed_review_task(self) -> None:
        release, task = self._release()
        update_task(
            self.layout,
            str(task["id"]),
            status="failed",
            result={
                **dict(task.get("result") or {}),
                "feedback": ["stale controller note"],
                "failure": {
                    "kind": "review",
                    "message": "task review failed",
                    "retryable": False,
                },
                "review": {
                    "status": "fail",
                    "summary": "Tests were deleted.",
                    "blocking": [
                        "Unjustified test removal: deleted test"
                    ],
                },
            },
        )
        release["status"] = "failed"
        release["detail"] = "a task failed"
        save_release(self.layout, release)
        resumed = resume_release(self.layout, str(release["id"]))
        self.assertEqual(resumed["status"], "running")
        stored = get_task(self.layout, str(task["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "pending")
        self.assertEqual(
            stored["result"]["feedback"],
            ["Unjustified test removal: deleted test"],
        )
        self.assertNotIn("failure", stored["result"])

    def test_the_audit_sees_the_owner_statement(self) -> None:
        release, _task = self._release()
        requests = self.layout.artifact("docs/program/requests")
        write_text(
            requests / "20261101000000_request.md",
            "# Feature\n\n## Owner Statement\n\nOWNER-AUDIT-MARKER\n",
        )
        items = release_tasks(self.layout, release)
        observation = _audit_observation(
            self.layout, self.project, release, items
        )
        self.assertIn("OWNER-AUDIT-MARKER", observation)
        self.assertIn("owner_statement", observation)

    def test_the_audit_sees_the_coverage_matrix(self) -> None:
        release, _task = self._release()
        coverage = self.layout.artifact(
            f"docs/program/releases/{release['id']}/coverage.md"
        )
        write_text(
            coverage,
            "# Requirement coverage\n\nCOVERAGE-AUDIT-MARKER\n",
        )
        items = release_tasks(self.layout, release)
        observation = _audit_observation(
            self.layout, self.project, release, items
        )
        self.assertIn("COVERAGE-AUDIT-MARKER", observation)
        self.assertIn("coverage", observation)
        self.assertIn(
            "requirement coverage matrix", AUDIT_PROMPT.lower()
        )

    def test_the_audit_prompt_compares_with_the_owner_statement(self) -> None:
        self.assertIn("complete request history", AUDIT_PROMPT)
        self.assertIn("requirement_gap even when", AUDIT_PROMPT)
        self.assertIn("Ambiguity", AUDIT_PROMPT)
        flat = " ".join(AUDIT_PROMPT.split())
        for rule in (
            "every ambiguity",
            "rather than only the first",
            "recorded owner question and the owner's recorded answer",
            "unanswered or declined",
            "blocking finding",
            "attributed to the owner",
        ):
            self.assertIn(rule, flat)

    def test_the_audit_context_contains_every_recorded_question_and_answer(
        self,
    ) -> None:
        release, task = self._release()
        answered = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Where does the data live?",
            [
                {"label": "Local", "description": "One file"},
                {"label": "Server", "description": "A database"},
            ],
        )
        owner_words = "Keep it on the server."
        questions.answer(self.layout, answered.id, [], owner_words)
        pending = questions.ask(
            self.layout,
            questions.PLANNER,
            "Which export format is needed?",
            ["CSV", "JSON"],
        )
        declined = questions.ask(
            self.layout,
            questions.PRODUCT,
            "Which database is preferred?",
            ["SQLite", "Postgres"],
        )
        questions.decline(self.layout, declined.id)
        client = ScriptedModelClient([PASS_AUDIT, GATE_AGREE])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(passed)
        prompt = client.requests[0][1].content
        for marker in (
            answered.id,
            "Where does the data live?",
            owner_words,
            "Status: answered",
            pending.id,
            "Which export format is needed?",
            "unanswered",
            declined.id,
            "Which database is preferred?",
            "Status: declined",
        ):
            self.assertIn(marker, prompt)

    def test_ambiguity_and_invented_owner_decision_findings_block_the_audit(
        self,
    ) -> None:
        release, task = self._release()
        ambiguity_issue = (
            "AMBIGUITY-NOT-BACKED: a resolution lacks a recorded owner answer."
        )
        decision_issue = (
            "OWNER-DECISION-NOT-IN-CONVERSATION: attributed to the owner."
        )
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "verdict": "fail",
                        "summary": "The release cannot pass the audit.",
                        "findings": [
                            {
                                "kind": "process_defect",
                                "severity": "critical",
                                "repo_id": "web",
                                "issue": ambiguity_issue,
                                "behavior": "An ambiguity was closed by "
                                "assumption.",
                                "action": "product",
                                "feedback": ["Reconcile the ambiguity."],
                            },
                            {
                                "kind": "process_defect",
                                "severity": "major",
                                "repo_id": "web",
                                "issue": decision_issue,
                                "behavior": "A decision was attributed to "
                                "the owner without a conversation message.",
                                "action": "product",
                                "feedback": ["Reconcile the decision."],
                            },
                        ],
                    }
                ),
                GATE_AGREE,
            ]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ), patch(
            "forgel.release_train._route_findings",
            return_value=True,
        ) as routed:
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertFalse(passed)
        findings = routed.call_args[0][5]
        self.assertEqual(
            [finding["issue"] for finding in findings],
            [ambiguity_issue, decision_issue],
        )
        self.assertTrue(
            all(
                finding["severity"] in {"critical", "major"}
                for finding in findings
            )
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "fail")

    SPLIT_REQUEST = "Build a full billing system."

    def _record_split(self, later: list[dict[str, str]]) -> None:
        """Record a split sizing and its later releases on the roadmap."""

        stored = product.load(self.layout)
        digest = product.request_digest(self.SPLIT_REQUEST)
        stored["sizing"] = {
            "kind": "several_releases",
            "request_digest": digest,
            "releases": [
                {
                    "title": "The billing core",
                    "functionality": "accounts and invoices",
                },
                *later,
            ],
        }
        stored["roadmap"] = {
            "milestones": [
                {
                    "title": item["title"],
                    "status": product.RECORDED_RELEASE,
                    "release": "",
                    "functionality": item["functionality"],
                    "request_digest": digest,
                }
                for item in later
            ]
        }
        product.save(self.layout, stored)

    def _split_release(self) -> tuple[dict, dict]:
        release, task = self._release(title="The billing core")
        release["request"] = self.SPLIT_REQUEST
        save_release(self.layout, release)
        return release, task

    def test_the_audit_sees_the_bounded_scope_of_a_split_release(
        self,
    ) -> None:
        self._record_split(
            [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ]
        )
        release, task = self._split_release()
        observation = _audit_observation(
            self.layout, self.project, release, [task]
        )
        scope = json.loads(observation)["release"]["bounded_scope"]
        self.assertEqual(scope["release"]["title"], "The billing core")
        self.assertEqual(
            scope["release"]["functionality"], "accounts and invoices"
        )
        self.assertEqual(
            [item["title"] for item in scope["later"]], ["Billing reports"]
        )
        self.assertIn(
            "Release 1 of 2: The billing core — accounts and invoices",
            observation,
        )
        self.assertIn(
            "Billing reports — statements and exports", observation
        )

    def test_the_audit_reads_the_current_roadmap(self) -> None:
        self._record_split(
            [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ]
        )
        release, task = self._split_release()
        self._record_split(
            [
                {
                    "title": "Billing exports",
                    "functionality": "exports of statements",
                }
            ]
        )
        observation = _audit_observation(
            self.layout, self.project, release, [task]
        )
        scope = json.loads(observation)["release"]["bounded_scope"]
        self.assertEqual(
            [item["title"] for item in scope["later"]], ["Billing exports"]
        )
        self.assertNotIn("Billing reports", observation)

    def test_the_audit_sees_the_roadmap_and_other_planned_releases(
        self,
    ) -> None:
        self._record_split(
            [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ]
        )
        release, task = self._split_release()
        save_release(
            self.layout,
            {
                "id": "20261121120000_reports",
                "title": "Billing reports",
                "request": "Deliver billing reports to the owner.",
                "status": "planned",
                "plan_id": "20261121120000_reports",
                "scope": {
                    "release": {
                        "title": "Billing reports",
                        "position": 2,
                        "count": 2,
                    }
                },
                "tasks": [],
            },
        )
        observation = json.loads(
            _audit_observation(
                self.layout, self.project, release, [task]
            )
        )
        self.assertEqual(
            [
                (item["title"], item["functionality"])
                for item in observation["roadmap"]
            ],
            [("Billing reports", "statements and exports")],
        )
        planned = [
            item
            for item in observation["planned_releases"]
            if item["id"] == "20261121120000_reports"
        ]
        self.assertEqual(len(planned), 1)
        self.assertEqual(
            planned[0]["request"],
            "Deliver billing reports to the owner.",
        )
        self.assertEqual(planned[0]["status"], "planned")
        self.assertEqual(
            planned[0]["scope"]["release"]["title"], "Billing reports"
        )
        flat = " ".join(AUDIT_PROMPT.split())
        self.assertIn(
            "Functionality assigned to another planned release or "
            "recorded on the roadmap as a future release is outside this "
            "release's scope and is forbidden inside it",
            flat,
        )
        self.assertIn("never create a task for it", flat)
        self.assertIn("`roadmap`", flat)
        self.assertIn("`planned_releases`", flat)

    def test_the_audit_uses_the_recorded_scope_when_sizing_differs(
        self,
    ) -> None:
        self._record_split(
            [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ]
        )
        release, task = self._release(title="The billing core")
        release["request"] = "An unrelated request"
        release["scope"] = {
            "release": {
                "title": "The billing core",
                "functionality": "accounts and invoices",
                "position": 1,
                "count": 2,
            },
            "later": [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ],
        }
        save_release(self.layout, release)
        observation = json.loads(
            _audit_observation(
                self.layout, self.project, release, [task]
            )
        )
        self.assertEqual(
            observation["release"]["bounded_scope"], release["scope"]
        )

    def test_the_audit_verdict_gate_returns_an_invalid_negative_verdict(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            [FAIL_AUDIT, GATE_RETURN, PASS_AUDIT, GATE_AGREE]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 4)
        correction = client.requests[2][-1].content
        self.assertIn("Gate reason:", correction)
        self.assertIn("Errors to correct:", correction)
        self.assertIn(
            "The finding is outside the bounded scope.", correction
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_audit_verdict_gate_uses_native_tools(self) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [
                _submit_reply("audit-1", FAIL_AUDIT),
                _submit_reply("audit-2", PASS_AUDIT),
            ],
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "gate-1",
                            "return",
                            json.dumps(
                                {
                                    "reason": "The finding is out of scope.",
                                    "errors": [
                                        "Deliver it in the later release."
                                    ],
                                }
                            ),
                        ),
                    ),
                ),
                _gate_agree_reply("gate-2"),
            ],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 2)
        self.assertEqual(len(client.gate_requests), 2)
        self.assertEqual(
            [tool["function"]["name"] for tool in client.audit_tools[0]],
            ["context_page", "review_chunk", "submit_audit"],
        )
        messages, tools = client.gate_requests[0]
        self.assertEqual(
            [tool["function"]["name"] for tool in tools],
            ["agree", "return", "context_page"],
        )
        self.assertEqual(messages[0].content, AUDIT_VERDICT_GATE_PROMPT)
        self.assertIn(
            "You are the audit verdict gate.", messages[1].content
        )
        correction = client.audit_requests[1][-1].content
        self.assertIn("Deliver it in the later release.", correction)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")

    def test_the_audit_verdict_gate_native_reads_a_context_page(
        self,
    ) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [_submit_reply("audit-1", FAIL_AUDIT)],
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "gate-page",
                            "context_page",
                            json.dumps(
                                {"key": "observation", "page": 2}
                            ),
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "gate-agree",
                            "agree",
                            json.dumps(
                                {"reason": "The finding is in scope."}
                            ),
                        ),
                    ),
                ),
            ],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertFalse(passed)
        self.assertEqual(len(client.gate_requests), 2)
        second_messages, _tools = client.gate_requests[1]
        self.assertEqual(second_messages[-1].role, "tool")
        self.assertIn("page 2/2", second_messages[-1].content)

    def test_the_audit_verdict_gate_reasks_without_a_decision(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            [FAIL_AUDIT, "not a gate decision", GATE_AGREE]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertFalse(passed)
        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            "no gate decision", client.requests[2][-1].content
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_audit_verdict_gate_native_agree_routes_the_findings(
        self,
    ) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [_submit_reply("audit-1", FAIL_AUDIT)],
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "gate-1",
                            "agree",
                            json.dumps(
                                {"reason": "The finding is in scope."}
                            ),
                        ),
                    ),
                )
            ],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertFalse(passed)
        self.assertEqual(len(client.gate_requests), 1)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "running")
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )
        created = [
            item
            for item in release_tasks(self.layout, str(release["id"]))
            if str(item.get("title") or "")
            == "Prove the widget renders"
        ]
        self.assertEqual(len(created), 1)

    def test_the_audit_verdict_gate_declares_only_its_stage_actions(
        self,
    ) -> None:
        declaration = AUDIT_VERDICT_GATE_DECLARATION
        self.assertEqual(
            list(declaration.names),
            ["agree", "return", "context_page"],
        )
        self.assertEqual(
            declaration.decision_names, ("agree", "return")
        )
        for foreign in (
            "submit_audit",
            "report_findings",
            "review_chunk",
            "write_file",
            "edit_file",
            "run",
            "done",
            "respec",
            "revise",
            "ask",
            "produce_plan",
            product.UPDATE_PRODUCT,
            product.SIZE_REQUEST,
        ):
            self.assertNotIn(foreign, declaration.names)
        for action in declaration.actions:
            self.assertTrue(action.description.strip(), action.name)
            self.assertTrue(action.properties, action.name)
            for required in action.required:
                self.assertIn(required, action.properties, action.name)

    def test_the_audit_verdict_gate_text_fallback_executes_actions(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_textactions",
            title="Text actions gate",
        )
        client = ScriptedModelClient(
            [
                FAIL_AUDIT,
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "observation",
                        "page": 2,
                    }
                ),
                json.dumps(
                    {
                        "action": "return",
                        "reason": "The finding is outside the bounded scope.",
                        "errors": [
                            "The finding is outside the bounded scope."
                        ],
                    }
                ),
                PASS_AUDIT,
                json.dumps(
                    {
                        "action": "agree",
                        "reason": "The audit result is correct.",
                    }
                ),
            ]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 5)
        self.assertIn("page 2/2", client.requests[2][-1].content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        history = stored["audit"]["verdict_gate_history"]
        self.assertEqual(
            [entry["decision"] for entry in history],
            ["return", "agree"],
        )
        self.assertIn(
            "outside the bounded scope", history[0]["errors"][0]
        )
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_audit_verdict_gate_native_continues_after_invalid_calls(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_badgate",
            title="Invalid gate calls",
        )
        replies: list[ModelReply] = []
        for index in range(25):
            if index % 3 == 0:
                replies.append(
                    ModelReply(
                        "",
                        (ToolCall(f"bad-{index}", "deploy", "{}"),),
                    )
                )
            elif index % 3 == 1:
                replies.append(
                    ModelReply(
                        "",
                        (ToolCall(f"bad-{index}", "agree", "{not json"),),
                    )
                )
            else:
                replies.append(
                    ModelReply(
                        "",
                        (
                            ToolCall(
                                f"bad-{index}",
                                "return",
                                json.dumps({"reason": "No errors given."}),
                            ),
                        ),
                    )
                )
        replies.append(_gate_agree_reply("good"))
        client = _GateToolClient(
            [_submit_reply("audit-1", PASS_AUDIT)],
            replies,
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.gate_requests), 26)
        last_messages, _tools = client.gate_requests[-1]
        failures = [
            message.content
            for message in last_messages
            if message.role == "tool"
        ]
        self.assertEqual(len(failures), 25)
        for expected in (
            "unknown action",
            "not valid JSON",
            "at least one concrete error",
        ):
            self.assertTrue(
                any(expected in content for content in failures),
                expected,
            )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )
        self.assertEqual(stored["audit"]["verdict_gate"]["calls"], 26)

    def test_the_audit_verdict_gate_text_fallback_reports_failed_calls(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_textbadgate",
            title="Text invalid gate calls",
        )
        client = ScriptedModelClient(
            [
                PASS_AUDIT,
                json.dumps({"action": "deploy", "target": "production"}),
                GATE_AGREE,
            ]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        feedback = client.requests[2][-1].content
        self.assertIn("call failed", feedback)
        self.assertIn("unknown action 'deploy'", feedback)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_audit_verdict_gate_native_rejects_action_syntax_in_text(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_nativeactiontext",
            title="Native action text",
        )
        action_text = json.dumps(
            {"action": "agree", "reason": "The audit result is correct."}
        )
        client = _GateToolClient(
            [_submit_reply("audit-1", PASS_AUDIT)],
            [ModelReply(action_text), _gate_agree_reply("good")],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.gate_requests), 2)
        second_messages, _tools = client.gate_requests[1]
        correction = second_messages[-1]
        self.assertEqual(correction.role, "user")
        self.assertIn("Call the agree or return tool now", correction.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_audit_verdict_gate_native_rejects_fixed_json_text(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_nativefixedjson",
            title="Native fixed JSON",
        )
        fixed = json.dumps(
            {
                "decision": "agree",
                "reason": "The audit result is correct.",
                "errors": [],
            }
        )
        client = _GateToolClient(
            [_submit_reply("audit-1", PASS_AUDIT)],
            [ModelReply(fixed), _gate_agree_reply("good")],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.gate_requests), 2)
        second_messages, _tools = client.gate_requests[1]
        correction = second_messages[-1]
        self.assertEqual(correction.role, "user")
        self.assertIn("Call the agree or return tool now", correction.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(
            stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_the_audit_verdict_gate_routes_only_supported_findings(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_gatefilter",
            title="Gate finding filter",
        )
        mixed = json.dumps(
            {
                "verdict": "fail",
                "summary": "Two findings.",
                "findings": [
                    {
                        "kind": "requirement_gap",
                        "severity": "major",
                        "repo_id": "web",
                        "issue": "The widget has no test",
                        "action": "new_task",
                        "task": {
                            "title": "Prove the widget renders",
                            "request": "The widget renders the saved value.",
                            "acceptance": [
                                "The rendered widget shows the value."
                            ],
                            "repo_id": "web",
                        },
                    },
                    {
                        "kind": "requirement_gap",
                        "severity": "major",
                        "repo_id": "web",
                        "issue": "The widget has a colour defect",
                        "action": "new_task",
                        "task": {
                            "title": "Recolour the widget",
                            "request": "The widget uses the palette.",
                            "acceptance": ["The widget uses the palette."],
                            "repo_id": "web",
                        },
                    },
                ],
            }
        )
        judgements = [
            {
                "index": 1,
                "supported": True,
                "reason": "The missing test is recorded.",
                "evidence": "recorded release checks and task acceptance evidence",
            },
            {
                "index": 2,
                "supported": False,
                "reason": "The recorded evidence names no colour defect.",
                "evidence": "the recorded acceptance evidence covers the widget",
            },
        ]
        client = _GateToolClient(
            [_submit_reply("audit-1", mixed)],
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "gate-1",
                            "agree",
                            json.dumps(
                                {
                                    "reason": "One finding is supported.",
                                    "findings": judgements,
                                }
                            ),
                        ),
                    ),
                )
            ],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertFalse(passed)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored["audit"]
        self.assertEqual(len(audit["findings"]), 2)
        gate = audit["verdict_gate"]
        self.assertEqual(gate["decision"], "agree")
        self.assertEqual(
            [entry["text"] for entry in gate["retained_findings"]],
            ["The widget has no test"],
        )
        self.assertEqual(
            [entry["text"] for entry in gate["rejected_findings"]],
            ["The widget has a colour defect"],
        )
        rejected = gate["rejected_findings"][0]
        self.assertEqual(
            rejected["reason"],
            "The recorded evidence names no colour defect.",
        )
        self.assertEqual(
            rejected["evidence"],
            "the recorded acceptance evidence covers the widget",
        )
        titles = [
            str(item.get("title") or "")
            for item in release_tasks(self.layout, str(release["id"]))
        ]
        self.assertIn("Prove the widget renders", titles)
        self.assertNotIn("Recolour the widget", titles)
        report = self.layout.artifact(str(audit.get("report") or ""))
        text = report.read_text(encoding="utf-8")
        self.assertIn("Rejected findings", text)
        self.assertIn(
            "The recorded evidence names no colour defect.", text
        )

    def test_a_rejected_blocking_finding_does_not_hold_publication(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_gatereject",
            title="Gate rejected blocker",
        )
        audit_result = json.dumps(
            {
                "verdict": "fail",
                "summary": "One supported minor finding.",
                "findings": [
                    {
                        "kind": "requirement_gap",
                        "severity": "major",
                        "repo_id": "web",
                        "issue": "The widget has a colour defect",
                        "action": "new_task",
                        "task": {
                            "title": "Recolour the widget",
                            "request": "The widget uses the palette.",
                            "acceptance": ["The widget uses the palette."],
                            "repo_id": "web",
                        },
                    },
                    {
                        "kind": "code_defect",
                        "severity": "minor",
                        "repo_id": "web",
                        "issue": "The widget import is unused",
                        "action": "none",
                    },
                ],
            }
        )
        judgements = [
            {
                "index": 1,
                "supported": False,
                "reason": "The recorded evidence names no colour defect.",
                "evidence": "the recorded acceptance evidence covers the widget",
            },
            {
                "index": 2,
                "supported": True,
                "reason": "The unused import is recorded.",
                "evidence": "recorded release checks and task acceptance evidence",
            },
        ]
        client = _GateToolClient(
            [_submit_reply("audit-1", audit_result)],
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "gate-1",
                            "agree",
                            json.dumps(
                                {
                                    "reason": "Only the minor finding stands.",
                                    "findings": judgements,
                                }
                            ),
                        ),
                    ),
                )
            ],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["status"], "ready")
        audit = stored["audit"]
        self.assertEqual(len(audit["findings"]), 2)
        gate = audit["verdict_gate"]
        self.assertEqual(
            [entry["text"] for entry in gate["rejected_findings"]],
            ["The widget has a colour defect"],
        )
        self.assertEqual(
            [entry["text"] for entry in gate["retained_findings"]],
            ["The widget import is unused"],
        )
        titles = [
            str(item.get("title") or "")
            for item in release_tasks(self.layout, str(release["id"]))
        ]
        self.assertNotIn("Recolour the widget", titles)

    def test_the_auditor_uses_native_tools(self) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [_submit_reply("audit-1", PASS_AUDIT)],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 1)
        self.assertEqual(
            [tool["function"]["name"] for tool in client.audit_tools[0]],
            ["context_page", "review_chunk", "submit_audit"],
        )
        messages = client.audit_requests[0]
        self.assertEqual(messages[0].content, AUDIT_PROMPT)
        self.assertIn(
            "tools are declared natively", messages[1].content
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 1)

    def test_the_auditor_native_reads_a_page_and_reviews_a_chunk(
        self,
    ) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "audit-page",
                            "context_page",
                            json.dumps(
                                {"key": "observation", "page": 1}
                            ),
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "audit-review",
                            "review_chunk",
                            json.dumps({"files": ["web:README.md"]}),
                        ),
                    ),
                ),
                _submit_reply("audit-1", PASS_AUDIT),
            ],
            [_gate_agree_reply()],
            reviewer_replies=[
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "review-1",
                            "report_findings",
                            json.dumps(
                                {
                                    "findings": [
                                        {
                                            "kind": "code_defect",
                                            "severity": "minor",
                                            "repo_id": "web",
                                            "issue": "SUBAGENT-MARKER",
                                        }
                                    ]
                                }
                            ),
                        ),
                    ),
                )
            ],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 3)
        self.assertEqual(len(client.reviewer_requests), 1)
        self.assertEqual(
            [tool["function"]["name"] for tool in client.reviewer_tools[0]],
            ["report_findings", "context_page"],
        )
        self.assertIn(
            "tools are declared natively",
            client.audit_requests[0][1].content,
        )
        page_result = client.audit_requests[1][-1]
        self.assertEqual(page_result.role, "tool")
        self.assertIn("observation", page_result.content)
        review_result = client.audit_requests[2][-1]
        self.assertEqual(review_result.role, "tool")
        self.assertIn(
            "Reviewer findings for web:README.md", review_result.content
        )
        self.assertIn("SUBAGENT-MARKER", review_result.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")

    def test_the_auditor_native_reasks_an_invalid_submission(self) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "bad-audit",
                            "submit_audit",
                            json.dumps({"verdict": "maybe"}),
                        ),
                    ),
                ),
                _submit_reply("audit-1", PASS_AUDIT),
            ],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 2)
        failure = client.audit_requests[1][-1]
        self.assertEqual(failure.role, "tool")
        self.assertIn("submit_audit needs", failure.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 2)

    def test_the_auditor_native_rejects_tool_markup_text(self) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [
                ModelReply(
                    '<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke '
                    'name="context_page"></｜｜DSML｜｜ invoke>'
                    '</｜｜DSML｜｜ calls>'
                ),
                _submit_reply("audit-1", PASS_AUDIT),
            ],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 2)
        correction = client.audit_requests[1][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn("tool-call markup", correction.content)
        self.assertIn("submit_audit", correction.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 2)

    def test_the_auditor_declares_exactly_its_stage_actions(self) -> None:
        release, task = self._release()
        client = _GateToolClient(
            [_submit_reply("audit-1", PASS_AUDIT)],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(client.audit_tools[0], AUDIT_DECLARATION.tool_specs())
        names = [
            str(tool["function"]["name"])
            for tool in client.audit_tools[0]
        ]
        self.assertEqual(
            names, ["context_page", "review_chunk", "submit_audit"]
        )
        for foreign in (
            "report_findings",
            "agree",
            "return",
            "read_file",
            "write_file",
            "produce_plan",
            "run",
        ):
            self.assertNotIn(foreign, names)

    def test_the_auditor_native_rejects_fixed_json_text(self) -> None:
        release, task = self._release(
            release_id="20261120120000_nativefixedjson",
            title="Native fixed JSON",
        )
        client = _GateToolClient(
            [ModelReply(PASS_AUDIT), _submit_reply("audit-1", PASS_AUDIT)],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 2)
        self.assertEqual(
            client.audit_requests[1][-2].content, PASS_AUDIT
        )
        correction = client.audit_requests[1][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn(
            "not accepted while native tools are available",
            correction.content,
        )
        self.assertIn("submit_audit", correction.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 2)

    def test_the_auditor_native_rejects_action_syntax_in_prose(self) -> None:
        release, task = self._release(
            release_id="20261120120000_nativeactionprose",
            title="Native action prose",
        )
        action_text = json.dumps(
            {
                "action": "context_page",
                "key": "observation",
                "page": 1,
            }
        )
        client = _GateToolClient(
            [ModelReply(action_text), _submit_reply("audit-1", PASS_AUDIT)],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 2)
        correction = client.audit_requests[1][-1]
        self.assertEqual(correction.role, "user")
        self.assertIn(
            "not accepted while native tools are available",
            correction.content,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 2)

    def test_the_auditor_native_returns_failed_results_and_continues(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_nativebadcalls",
            title="Native bad calls",
        )
        client = _GateToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "bad-name",
                            "write_file",
                            json.dumps({"path": "x.py"}),
                        ),
                    ),
                ),
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall("bad-json", "context_page", "{not json"),
                    ),
                ),
                _submit_reply("audit-1", PASS_AUDIT),
            ],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 3)
        unknown = client.audit_requests[1][-1]
        self.assertEqual(unknown.role, "tool")
        self.assertEqual(unknown.tool_call_id, "bad-name")
        self.assertIn("call failed", unknown.content)
        self.assertIn("unknown action", unknown.content)
        self.assertIn("write_file", unknown.content)
        malformed = client.audit_requests[2][-1]
        self.assertEqual(malformed.role, "tool")
        self.assertEqual(malformed.tool_call_id, "bad-json")
        self.assertIn("call failed", malformed.content)
        self.assertIn("not valid JSON", malformed.content)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 3)

    def test_the_auditor_native_rejects_a_submit_beside_a_failed_call(
        self,
    ) -> None:
        release, task = self._release(
            release_id="20261120120000_nativemixed",
            title="Native mixed calls",
        )
        client = _GateToolClient(
            [
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "bad-name",
                            "write_file",
                            json.dumps({"path": "x.py"}),
                        ),
                        ToolCall("audit-1", "submit_audit", PASS_AUDIT),
                    ),
                ),
                _submit_reply("audit-2", PASS_AUDIT),
            ],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 2)
        follow_up = client.audit_requests[1]
        results = {
            message.tool_call_id: message.content
            for message in follow_up
            if message.role == "tool"
        }
        self.assertIn("call failed", results["bad-name"])
        self.assertIn("unknown action", results["bad-name"])
        self.assertIn(
            "submit_audit was not recorded", results["audit-1"]
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 2)

    def test_the_auditor_native_asks_again_without_a_limit(self) -> None:
        release, task = self._release(
            release_id="20261120120000_nativereask",
            title="Native re-ask",
        )
        client = _GateToolClient(
            [ModelReply(PASS_AUDIT)] * 6
            + [_submit_reply("audit-1", PASS_AUDIT)],
            [_gate_agree_reply()],
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.audit_requests), 7)
        for request in client.audit_requests[1:]:
            correction = request[-1]
            self.assertEqual(correction.role, "user")
            self.assertIn(
                "not accepted while native tools are available",
                correction.content,
            )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")
        self.assertEqual(stored["audit"]["calls"], 7)

    def test_the_auditor_native_and_text_paths_record_the_same_result(
        self,
    ) -> None:
        payload = json.dumps(
            {
                "verdict": "fail",
                "summary": "Only a style issue remains.",
                "coverage": [
                    {
                        "requirement": "The widget is rendered",
                        "tasks": [0],
                        "acceptance": ["The widget is rendered"],
                        "evidence": "the repository test passed",
                    }
                ],
                "findings": [
                    {
                        "kind": "code_defect",
                        "severity": "minor",
                        "repo_id": "web",
                        "issue": "The widget import is unused",
                        "suggestion": "Remove the unused import",
                        "action": "none",
                    }
                ],
            }
        )
        text_release, text_task = self._release(
            release_id="20261120120000_textsame",
            title="Text same result",
        )
        text_client = ScriptedModelClient([payload, GATE_AGREE])
        text_passed = self._audit_with_results(
            text_release, text_task, text_client
        )
        native_release, native_task = self._release(
            release_id="20261120120000_nativesame",
            title="Native same result",
        )
        native_client = _GateToolClient(
            [_submit_reply("audit-1", payload)],
            [_gate_agree_reply("gate-1")],
        )
        native_passed = self._audit_with_results(
            native_release, native_task, native_client
        )

        self.assertTrue(text_passed)
        self.assertTrue(native_passed)
        text_stored = load_release(
            self.layout, str(text_release["id"])
        )
        native_stored = load_release(
            self.layout, str(native_release["id"])
        )
        assert text_stored is not None and native_stored is not None
        for field in ("verdict", "summary", "findings", "coverage"):
            self.assertEqual(
                text_stored["audit"][field],
                native_stored["audit"][field],
                field,
            )

    def test_the_audit_report_states_the_release_scope_it_judged(
        self,
    ) -> None:
        self._record_split(
            [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ]
        )
        release, task = self._split_release()
        client = ScriptedModelClient([PASS_AUDIT, GATE_AGREE])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(passed)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(
            stored["audit"]["scope"]["release"]["title"], "The billing core"
        )
        self.assertEqual(stored["status"], "ready")
        report = self.layout.artifact(
            f"docs/program/releases/{release['id']}/audit.md"
        ).read_text(encoding="utf-8")
        self.assertIn("## Release scope", report)
        self.assertIn(
            "Release 1 of 2: The billing core — accounts and invoices",
            report,
        )
        self.assertIn(
            "Billing reports — statements and exports", report
        )
        self.assertIn(
            "Later releases, in recorded order, out of scope for this "
            "release:",
            report,
        )
        self.assertIn("Bounded release scope.", AUDIT_PROMPT)
        self.assertIn(
            "never add it to the coverage matrix", AUDIT_PROMPT
        )
        self.assertIn(
            "not missing from", AUDIT_PROMPT
        )

    def test_an_unsplit_release_is_audited_as_the_whole_request(self) -> None:
        release, task = self._release()
        observation = _audit_observation(
            self.layout, self.project, release, [task]
        )
        self.assertEqual(
            json.loads(observation)["release"]["bounded_scope"], {}
        )
        client = ScriptedModelClient([PASS_AUDIT, GATE_AGREE])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(passed)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["scope"], {})
        report = self.layout.artifact(
            f"docs/program/releases/{release['id']}/audit.md"
        ).read_text(encoding="utf-8")
        self.assertIn("The whole recorded request.", report)

    def test_a_missing_part_of_the_audited_release_is_reported(self) -> None:
        self._record_split(
            [
                {
                    "title": "Billing reports",
                    "functionality": "statements and exports",
                }
            ]
        )
        release, task = self._split_release()
        gap = json.dumps(
            {
                "verdict": "fail",
                "summary": "The audited release is incomplete.",
                "findings": [
                    {
                        "kind": "requirement_gap",
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "Accounts cannot be settled",
                        "behavior": "The owner cannot settle an account.",
                        "action": "new_task",
                        "task": {
                            "title": "Settle an account",
                            "request": "The owner settles an account.",
                            "acceptance": [
                                "Settling an account leaves it settled."
                            ],
                            "repo_id": "web",
                        },
                    }
                ],
            }
        )
        client = ScriptedModelClient([gap, GATE_AGREE])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ), patch(
            "forgel.release_train._route_findings",
            return_value=True,
        ) as routed:
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertFalse(passed)
        routed_release = routed.call_args[0][4]
        self.assertEqual(
            routed_release["audit"]["scope"]["release"]["title"],
            "The billing core",
        )
        findings = routed.call_args[0][5]
        self.assertEqual(len(findings), 1)
        self.assertNotIn("Billing reports", findings[0]["issue"])

    def test_the_audit_diff_excludes_control_state(self) -> None:
        self.assertEqual(
            _audit_exclude(self.layout, self.layout.root),
            "program",
        )
        self.assertEqual(
            _audit_exclude(
                self.layout, self.layout.repo_path("web")
            ),
            "",
        )

    def test_the_audit_sees_the_diff_as_paged_context(self) -> None:
        release, task = self._release()
        diffs = {"web": "DIFF-BODY-MARKER\n" * 1_000}
        observation = _audit_observation(
            self.layout, self.project, release, [task], diffs
        )
        self.assertNotIn("DIFF-BODY-MARKER", observation)
        self.assertIn('"diff_chars"', observation)
        self.assertIn('"diff_pages"', observation)

    def test_the_audit_asks_again_when_a_reply_has_no_verdict(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            ["I need more context.", PASS_AUDIT, GATE_AGREE]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            "no audit verdict", client.requests[1][-1].content
        )

    def test_the_audit_reads_a_page_request_without_an_action(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            [
                json.dumps({"key": "observation", "page": 1}),
                PASS_AUDIT,
                GATE_AGREE,
            ]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertIn(
            "observation", client.requests[1][-1].content
        )

    def test_the_audit_retries_a_bad_reply_until_a_verdict(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            ["no verdict", "still no verdict", PASS_AUDIT, GATE_AGREE]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 4)

    def test_the_audit_resumes_the_model_with_stored_runs(self) -> None:
        release, task = self._release()
        units = patch(
            "forgel.release_train._run_program_units",
            return_value=("units-done", []),
        )
        e2e = patch(
            "forgel.release_train._run_program_e2e",
            return_value=("e2e-done", []),
        )
        with units as unit_mock, e2e as e2e_mock:
            failed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                _BrokenClient(),
                log=lambda _m: None,
                ledger=self.ledger,
            )
            self.assertFalse(failed)
            self.assertEqual(release["audit"]["phase"], "model")
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(unit_mock.call_count, 1)
        self.assertEqual(e2e_mock.call_count, 1)

    def test_the_audit_delegates_a_chunk_and_rechecks_its_findings(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "review_chunk",
                        "files": ["web:README.md"],
                    }
                ),
                json.dumps(
                    {
                        "findings": [
                            {
                                "kind": "code_defect",
                                "severity": "major",
                                "issue": "SUBAGENT-MARKER",
                            }
                        ]
                    }
                ),
                PASS_AUDIT,
                GATE_AGREE,
            ]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertGreaterEqual(len(client.requests), 3)
        self.assertIn(
            "README.md", client.requests[1][-1].content
        )
        self.assertIn(
            "SUBAGENT-MARKER", client.requests[2][-1].content
        )

    def _oversized_diff(self) -> str:
        blocks: list[str] = []
        for name, marker in (
            ("alpha.py", "ALPHA"),
            ("beta.py", "BETA"),
        ):
            body = "".join(
                f"+{marker} value {index} changes the behaviour here\n"
                for index in range(600)
            )
            blocks.append(
                f"diff --git a/{name} b/{name}\n"
                f"--- a/{name}\n+++ b/{name}\n"
                f"@@ -1,600 +1,600 @@\n"
                + body
            )
        return "\n".join(blocks)

    def test_an_oversized_audit_diff_is_split_among_review_subagents(
        self,
    ) -> None:
        release, task = self._release()
        diff = self._oversized_diff()
        settings = replace(self.settings, context_window=20_000)
        model = project_model_name(self.layout.control)
        chunks = _split_audit_diff(
            {"web": diff},
            _audit_chunk_tokens(20_000, model),
            model,
        )
        self.assertGreaterEqual(len(chunks), 2)
        responses = [
            json.dumps(
                {
                    "findings": [
                        {
                            "kind": "code_defect",
                            "severity": "minor",
                            "repo_id": "web",
                            "issue": f"SUBAGENT-FINDING-{index}",
                        }
                    ]
                }
            )
            for index in range(len(chunks))
        ]
        responses.extend(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "diff:web",
                        "page": 1,
                    }
                ),
                PASS_AUDIT,
                GATE_AGREE,
            ]
        )
        client = ScriptedModelClient(responses)
        with patch(
            "forgel.release_train._repo_diff",
            return_value=diff,
        ), patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(len(client.requests), len(chunks) + 3)
        scopes = " ".join(chunk["scope"] for chunk in chunks)
        self.assertIn("alpha.py", scopes)
        self.assertIn("beta.py", scopes)
        for index, chunk in enumerate(chunks):
            request = client.requests[index]
            self.assertEqual(request[0].content, AUDIT_PROMPT)
            self.assertIn(
                f"Chunk scope: {chunk['scope']}",
                request[1].content,
            )
            self.assertIn(chunk["text"][-80:], request[1].content)
        auditor = client.requests[len(chunks)]
        self.assertEqual(auditor[0].content, AUDIT_PROMPT)
        self.assertIn("evidence, not a verdict", auditor[1].content)
        self.assertIn("re-verify", auditor[1].content)
        for index in range(len(chunks)):
            self.assertIn(
                f"SUBAGENT-FINDING-{index}",
                auditor[1].content,
            )
        self.assertIn(
            "page 1/",
            client.requests[len(chunks) + 1][-1].content,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertEqual(stored["audit"]["verdict"], "pass")

    def test_the_audit_audits_directly_when_the_diff_fits(
        self,
    ) -> None:
        release, task = self._release()
        diff = (
            "diff --git a/README.md b/README.md\n"
            "--- a/README.md\n"
            "+++ b/README.md\n"
            "@@ -1 +1 @@\n"
            "-old\n"
            "+new\n"
        )
        settings = replace(self.settings, context_window=20_000)
        client = ScriptedModelClient([PASS_AUDIT, GATE_AGREE])
        with patch(
            "forgel.release_train._repo_diff",
            return_value=diff,
        ), patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 2)
        self.assertNotIn(
            "split it into chunks",
            client.requests[0][-1].content,
        )

    def test_audit_fit_measure_uses_one_third_and_one_half_of_capacity(
        self,
    ) -> None:
        model = project_model_name(self.layout.control)
        body = "".join(
            f"+line {index} changes the behaviour here\n"
            for index in range(2000)
        )
        text = "diff --git a/a.py b/a.py\n" + body
        tokens = count_tokens(text, model) + 4
        huge = "word " * 80_000
        # About one third or less always fits.
        self.assertTrue(
            _audit_diff_fits({"web": text}, tokens * 3, model, (huge,))
        )
        # Between one third and one half it fits only when the rest fits.
        between = tokens * 5 // 2
        self.assertTrue(
            _audit_diff_fits({"web": text}, between, model, ("",))
        )
        self.assertFalse(
            _audit_diff_fits({"web": text}, between, model, (huge,))
        )
        # Beyond one half is oversized regardless of the rest.
        self.assertFalse(
            _audit_diff_fits(
                {"web": text}, tokens * 2 - 1, model, ("",)
            )
        )

    def test_audit_uses_the_rest_of_its_material_in_the_fit_measure(
        self,
    ) -> None:
        release, task = self._release()
        body = "".join(
            f"+line {index} changes the widget behaviour\n"
            for index in range(800)
        )
        diff = "diff --git a/a.py b/a.py\n" + body
        model = project_model_name(self.layout.control)
        window = count_tokens(diff, model) * 5 // 2
        settings = replace(self.settings, context_window=window)
        with patch(
            "forgel.release_train._repo_diff",
            return_value=diff,
        ), patch(
            "forgel.release_train._audit_observation",
            return_value="obs " * window,
        ), patch(
            "forgel.release_train._run_chunk_reviews",
            return_value=[],
        ) as chunks, patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                settings,
                self.layout,
                self.project,
                release,
                [task],
                ScriptedModelClient([PASS_AUDIT, GATE_AGREE]),
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertTrue(chunks.called)

    def test_change_set_beyond_the_fit_measure_splits_into_several_chunks(
        self,
    ) -> None:
        model = project_model_name(self.layout.control)
        body = "".join(
            f"+line {index} changes the behaviour here\n"
            for index in range(800)
        )
        diff = (
            "base a..b\n\nStat:\n1 file changed\n\nDiff:\n"
            "diff --git a/a.py b/a.py\n" + body
        )
        window = count_tokens(diff, model) * 3 - 1
        chunks = _split_audit_diff(
            {"web": diff}, _audit_chunk_tokens(window, model), model
        )
        self.assertGreaterEqual(len(chunks), 2)
        combined = "\n".join(chunk["text"] for chunk in chunks)
        self.assertIn("base a..b", combined)
        for index in range(0, 800, 100):
            self.assertIn(f"+line {index} ", combined)
        for chunk in chunks:
            self.assertTrue(chunk["scope"].strip())

    def test_overlapping_chunk_findings_are_aggregated_into_one_set(
        self,
    ) -> None:
        evidence = [
            {
                "scope": "repository web; file a.py (diff lines 1-20)",
                "findings": [
                    {"kind": "code_defect", "issue": "FIRST-MARKER"}
                ],
            },
            {
                "scope": "repository web; file a.py (diff lines 15-40)",
                "findings": [
                    {"kind": "code_defect", "issue": "FIRST-MARKER"},
                    {"kind": "code_defect", "issue": "SECOND-MARKER"},
                ],
            },
        ]
        findings = _aggregate_findings(evidence)
        self.assertEqual(
            [finding["issue"] for finding in findings],
            ["FIRST-MARKER", "FIRST-MARKER", "SECOND-MARKER"],
        )
        message = _audit_chunk_message(evidence)
        self.assertIn("Aggregated reviewer subagent findings", message)
        self.assertIn("FIRST-MARKER", message)
        self.assertIn("SECOND-MARKER", message)
        self.assertIn("does not support", message)

    def test_chunk_findings_are_verified_against_the_full_change_set(
        self,
    ) -> None:
        release, task = self._release()
        diff = self._oversized_diff()
        settings = replace(self.settings, context_window=20_000)
        model = project_model_name(self.layout.control)
        chunks = _split_audit_diff(
            {"web": diff}, _audit_chunk_tokens(20_000, model), model
        )
        responses = [
            json.dumps(
                {
                    "findings": [
                        {
                            "kind": "code_defect",
                            "severity": "minor",
                            "repo_id": "web",
                            "issue": "SUPPORTED-MARKER",
                        },
                        {
                            "kind": "code_defect",
                            "severity": "minor",
                            "repo_id": "web",
                            "issue": "UNSUPPORTED-MARKER",
                        },
                    ]
                }
            )
        ]
        responses.extend(
            json.dumps({"findings": []}) for _ in range(len(chunks) - 1)
        )
        responses.extend(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "diff:web",
                        "page": 1,
                    }
                ),
                json.dumps(
                    {
                        "verdict": "fail",
                        "summary": (
                            "One finding was confirmed against the full "
                            "change set."
                        ),
                        "findings": [
                            {
                                "kind": "code_defect",
                                "severity": "minor",
                                "repo_id": "web",
                                "issue": "SUPPORTED-MARKER",
                                "evidence": (
                                    "Confirmed against the full change set: "
                                    "diff:web"
                                ),
                            }
                        ],
                        "coverage": [],
                    }
                ),
                GATE_AGREE,
            ]
        )
        client = ScriptedModelClient(responses)
        with patch(
            "forgel.release_train._repo_diff",
            return_value=diff,
        ), patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        auditor = client.requests[len(chunks)][1].content
        self.assertIn("SUPPORTED-MARKER", auditor)
        self.assertIn("UNSUPPORTED-MARKER", auditor)
        self.assertIn("evidence, not a verdict", auditor)
        self.assertIn("full change set", auditor)
        self.assertIn(
            "page 1/",
            client.requests[len(chunks) + 1][-1].content,
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        issues = [
            finding.get("issue")
            for finding in stored["audit"]["findings"]
        ]
        self.assertEqual(issues, ["SUPPORTED-MARKER"])
        self.assertNotIn(
            "UNSUPPORTED-MARKER", json.dumps(stored["audit"]["findings"])
        )

    def test_an_oversized_single_file_diff_splits_into_stated_chunks(
        self,
    ) -> None:
        block = (
            "diff --git a/big.py b/big.py\n"
            "--- a/big.py\n"
            "+++ b/big.py\n"
            "@@ -1,80 +1,80 @@\n"
            + "".join(
                f"+line {index} changes the widget behaviour\n"
                for index in range(80)
            )
        )
        model = project_model_name(self.layout.control)
        total = count_tokens(block, model)
        chunks = _split_audit_diff(
            {"web": block}, max(64, total // 4), model
        )
        self.assertGreaterEqual(len(chunks), 2)
        combined = ""
        for chunk in chunks:
            self.assertIn("repository web", chunk["scope"])
            self.assertIn("file big.py", chunk["scope"])
            self.assertIn("diff lines", chunk["scope"])
            self.assertIn("+line", chunk["text"])
            combined += chunk["text"]
        for index in range(80):
            self.assertIn(f"+line {index} ", combined)

    def test_split_line_chunks_may_overlap_one_boundary_line(
        self,
    ) -> None:
        model = project_model_name(self.layout.control)
        lines = [
            f"+line {index:02d} " + ("word " * 12) + "\n"
            for index in range(12)
        ]
        line_tokens = max(1, count_tokens(lines[0], model))
        pieces = _slice_lines(
            lines,
            line_tokens * 3 + max(1, line_tokens // 2),
            model,
        )
        self.assertGreaterEqual(len(pieces), 2)
        for (_, _, before), (_, _, after) in zip(pieces, pieces[1:]):
            self.assertEqual(
                before.splitlines()[-1],
                after.splitlines()[0],
            )
        for first, last, _ in pieces:
            self.assertLessEqual(first, last)

    def test_the_audit_reads_a_paged_context_page(self) -> None:
        release, task = self._release()
        items = [task]
        client = ScriptedModelClient(
            [
                json.dumps(
                    {
                        "action": "context_page",
                        "key": "observation",
                        "page": 1,
                    }
                ),
                PASS_AUDIT,
                GATE_AGREE,
            ]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                items,
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )
        self.assertTrue(passed)
        self.assertGreaterEqual(len(client.requests), 2)
        self.assertIn(
            "observation", client.requests[1][-1].content
        )

    def test_the_audit_keeps_third_party_changes_by_default(self) -> None:
        text = " ".join(AUDIT_PROMPT.split())
        self.assertIn("Changes outside the request", text)
        self.assertIn("The default is to keep it", text)
        self.assertIn(
            "the absence of a requirement in the request is not a "
            "justification for a rollback",
            text,
        )
        self.assertIn("contradicts an accepted product decision", text)
        self.assertIn(
            "breaks the code, a test, an existing behaviour or a contract",
            text,
        )
        self.assertIn(
            "a decision recorded in FORGEL.md is the owner's decision", text
        )

    def test_a_pass_contradicting_a_failing_recorded_check_is_returned(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(
            release,
            task,
            client,
            units=(
                "$ python3 -m unittest\nexit 1\nUNIT-FAILURE-OUTPUT",
                [("python3 -m unittest", 1, "UNIT-FAILURE-OUTPUT")],
            ),
        )

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        for request in client.requests:
            prompt = request[1].content
            self.assertIn('"run_results"', prompt)
            self.assertIn('"command": "python3 -m unittest"', prompt)
            self.assertIn('"exit_code": 1', prompt)
        self.assertIn(
            "UNIT-FAILURE-OUTPUT", client.requests[0][1].content
        )
        correction = client.requests[1][-1].content
        self.assertIn("failed with exit code 1", correction)
        self.assertIn("python3 -m unittest", correction)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(audit.get("calls"), 2)
        history = audit.get("verdict_gate_history") or []
        self.assertEqual(history[0]["decision"], "return")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        self.assertNotIn("reinvoked_for", audit)

    def test_an_e2e_exit_code_is_in_the_audit_context(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(
            release,
            task,
            client,
            e2e=(
                "$ python3 tests/e2e.py\nexit 2\nE2E-FAILURE-OUTPUT",
                [("python3 tests/e2e.py", 2, "E2E-FAILURE-OUTPUT")],
            ),
        )

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        for request in client.requests:
            prompt = request[1].content
            self.assertIn('"command": "python3 tests/e2e.py"', prompt)
            self.assertIn('"exit_code": 2', prompt)
        correction = client.requests[1][-1].content
        self.assertIn("program end-to-end check `python3 tests/e2e.py`", correction)
        self.assertIn("failed with exit code 2", correction)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(audit.get("calls"), 2)
        self.assertEqual(
            audit["verdict_gate_history"][0]["decision"], "return"
        )
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        self.assertNotIn("reinvoked_for", audit)

    def test_a_clean_run_asks_the_auditor_and_its_gate(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 2)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "pass")
        self.assertEqual(audit.get("calls"), 1)
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        self.assertNotIn("reinvoked_for", audit)
        self.assertEqual(stored.get("status"), "ready")

    def test_a_failing_verdict_is_not_reinvoked_for_failing_checks(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient([MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(
            release,
            task,
            client,
            units=(
                "$ python3 -m unittest\nexit 1\nUNIT-FAILURE-OUTPUT",
                [("python3 -m unittest", 1, "UNIT-FAILURE-OUTPUT")],
            ),
        )

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 2)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(len(audit.get("findings") or []), 1)
        self.assertEqual(audit.get("calls"), 1)
        self.assertNotIn("reinvoked_for", audit)

    def test_the_gate_reviews_a_pass_and_returns_it(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            [PASS_AUDIT, GATE_RETURN, MINOR_AUDIT, GATE_AGREE]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 4)
        self.assertIn(
            "Gate reason:", client.requests[2][-1].content
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        self.assertEqual(audit.get("calls"), 2)

    def test_a_pass_with_a_failing_check_is_returned_to_the_auditor(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(
            release,
            task,
            client,
            units=(
                "$ python3 -m unittest\nexit 1\nUNIT-FAILURE-OUTPUT",
                [("python3 -m unittest", 1, "UNIT-FAILURE-OUTPUT")],
            ),
        )

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn("failed with exit code 1", correction)
        self.assertIn("python3 -m unittest", correction)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        self.assertEqual(
            audit["verdict_gate_history"][0]["decision"], "return"
        )
        self.assertEqual(stored.get("status"), "ready")

    def test_an_incorrect_pass_is_not_published_when_never_corrected(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT])
        passed = self._audit_with_results(
            release,
            task,
            client,
            units=(
                "$ python3 -m unittest\nexit 1\nUNIT-FAILURE-OUTPUT",
                [("python3 -m unittest", 1, "UNIT-FAILURE-OUTPUT")],
            ),
        )

        self.assertFalse(passed)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        self.assertNotIn(
            stored.get("status"), {"ready", "tagged", "released"}
        )
        audit = stored.get("audit") or {}
        self.assertNotEqual(audit.get("verdict"), "pass")
        self.assertEqual(
            audit["verdict_gate_history"][0]["decision"], "return"
        )
        self.assertNotIn("v1.9.0", self._tags())

    def test_the_audit_report_states_gate_decision_and_reask_errors(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(
            release,
            task,
            client,
            e2e=(
                "$ python3 tests/e2e.py\nexit 2\nE2E-FAILURE-OUTPUT",
                [("python3 tests/e2e.py", 2, "E2E-FAILURE-OUTPUT")],
            ),
        )

        self.assertTrue(passed)
        report = self.layout.artifact(
            f"docs/program/releases/{release['id']}/audit.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("## Recorded check reconciliation", report)
        self.assertIn("- Verdict: fail", report)
        self.assertIn("The widget import is unused", report)
        self.assertIn("## Audit verdict gate", report)
        self.assertIn("- Decision: agree", report)
        self.assertIn("### Gate errors named on a re-ask", report)
        self.assertIn("Return 1 (returned pass)", report)
        self.assertIn("failed with exit code 2", report)

    def test_run_results_lists_every_recorded_command_exit_code(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient([PASS_AUDIT, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(
            release,
            task,
            client,
            units=(
                "$ api unit command\nexit 1\nAPI-UNIT-FAIL\n\n"
                "$ web unit command\nexit 2\nWEB-UNIT-FAIL",
                [("api unit command", 1, "API-UNIT-FAIL")],
            ),
            e2e=(
                "$ acceptance e2e command\nexit 3\nE2E-FAIL",
                [("acceptance e2e command", 3, "E2E-FAIL")],
            ),
        )

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        prompt = client.requests[0][1].content
        for marker in (
            '"command": "api unit command"',
            '"command": "web unit command"',
            '"command": "acceptance e2e command"',
            '"exit_code": 1',
            '"exit_code": 2',
            '"exit_code": 3',
        ):
            self.assertIn(marker, prompt)
        correction = client.requests[1][-1].content
        for marker in (
            "api unit command",
            "web unit command",
            "acceptance e2e command",
            "exit code 1",
            "exit code 2",
            "exit code 3",
        ):
            self.assertIn(marker, correction)

    def test_a_long_failed_command_reaches_the_auditor_first_and_tail(
        self,
    ) -> None:
        release, task = self._release()
        body = (
            "BEGIN-MARKER-"
            + "Q" * 9_000
            + "-MIDDLE-MARKER-"
            + "R" * 9_000
            + "-TAIL-MARKER"
        )
        total = command_output.page_count(body)
        self.assertGreater(total, 1)
        units_text = "$ python3 -m unittest\nexit 1\n" + body
        page_request = json.dumps(
            {
                "action": "context_page",
                "key": "output:unit:1",
                "page": total,
            }
        )
        client = ScriptedModelClient(
            [page_request, MINOR_AUDIT, GATE_AGREE]
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=(
                units_text,
                [("python3 -m unittest", 1, body)],
            ),
        ) as unit_mock, patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(passed)
        self.assertEqual(unit_mock.call_count, 1)
        prompt = client.requests[0][1].content
        first = command_output.page(body, 1)
        tail = command_output.page(body, total)
        self.assertIn(first, prompt)
        self.assertIn(tail, prompt)
        self.assertIn(f"{len(body)} chars", prompt)
        self.assertIn(f"{total} page(s)", prompt)
        self.assertIn('"output_key": "output:unit:1"', prompt)
        self.assertIn(f'"output_pages": {total}', prompt)
        self.assertIn(f'"tail_page": {total}', prompt)
        self.assertIn("context_page", prompt)
        self.assertNotIn("-MIDDLE-MARKER-", prompt)
        self.assertNotIn(body, prompt)
        page_reply = client.requests[1][-1].content
        self.assertIn(f"(page {total}/{total})", page_reply)
        self.assertIn(tail, page_reply)
        self.assertIn("-TAIL-MARKER", page_reply)

    def test_a_later_audit_pass_reaches_the_stored_tail_without_rerun(
        self,
    ) -> None:
        release, task = self._release()
        body = (
            "BEGIN-MARKER-"
            + "Q" * 9_000
            + "-MIDDLE-MARKER-"
            + "R" * 9_000
            + "-TAIL-MARKER"
        )
        total = command_output.page_count(body)
        tail = command_output.page(body, total)
        units_text = "$ python3 -m unittest\nexit 1\n" + body
        page_request = json.dumps(
            {
                "action": "context_page",
                "key": "output:unit:1",
                "page": total,
            }
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=(
                units_text,
                [("python3 -m unittest", 1, body)],
            ),
        ) as unit_mock, patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ) as e2e_mock:
            first = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                _BrokenClient(),
                log=lambda _m: None,
                ledger=self.ledger,
            )
            self.assertFalse(first)
            self.assertEqual(unit_mock.call_count, 1)
            client = ScriptedModelClient(
                [page_request, MINOR_AUDIT, GATE_AGREE]
            )
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(passed)
        self.assertEqual(unit_mock.call_count, 1)
        self.assertEqual(e2e_mock.call_count, 1)
        prompt = client.requests[0][1].content
        self.assertIn(command_output.page(body, 1), prompt)
        self.assertIn(tail, prompt)
        self.assertIn(f"{len(body)} chars", prompt)
        self.assertIn(f"{total} page(s)", prompt)
        self.assertIn(f'"tail_page": {total}', prompt)
        page_reply = client.requests[1][-1].content
        self.assertIn(f"(page {total}/{total})", page_reply)
        self.assertIn(tail, page_reply)

    def test_a_withheld_audit_tail_fails_the_audit_naming_it(self) -> None:
        release, task = self._release()
        body = (
            "BEGIN-MARKER-"
            + "Q" * 9_000
            + "-MIDDLE-MARKER-"
            + "R" * 9_000
            + "-TAIL-MARKER"
        )
        total = command_output.page_count(body)
        self.assertGreater(total, 1)
        units_text = "$ python3 -m unittest\nexit 1\n" + body
        client = ScriptedModelClient([])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=(
                units_text,
                [("python3 -m unittest", 1, body)],
            ),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ), patch(
            "forgel.release_train._audit_material",
            side_effect=lambda window: window.render(),
        ):
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertFalse(passed)
        self.assertEqual(client.requests, [])
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertIn("missing tail", str(audit.get("summary") or ""))
        self.assertIn(f"tail page {total} of {total}", str(audit.get("summary") or ""))
        self.assertNotIn(stored.get("status"), {"ready", "tagged", "released"})
        report = self.layout.artifact(
            f"docs/program/releases/{release['id']}/audit.md"
        ).read_text(encoding="utf-8")
        self.assertIn("missing tail", report)

    def test_a_pass_while_the_result_records_a_blocking_finding_is_returned(
        self,
    ) -> None:
        release, task = self._release()
        blocking_pass = json.dumps(
            {
                "verdict": "pass",
                "summary": "The release holds.",
                "findings": [
                    {
                        "kind": "requirement_gap",
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "The widget has no test",
                        "action": "new_task",
                        "task": {
                            "title": "Prove the widget renders",
                            "request": "The widget renders the saved value.",
                            "acceptance": [
                                "The rendered widget shows the value."
                            ],
                            "repo_id": "web",
                        },
                    }
                ],
            }
        )
        client = ScriptedModelClient(
            [blocking_pass, MINOR_AUDIT, GATE_AGREE]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn(
            "the verdict is pass while finding 1 is blocking (critical)",
            correction,
        )
        self.assertIn("The widget has no test", correction)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit["verdict_gate_history"][0]["decision"], "return")
        self.assertEqual(audit["verdict"], "fail")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")

    def test_a_pass_without_acceptance_evidence_is_returned(self) -> None:
        release, task = self._release()
        data = dict(task.get("result") or {})
        data["review"] = {"status": "fail", "summary": "the review failed"}
        update_task(self.layout, str(task["id"]), result=data)
        task = get_task(self.layout, str(task["id"])) or task
        client = ScriptedModelClient([PASS_AUDIT, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn(
            "acceptance criterion 'The widget is rendered'", correction
        )
        self.assertIn(f"of task {task['id']} has no evidence", correction)
        self.assertIn("the review is fail", correction)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit["verdict_gate_history"][0]["decision"], "return")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")

    def test_a_fail_stating_no_finding_is_returned(self) -> None:
        release, task = self._release()
        empty_fail = json.dumps(
            {"verdict": "fail", "summary": "Nothing is right.", "findings": []}
        )
        client = ScriptedModelClient([empty_fail, MINOR_AUDIT, GATE_AGREE])
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn(
            "the verdict is fail but the result states no finding", correction
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit["verdict_gate_history"][0]["decision"], "return")
        self.assertEqual(audit["verdict"], "fail")
        self.assertEqual(len(audit.get("findings") or []), 1)

    def test_a_fail_with_an_unsupported_finding_is_returned(self) -> None:
        release, task = self._release()
        unsupported = json.dumps(
            {
                "verdict": "fail",
                "summary": "The release fails.",
                "findings": [
                    {
                        "severity": "minor",
                        "repo_id": "web",
                        "issue": "",
                        "evidence": "",
                    }
                ],
            }
        )
        client = ScriptedModelClient(
            [unsupported, MINOR_AUDIT, GATE_AGREE]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 3)
        correction = client.requests[1][-1].content
        self.assertIn(
            "finding 1 states no concrete issue or evidence", correction
        )
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit["verdict_gate_history"][0]["decision"], "return")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")

    def test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit(
        self,
    ) -> None:
        release, task = self._release()
        client = ScriptedModelClient(
            ["no verdict"] * 8 + [PASS_AUDIT, GATE_AGREE]
        )
        passed = self._audit_with_results(release, task, client)

        self.assertTrue(passed)
        self.assertEqual(len(client.requests), 10)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "pass")
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")
        self.assertLessEqual(int(audit.get("calls") or 0), 9)

    def test_actions_and_text_deliver_the_same_gate_decision(self) -> None:
        units = (
            "$ python3 -m unittest\nexit 1\nUNIT-FAILURE-OUTPUT",
            [("python3 -m unittest", 1, "UNIT-FAILURE-OUTPUT")],
        )
        text_release, text_task = self._release(
            release_id="20261120120000_textgate",
            title="Text gate",
        )
        text_client = ScriptedModelClient(
            [PASS_AUDIT, MINOR_AUDIT, GATE_AGREE]
        )
        text_passed = self._audit_with_results(
            text_release, text_task, text_client, units=units
        )
        native_release, native_task = self._release(
            release_id="20261120120000_nativegate",
            title="Native gate",
        )
        native_client = _GateToolClient(
            [
                _submit_reply("audit-1", PASS_AUDIT),
                _submit_reply("audit-2", MINOR_AUDIT),
            ],
            [_gate_agree_reply("gate-1")],
        )
        native_passed = self._audit_with_results(
            native_release, native_task, native_client, units=units
        )

        self.assertTrue(text_passed)
        self.assertTrue(native_passed)
        self.assertEqual(len(text_client.requests), 3)
        self.assertEqual(len(native_client.audit_requests), 2)
        self.assertEqual(len(native_client.gate_requests), 1)
        text_stored = load_release(self.layout, str(text_release["id"]))
        native_stored = load_release(
            self.layout, str(native_release["id"])
        )
        assert text_stored is not None and native_stored is not None
        text_history = text_stored["audit"]["verdict_gate_history"]
        native_history = native_stored["audit"]["verdict_gate_history"]
        self.assertEqual(
            [entry["decision"] for entry in text_history],
            [entry["decision"] for entry in native_history],
        )
        self.assertEqual(
            text_history[0]["errors"], native_history[0]["errors"]
        )
        self.assertIn(
            "failed with exit code 1", text_history[0]["errors"][0]
        )
        self.assertEqual(
            text_stored["audit"]["verdict"], native_stored["audit"]["verdict"]
        )
        self.assertEqual(
            native_stored["audit"]["verdict_gate"]["decision"], "agree"
        )

    def test_helper_reviewers_give_the_same_decision_and_are_evidence_only(
        self,
    ) -> None:
        units = (
            "$ python3 -m unittest\nexit 1\nUNIT-FAILURE-OUTPUT",
            [("python3 -m unittest", 1, "UNIT-FAILURE-OUTPUT")],
        )
        direct_release, direct_task = self._release(
            release_id="20261120120000_directgate",
            title="Direct gate",
        )
        direct_client = ScriptedModelClient(
            [PASS_AUDIT, MINOR_AUDIT, GATE_AGREE]
        )
        direct_passed = self._audit_with_results(
            direct_release, direct_task, direct_client, units=units
        )

        help_release, help_task = self._release(
            release_id="20261120120000_helpgate",
            title="Helper gate",
        )
        help_client = ScriptedModelClient(
            [PASS_AUDIT, MINOR_AUDIT, GATE_AGREE]
        )
        helper_evidence = [
            {
                "scope": "web:alpha.py",
                "findings": [
                    {
                        "kind": "code_defect",
                        "severity": "critical",
                        "repo_id": "web",
                        "issue": "HELPER-FINDING-MARKER",
                    }
                ],
            }
        ]
        with patch(
            "forgel.release_train._repo_diff",
            return_value=self._oversized_diff(),
        ), patch(
            "forgel.release_train._run_chunk_reviews",
            return_value=helper_evidence,
        ), patch(
            "forgel.release_train._run_program_units",
            return_value=units,
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            helper_passed = audit_release(
                replace(self.settings, context_window=20_000),
                self.layout,
                self.project,
                help_release,
                [help_task],
                help_client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(direct_passed)
        self.assertTrue(helper_passed)
        direct_stored = load_release(
            self.layout, str(direct_release["id"])
        )
        help_stored = load_release(self.layout, str(help_release["id"]))
        assert direct_stored is not None and help_stored is not None
        direct_history = direct_stored["audit"]["verdict_gate_history"]
        help_history = help_stored["audit"]["verdict_gate_history"]
        self.assertEqual(
            direct_history[0]["errors"], help_history[0]["errors"]
        )
        self.assertEqual(
            direct_stored["audit"]["verdict"], help_stored["audit"]["verdict"]
        )
        help_findings = help_stored["audit"].get("findings") or []
        self.assertNotIn(
            "HELPER-FINDING-MARKER",
            json.dumps(help_findings),
        )
        self.assertIn(
            "HELPER-FINDING-MARKER",
            help_client.requests[0][1].content,
        )

    def test_the_release_record_reports_audit_gate_and_final_versions(
        self,
    ) -> None:
        release, _task = self._release()
        release["audit"] = {
            "verdict": "fail",
            "summary": "One style issue remains.",
            "findings": [
                {
                    "severity": "minor",
                    "kind": "code_defect",
                    "repo_id": "web",
                    "issue": "The widget import is unused",
                    "suggestion": "Remove the unused import",
                }
            ],
            "verdict_gate": {
                "decision": "agree",
                "reason": "The failed result is supported.",
                "errors": [],
            },
            "verdict_gate_history": [
                {
                    "decision": "return",
                    "reason": "The audit result contradicts the recorded evidence.",
                    "errors": [
                        "the verdict is pass while the required unit suite "
                        "check `python3 -m unittest` failed with exit code 1"
                    ],
                    "verdict": "pass",
                },
                {
                    "decision": "agree",
                    "reason": "The failed result is supported.",
                    "errors": [],
                    "verdict": "fail",
                },
            ],
        }
        release["versions_finalized"] = True
        release["version_replacements"] = [
            {
                "repo": "web",
                "path": "pyproject.toml",
                "from": "1.9.0-alpha.2",
                "to": "1.9.0",
            }
        ]
        record = _render_release_record(release)

        self.assertIn("## Release audit", record)
        self.assertIn("- Verdict: fail", record)
        self.assertIn("The widget import is unused", record)
        self.assertIn("- Gate decision: agree", record)
        self.assertIn("## Final versioning", record)
        self.assertIn("Gate errors named on a re-ask", record)
        self.assertIn("failed with exit code 1", record)
        self.assertIn("python3 -m unittest", record)
        self.assertIn("1.9.0-alpha.2 -> 1.9.0", record)
        self.assertIn("pyproject.toml", record)

    def test_fail_findings_are_routed_after_the_gate_agrees(self) -> None:
        release, task = self._release()
        client = ScriptedModelClient([FAIL_AUDIT, GATE_AGREE])
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ), patch(
            "forgel.release_train._route_findings",
            return_value=True,
        ) as routed:
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertFalse(passed)
        self.assertEqual(len(client.requests), 2)
        self.assertEqual(client.requests[0][0].content, AUDIT_PROMPT)
        self.assertEqual(
            client.requests[1][0].content, AUDIT_VERDICT_GATE_PROMPT
        )
        findings = routed.call_args[0][5]
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["issue"], "The widget has no test")
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(audit.get("calls"), 1)
        self.assertEqual(audit["verdict_gate"]["decision"], "agree")

    def test_stored_checks_are_in_context_on_resume_without_recheck(
        self,
    ) -> None:
        release, task = self._release()
        units = patch(
            "forgel.release_train._run_program_units",
            return_value=(
                "$ python3 -m unittest\nexit 1\nRESUMED-UNIT-FAIL",
                [("python3 -m unittest", 1, "RESUMED-UNIT-FAIL")],
            ),
        )
        e2e = patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        )
        with units as unit_mock, e2e as e2e_mock:
            failed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                _BrokenClient(),
                log=lambda _m: None,
                ledger=self.ledger,
            )
            self.assertFalse(failed)
            client = ScriptedModelClient([MINOR_AUDIT, GATE_AGREE])
            passed = audit_release(
                self.settings,
                self.layout,
                self.project,
                release,
                [task],
                client,
                log=lambda _m: None,
                ledger=self.ledger,
            )

        self.assertTrue(passed)
        self.assertEqual(unit_mock.call_count, 1)
        self.assertEqual(e2e_mock.call_count, 1)
        self.assertEqual(len(client.requests), 2)
        prompt = client.requests[0][1].content
        self.assertIn("RESUMED-UNIT-FAIL", prompt)
        self.assertIn('"exit_code": 1', prompt)
        stored = load_release(self.layout, str(release["id"]))
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "fail")
        self.assertEqual(audit.get("calls"), 1)
        self.assertNotIn("reinvoked_for", audit)

    def test_release_control_files_do_not_block_publishing(self) -> None:
        release, _task = self._release()
        repo = self.layout.repo_path("web")
        control = (
            repo / "docs/program/releases" / str(release["id"])
        )
        write_text(control / "plan.md", "plan\n")
        write_text(control / "release.json", "{}\n")
        write_text(repo / "product.py", "x = 1\n")
        dirty = _publish_dirty_paths(repo, release, set())
        prefix = f"docs/program/releases/{release['id']}/"
        self.assertNotIn(prefix + "plan.md", dirty)
        self.assertNotIn(prefix + "release.json", dirty)
        self.assertIn("product.py", dirty)

    def test_a_published_release_is_not_resumed(self) -> None:
        release, _task = self._release()
        release["status"] = "blocked"
        for data in (release.get("repos") or {}).values():
            data["status"] = "released"
        save_release(self.layout, release)

        with self.assertRaises(ValueError):
            resume_release(self.layout, str(release["id"]))

    def test_an_audit_error_does_not_consume_a_round(self) -> None:
        release, _task = self._release()
        release_id = str(release["id"])

        process_releases(
            self.settings,
            self.ledger,
            self.project,
            self.layout,
            ScriptedModelClient([]),
            log=lambda _m: None,
        )

        stored = load_release(self.layout, release_id)
        assert stored is not None
        audit = stored.get("audit") or {}
        self.assertEqual(audit.get("verdict"), "error")
        self.assertEqual(audit.get("rounds"), 0)
        self.assertEqual(audit.get("errors"), 1)
        self.assertNotEqual(stored.get("status"), "blocked")

    def test_repeated_audit_errors_do_not_block_the_release(self) -> None:
        release, _task = self._release()
        release_id = str(release["id"])

        for _ in range(20):
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                ScriptedModelClient([]),
                log=lambda _m: None,
            )

        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertNotEqual(stored.get("status"), "blocked")
        self.assertEqual(stored["audit"]["errors"], 20)

    def test_a_stale_release_copy_cannot_replace_a_newer_state(
        self,
    ) -> None:
        release, _task = self._release()
        release_id = str(release["id"])
        stale = load_release(self.layout, release_id)
        assert stale is not None
        newer = load_release(self.layout, release_id)
        assert newer is not None
        newer["plan_id"] = "plan-newer"
        save_release(self.layout, newer)
        stale["plan_id"] = "plan-stale"

        with self.assertRaises(ReleaseConflict):
            save_release(self.layout, stale)

        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertEqual(stored["plan_id"], "plan-newer")
        self.assertEqual(stored["revision"], newer["revision"])

    def test_sync_release_tasks_keeps_a_completed_task_in_the_plan(
        self,
    ) -> None:
        release, task = self._release()
        release_id = str(release["id"])
        update_task(
            self.layout,
            str(task["id"]),
            plan_id="plan-earlier",
        )
        stored = load_release(self.layout, release_id)
        assert stored is not None
        stored["plan_id"] = "plan-current"
        save_release(self.layout, stored)

        changed = sync_release_tasks(self.layout, stored)

        self.assertTrue(changed)
        updated = get_task(self.layout, str(task["id"]))
        assert updated is not None
        self.assertEqual(updated["status"], "done")
        self.assertEqual(updated["plan_id"], "plan-current")

    def test_a_replan_during_the_audit_stands_and_the_audit_is_dropped(
        self,
    ) -> None:
        release, task = self._release()
        release_id = str(release["id"])

        class ReplanningClient(ScriptedModelClient):
            def __init__(self, responses, replan) -> None:
                super().__init__(responses)
                self.replan = replan
                self.triggered = False

            def complete(self, messages, model=None):
                if not self.triggered:
                    self.triggered = True
                    self.replan()
                return super().complete(messages, model=model)

        def replan() -> None:
            fresh = load_release(self.layout, release_id)
            assert fresh is not None
            fresh["plan_id"] = "plan-replanned"
            fresh["audit"] = {
                "rounds": 0,
                "verdict": "",
                "summary": "",
                "report": "",
                "task_ids": [],
            }
            save_release(self.layout, fresh)

        client = ReplanningClient(
            [PASS_AUDIT, GATE_AGREE], replan
        )
        with patch(
            "forgel.release_train._run_program_units",
            return_value=("", []),
        ), patch(
            "forgel.release_train._run_program_e2e",
            return_value=("", []),
        ):
            process_releases(
                self.settings,
                self.ledger,
                self.project,
                self.layout,
                client,
                log=lambda _m: None,
            )

        stored = load_release(self.layout, release_id)
        assert stored is not None
        self.assertEqual(stored["plan_id"], "plan-replanned")
        self.assertEqual(stored["audit"]["rounds"], 0)
        kept = get_task(self.layout, str(task["id"]))
        assert kept is not None
        self.assertEqual(kept["status"], "done")


if __name__ == "__main__":
    unittest.main()
