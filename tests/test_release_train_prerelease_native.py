from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from forgel import prerelease, release_train
from forgel.config import Settings
from forgel.layout import ProjectLayout
from forgel.model import ModelReply, ScriptedModelClient, ToolCall
from forgel.program_manifest import set_entries, write_program

REPO_ROOT = Path(__file__).resolve().parents[1]

FINDINGS = [
    {
        "kind": "code_defect",
        "severity": "minor",
        "repo_id": "main",
        "issue": "the widget is never rendered",
        "suggestion": "render the widget",
    }
]

REPLACEMENTS = [
    {
        "repo": "main",
        "path": "__init__.py",
        "from": "0.2.0-alpha.1",
        "to": "0.2.0",
    },
    {
        "repo": "main",
        "path": "pyproject.toml",
        "from": "0.2.0-alpha.1",
        "to": "0.2.0",
    },
]


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


class NativeToolClient:
    """A tool-capable model double; the text path must never be used."""

    supports_tools = True
    answers_local = True

    def __init__(self, replies: list[ModelReply]) -> None:
        self.replies = list(replies)
        self.requests: list[list] = []
        self.tools: list[list] = []
        self.text_calls = 0

    def complete(self, messages, model=None):  # noqa: ANN001
        self.text_calls += 1
        raise AssertionError(
            "a native-capable model must not be served by the text path"
        )

    def complete_with_tools(
        self, messages, tools, model=None
    ):  # noqa: ANN001
        self.requests.append(list(messages))
        self.tools.append(list(tools))
        if not self.replies:
            raise AssertionError("no native reply left")
        return self.replies.pop(0)


def _report_findings_reply(call_id: str = "review-1") -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                "report_findings",
                json.dumps({"findings": FINDINGS}),
            ),
        ),
    )


def _replacements_reply(call_id: str = "finalize-1") -> ModelReply:
    return ModelReply(
        "",
        tool_calls=(
            ToolCall(
                call_id,
                "propose_replacements",
                json.dumps({"replacements": REPLACEMENTS}),
            ),
        ),
    )


def _tool_names(tools: list[dict]) -> list[str]:
    return [
        str(tool.get("function", {}).get("name") or "") for tool in tools
    ]


class ReleaseTrainPrereleaseNativeTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.home = Path(self._tmp.name) / "home"
        self.home.mkdir()
        self.repo = Path(self._tmp.name) / "fixture"
        self.repo.mkdir()
        (self.repo / "pyproject.toml").write_text(
            '[project]\nname = "fixture"\nversion = "0.1.0"\n',
            encoding="utf-8",
        )
        (self.repo / "__init__.py").write_text(
            'MIN_ENGINE_VERSION = "0.2.0-alpha.1"\n',
            encoding="utf-8",
        )
        (self.repo / ".forgel").mkdir()
        (self.repo / ".forgel" / "project.json").write_text(
            json.dumps({"repos": []}), encoding="utf-8"
        )
        _git(self.repo, "init", "-q", "-b", "main")
        _git(self.repo, "add", "-A")
        _git(
            self.repo,
            "-c",
            "user.name=T",
            "-c",
            "user.email=t@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        self.origin = Path(self._tmp.name) / "origin.git"
        _git(
            Path(self._tmp.name),
            "init",
            "--bare",
            "-q",
            "-b",
            "main",
            str(self.origin),
        )
        _git(self.repo, "remote", "add", "origin", str(self.origin))
        _git(self.repo, "push", "-q", "origin", "main")
        self.settings = Settings(
            home=self.home,
            registry_path=REPO_ROOT / "registry" / "recipes.json",
            templates_path=REPO_ROOT / "src" / "forgel" / "templates",
            jurisdiction_path=REPO_ROOT / "jurisdiction",
            qa_runtime="local",
        )
        self.layout = ProjectLayout.detect(self.repo)
        set_entries(
            self.layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": str(self.origin),
                    "depends_on": [],
                }
            ],
        )
        write_program(self.layout, "fixture", "")
        self.release: dict = {
            "id": "release",
            "title": "Release",
            "repos": {"main": {"planned_version": "0.2.0"}},
        }

    def _assigned_release(self) -> None:
        prerelease.assign(
            self.settings,
            self.layout,
            self.release,
            {"repo_id": "main", "release_id": "release"},
            log=lambda _m: None,
        )

    def _files(self) -> tuple[str, str]:
        return (
            (self.repo / "pyproject.toml").read_text(encoding="utf-8"),
            (self.repo / "__init__.py").read_text(encoding="utf-8"),
        )

    # --- release train role -------------------------------------------------

    def _subagent(
        self, client, release: dict | None = None
    ) -> str:
        messages = release_train._subagent_messages(
            "main:pyproject.toml", "diff text", native=True
        )
        return release_train._complete_review_subagent(
            self.layout,
            release or {"id": "release", "title": "Release"},
            messages,
            client,
        )

    def test_the_release_train_review_subagent_declares_only_its_action(
        self,
    ) -> None:
        client = NativeToolClient([_report_findings_reply()])
        raw = self._subagent(client)

        self.assertEqual(
            client.tools[0], release_train.AUDIT_REVIEW_DECLARATION.tool_specs()
        )
        self.assertEqual(
            _tool_names(client.tools[0]), ["report_findings", "context_page"]
        )
        self.assertEqual(json.loads(raw), {"findings": FINDINGS})
        self.assertEqual(client.text_calls, 0)

    def test_the_release_train_review_subagent_rejects_fixed_text(
        self,
    ) -> None:
        fixed = json.dumps({"findings": FINDINGS})
        client = NativeToolClient(
            [ModelReply(fixed), _report_findings_reply()]
        )
        raw = self._subagent(client)

        self.assertEqual(len(client.requests), 2)
        follow_up = client.requests[1]
        self.assertEqual(follow_up[-2].content, fixed)
        reminder = follow_up[-1]
        self.assertEqual(reminder.role, "user")
        self.assertIn(
            "not accepted while native tools are available", reminder.content
        )
        self.assertIn("report_findings", reminder.content)
        self.assertEqual(json.loads(raw), {"findings": FINDINGS})
        self.assertEqual(client.text_calls, 0)

    def test_the_release_train_review_subagent_asks_again_without_a_limit(
        self,
    ) -> None:
        fixed = json.dumps({"findings": FINDINGS})
        client = NativeToolClient(
            [ModelReply(fixed)] * 6 + [_report_findings_reply()]
        )
        raw = self._subagent(client)

        self.assertEqual(len(client.requests), 7)
        for request in client.requests[1:]:
            self.assertEqual(request[-1].role, "user")
            self.assertIn("report_findings", request[-1].content)
        self.assertEqual(json.loads(raw), {"findings": FINDINGS})
        self.assertEqual(client.text_calls, 0)

    def test_the_release_train_review_subagent_refuses_markup_and_unknown(
        self,
    ) -> None:
        markup = (
            '<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke '
            'name="report_findings"></｜｜DSML｜｜ invoke>'
            '</｜｜DSML｜｜ calls>'
        )
        client = NativeToolClient(
            [
                ModelReply(markup),
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "bad-call",
                            "write_file",
                            json.dumps({"path": "pyproject.toml"}),
                        ),
                    ),
                ),
                _report_findings_reply(),
            ]
        )
        raw = self._subagent(client)

        self.assertEqual(len(client.requests), 3)
        self.assertIn(
            "tool-call markup", client.requests[1][-1].content
        )
        failure = client.requests[2][-1]
        self.assertEqual(failure.role, "tool")
        self.assertEqual(failure.tool_call_id, "bad-call")
        self.assertIn("call failed", failure.content)
        self.assertIn("unknown action", failure.content)
        self.assertIn("write_file", failure.content)
        self.assertEqual(json.loads(raw), {"findings": FINDINGS})
        self.assertEqual(client.text_calls, 0)

    def test_the_release_train_review_subagent_text_fallback_matches_native(
        self,
    ) -> None:
        fixed = json.dumps({"findings": FINDINGS})
        text_client = ScriptedModelClient([fixed])
        text_raw = self._subagent(text_client)
        self.assertEqual(json.loads(text_raw), {"findings": FINDINGS})

        native_client = NativeToolClient([_report_findings_reply()])
        native_raw = self._subagent(native_client)
        self.assertEqual(
            json.loads(text_raw), json.loads(native_raw)
        )
        self.assertEqual(native_client.text_calls, 0)

    # --- prerelease role ----------------------------------------------------

    def test_the_prerelease_role_executes_the_structured_replacement(
        self,
    ) -> None:
        self._assigned_release()
        client = NativeToolClient([_replacements_reply()])
        prerelease.finalize_versions(
            self.settings,
            self.layout,
            {"id": "p", "name": "fixture"},
            self.release,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(
            client.tools[0], prerelease.PRERELEASE_DECLARATION.tool_specs()
        )
        self.assertEqual(
            _tool_names(client.tools[0]),
            ["propose_replacements", "context_page"],
        )
        self.assertEqual(
            client.requests[0][0].content,
            prerelease.FINALIZER_NATIVE_PROMPT,
        )
        text, init = self._files()
        self.assertIn('version = "0.2.0"', text)
        self.assertIn('MIN_ENGINE_VERSION = "0.2.0"', init)
        self.assertTrue(self.release.get("versions_finalized"))
        self.assertEqual(
            self.release.get("version_replacements"), REPLACEMENTS
        )
        self.assertEqual(client.text_calls, 0)

    def test_the_prerelease_role_rejects_fixed_text_and_asks_again(
        self,
    ) -> None:
        self._assigned_release()
        fixed = json.dumps({"replacements": REPLACEMENTS})
        client = NativeToolClient(
            [ModelReply(fixed), _replacements_reply()]
        )
        prerelease.finalize_versions(
            self.settings,
            self.layout,
            {"id": "p", "name": "fixture"},
            self.release,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(len(client.requests), 2)
        follow_up = client.requests[1]
        self.assertEqual(follow_up[-2].content, fixed)
        self.assertEqual(follow_up[-1].role, "user")
        self.assertIn(
            "must be called as a declared tool", follow_up[-1].content
        )
        self.assertTrue(self.release.get("versions_finalized"))
        self.assertEqual(client.text_calls, 0)

    def test_the_prerelease_role_text_answer_performs_no_action(self) -> None:
        self._assigned_release()
        before = self._files()
        fixed = json.dumps({"replacements": REPLACEMENTS})
        client = NativeToolClient([ModelReply(fixed)])
        with self.assertRaises(AssertionError):
            prerelease.finalize_versions(
                self.settings,
                self.layout,
                {"id": "p", "name": "fixture"},
                self.release,
                client,
                log=lambda _m: None,
            )

        self.assertEqual(self._files(), before)
        self.assertFalse(self.release.get("versions_finalized"))
        self.assertEqual(len(client.requests), 2)
        self.assertIn(
            "must be called as a declared tool",
            client.requests[1][-1].content,
        )
        self.assertEqual(client.text_calls, 0)

    def test_the_prerelease_role_asks_again_without_a_limit(self) -> None:
        self._assigned_release()
        fixed = json.dumps({"replacements": REPLACEMENTS})
        client = NativeToolClient(
            [ModelReply(fixed)] * 6 + [_replacements_reply()]
        )
        prerelease.finalize_versions(
            self.settings,
            self.layout,
            {"id": "p", "name": "fixture"},
            self.release,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(len(client.requests), 7)
        self.assertTrue(self.release.get("versions_finalized"))
        self.assertEqual(client.text_calls, 0)

    def test_the_prerelease_role_refuses_markup_and_unknown_action(
        self,
    ) -> None:
        self._assigned_release()
        fixed = json.dumps({"replacements": REPLACEMENTS})
        markup = (
            '<｜｜DSML｜｜ calls><｜｜DSML｜｜ invoke '
            'name="propose_replacements"></｜｜DSML｜｜ invoke>'
            '</｜｜DSML｜｜ calls>'
        )
        client = NativeToolClient(
            [
                ModelReply(markup),
                ModelReply(
                    "",
                    tool_calls=(
                        ToolCall(
                            "bad-call",
                            "write_file",
                            json.dumps({"path": "pyproject.toml"}),
                        ),
                    ),
                ),
                _replacements_reply(),
            ]
        )
        prerelease.finalize_versions(
            self.settings,
            self.layout,
            {"id": "p", "name": "fixture"},
            self.release,
            client,
            log=lambda _m: None,
        )

        self.assertEqual(len(client.requests), 3)
        self.assertIn("tool-call markup", client.requests[1][-1].content)
        failure = client.requests[2][-1]
        self.assertEqual(failure.role, "tool")
        self.assertEqual(failure.tool_call_id, "bad-call")
        self.assertIn("call failed", failure.content)
        self.assertIn("unknown action", failure.content)
        self.assertIn("write_file", failure.content)
        text, init = self._files()
        self.assertIn('version = "0.2.0"', text)
        self.assertIn('MIN_ENGINE_VERSION = "0.2.0"', init)
        self.assertEqual(self.release.get("version_replacements"), REPLACEMENTS)
        self.assertEqual(client.text_calls, 0)

    def test_the_prerelease_role_text_fallback_reaches_the_same_state(
        self,
    ) -> None:
        self._assigned_release()
        client = ScriptedModelClient(
            [json.dumps({"replacements": list(REPLACEMENTS)})]
        )
        prerelease.finalize_versions(
            self.settings,
            self.layout,
            {"id": "p", "name": "fixture"},
            self.release,
            client,
            log=lambda _m: None,
        )

        text, init = self._files()
        self.assertIn('version = "0.2.0"', text)
        self.assertIn('MIN_ENGINE_VERSION = "0.2.0"', init)
        self.assertTrue(self.release.get("versions_finalized"))
        self.assertEqual(
            self.release.get("version_replacements"), REPLACEMENTS
        )


if __name__ == "__main__":
    unittest.main()
