"""Independent review for coding tasks.

The reviewer gets a clean context: the task's explicit requirements, the diff
the agent committed, the QA verdict and the assumptions. It does not see the
agent's self-justification and it cannot modify the repository. A failed review
fails the task; a passing review is the last stage and completes it.

The owner's confirmation of a finished task is a record, not a gate: it writes
who confirmed it, when and with what note into the task and the ledger.
"""

from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Mapping

from .artifacts import write_text
from . import (
    activity,
    command_output,
    contract,
    git_ops,
    prerelease,
    specs,
    verdict_gate,
)
from .config import Settings
from .context_window import ContextWindow, Item
from .instructions import instruction_context
from .layout import ProjectLayout
from .ledger import Ledger
from .model_output import json_objects, looks_like_tool_markup
from .model import (
    ModelClient,
    ModelError,
    ModelMessage,
    project_model_name,
)
from .native_tools import (
    DECISION_TOOL_MARKUP_INSTRUCTION,
    Action,
    ActionDeclaration,
)
from .program_manifest import entries as manifest_entries
from .project_config import ConfigError, load_project_config
from .release_train import load_release
from .runtime_model import process_model
from .repo_tools import (
    RESEARCH_ACTIONS,
    RepoActionError,
    execute_repo_action,
)
from .session_context import budget_for
from .task_qa import TaskQAResult, run_task_qa
from .tasks import (
    attempt_number,
    commit_control,
    get_task,
    list_tasks,
    release_control_paths,
    task_control_paths,
    update_task,
)

MAX_DIFF_CHARS = 16_000
MAX_FILE_CHARS = 12_000
MAX_QA_CHARS = 2_000
REMOVAL_REASONS = {"removed", "replaced", "wrong"}
REVIEW_ACTION_NAMES = RESEARCH_ACTIONS | {"context_page"}
PUSH_RETRY_SECONDS = 60
TEST_PATH = re.compile(
    r"(^|/)(tests?|spec|__tests__)/"
    r"|(^|/)test_[^/]+\.(py|js|ts|tsx|jsx|mjs)$"
    r"|_test\.(py|js|ts|tsx|jsx|mjs)$"
    r"|\.(test|spec)\.(js|ts|tsx|jsx|mjs)$"
)
TEST_FUNCTION = re.compile(
    r"^-\s*(async\s+)?def\s+test_\w+"
    r"|^-\s*(it|test)\s*\("
)


@dataclass(frozen=True)
class ReviewResult:
    status: str  # pass | fail | skipped | error
    summary: str
    report: str = ""
    requirements: list[dict[str, Any]] = field(default_factory=list)
    blocking: list[str] = field(default_factory=list)
    output: str = ""
    verdict_gate: dict[str, Any] = field(default_factory=dict)
    verdict_gate_history: list[dict[str, Any]] = field(
        default_factory=list
    )
    returned: dict[str, Any] = field(default_factory=dict)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _cap(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    return (
        text[:limit]
        + f"\n... [truncated, {len(text)} chars; read the full file "
        "with read_file]"
    )


def _repo(layout: ProjectLayout, task: Mapping[str, Any]) -> tuple[str, Path]:
    repo_id = str(task.get("repo_id") or "")
    if not repo_id:
        from .program_manifest import entries

        repos = entries(layout)
        if len(repos) == 1:
            repo_id = str(repos[0]["id"])
    if not repo_id:
        return "", layout.root
    return repo_id, layout.repo_path(repo_id)


def _attributed(task: Mapping[str, Any]) -> tuple[list[str], list[str]]:
    """Files and commits attributed to this task across attempts."""

    result = dict(task.get("result") or {})
    files = [
        str(item) for item in (result.get("files_changed") or [])
    ]
    git = result.get("git") if isinstance(result.get("git"), dict) else {}
    commits = [str(item) for item in (git.get("commits") or [])]
    legacy = str(git.get("commit") or "")
    if legacy and legacy not in commits:
        commits.append(legacy)
    return files, commits


@dataclass(frozen=True)
class OwnChange:
    """The change a task's own work made, and the files it touched."""

    files: list[str] = field(default_factory=list)
    diff: str = ""

    @property
    def empty(self) -> bool:
        return not self.files


def _commit_paths(repo: Path, commits: list[str]) -> list[str] | None:
    """The paths these commits changed, in order.

    ``None`` means the commits cannot be read in this repository, so the
    recorded attribution is all that is left of the task's own work.
    """

    paths: list[str] = []
    for commit in commits:
        if not _git_ok(
            repo, ["rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}"]
        ):
            return None
        names = _git_output(
            repo, ["show", "--format=", "--name-only", "--no-renames", commit]
        )
        for line in names.splitlines():
            path = line.strip()
            if path and path not in paths:
                paths.append(path)
    return paths


def _range_holds_other_work(
    repo: Path, base: str, commits: list[str], files: set[str]
) -> bool:
    """True when a range over these commits cannot show this task's change.

    Another task's commit inside the range changes the same file, or the range
    holds none of this task's own commits, so comparing its two ends would
    describe work this task did not do.
    """

    attributed = [sha.strip() for sha in commits if sha.strip()]
    spanned = _git_output(
        repo, ["rev-list", f"{base}..{commits[-1]}"]
    ).split()
    if not spanned:
        # Neither end of the range is this task's own commit, so the two
        # ends cannot be compared as its change.
        return True
    for sha in spanned:
        if any(sha == item or sha.startswith(item) for item in attributed):
            continue
        touched = _commit_paths(repo, [sha])
        if touched is None or files & set(touched):
            return True
    return False


def _own_diff(repo: Path, commits: list[str], files: list[str]) -> str:
    """What this task's own commits did to the files they touched."""

    base = _git_output(repo, ["rev-parse", f"{commits[0]}^"]).strip()
    if base and not _range_holds_other_work(
        repo, base, commits, set(files)
    ):
        # Only this task's commits reached these files inside the range, so
        # their final state is the net change of its own work. Reviewing the
        # net change keeps a change reverted in a later attempt out of it.
        text = _git_output(
            repo,
            [
                "diff",
                "--no-color",
                "--no-renames",
                f"{base}..{commits[-1]}",
                "--",
                *files,
            ],
        ).strip()
        return text or "No net product changes in the attributed commits."
    # Another task's work inside the range reached the same files, or the
    # range cannot be compared at all. A range over it would carry changes
    # this task did not make, so its own commits are shown one by one.
    parts: list[str] = []
    for commit in commits:
        text = _git_output(
            repo,
            ["show", "--format=", "--no-renames", commit, "--", *files],
        ).strip()
        if text:
            parts.append(text)
    return (
        "\n".join(parts).strip()
        or "No product changes in the attributed commits."
    )


def own_change(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> OwnChange:
    """The change this task's own work made, and nothing else.

    Only the files and commits attributed to this task are read, so work
    another task recorded before or between its own commits is never part of
    the change, of its file list or of what the task is reported for.
    """

    _repo_id, repo = _repo(layout, task)
    recorded, commits = _attributed(task)
    if not (repo / ".git").exists():
        return OwnChange([], "The repository has no git history.")
    if not commits:
        return OwnChange(
            list(recorded),
            "No product commits were attributed to this task. The change may "
            "already exist in the repository; inspect the current files.",
        )
    files = _commit_paths(repo, commits)
    if files is None:
        files = list(recorded)
    if not files:
        return OwnChange([], "No product changes in the attributed commits.")
    return OwnChange(files, _own_diff(repo, commits, files))


def _commit_series(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> str:
    """Each attributed commit in order, so a superseded change is visible."""

    _repo_id, repo = _repo(layout, task)
    files, commits = _attributed(task)
    if not commits:
        return "No product commits were attributed to this task."
    files = own_change(layout, task).files or files
    parts: list[str] = []
    for commit in commits:
        subject = _git_output(
            repo, ["show", "-s", "--format=%h %s", commit]
        ).strip()
        command = ["show", "--format=", "--no-renames", commit]
        if files:
            command += ["--", *files]
        text = _git_output(repo, command).strip()
        parts.append(
            f"### {subject or commit}\n{text or '(no diff)'}"
        )
    return "\n\n".join(parts)


def _reference_text(path: Path) -> str:
    try:
        # A source file may hold bytes that are not valid UTF-8; the
        # reference text must still be readable for the review.
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    return _cap(text, MAX_FILE_CHARS)


def _current_files_text(
    layout: ProjectLayout,
    task: Mapping[str, Any],
    files: list[str] | None = None,
) -> str:
    _repo_id, repo = _repo(layout, task)
    if files is None:
        files = own_change(layout, task).files
    if not files:
        files = [
            name for name in ("README.md",) if (repo / name).is_file()
        ]
    parts: list[str] = []
    for relative in files:
        path = (repo / relative).resolve()
        try:
            path.relative_to(repo.resolve())
        except ValueError:
            continue
        text = _reference_text(path)
        if text:
            parts.append(f"--- {relative} ---\n{text}")
    return "\n\n".join(parts) or "(no relevant files)"


def _commit_evidence(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> str:
    _repo_id, repo = _repo(layout, task)
    files, commits = _attributed(task)
    lines: list[str] = []
    for commit in commits:
        text = _git_output(
            repo, ["show", "-s", "--format=fuller", commit]
        ).strip()
        if text:
            lines.append(text)
    if not commits:
        for relative in files or ["README.md"]:
            text = _git_output(
                repo,
                ["log", "-1", "--format=fuller", "--", relative],
            ).strip()
            if text:
                lines.append(f"--- {relative} ---\n{text}")
    return "\n\n".join(lines) or "(no commit evidence)"


def task_diff(layout: ProjectLayout, task: Mapping[str, Any]) -> str:
    """The change this task's own work made, and nothing else."""

    return own_change(layout, task).diff


def _git_output(
    repo: Path, args: list[str]
) -> str:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=str(repo),
            capture_output=True,
            text=True,
            errors="replace",
            timeout=3_600.0,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return completed.stdout if completed.returncode == 0 else ""


def _git_ok(repo: Path, args: list[str]) -> bool:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=str(repo),
            capture_output=True,
            text=True,
            errors="replace",
            timeout=3_600.0,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return completed.returncode == 0


def _test_still_exists(repo: Path, label: str) -> bool:
    """True when the removed test is present at HEAD (for example restored)."""

    kind, _, value = label.partition(":")
    if kind == "file":
        path = value.strip()
        return bool(path) and (
            (repo / path).exists()
            or _git_ok(repo, ["cat-file", "-e", f"HEAD:{path}"])
        )
    line = value.strip()
    match = re.search(r"def\s+(test_\w+)", line)
    if match:
        pattern = f"def {match.group(1)}"
    else:
        match = re.search(
            r"(?:it|test)\s*\(\s*['\"]([^'\"]+)['\"]", line
        )
        if not match:
            return False
        pattern = match.group(1)
    return _git_ok(
        repo, ["grep", "-q", "-F", "-e", pattern, "HEAD", "--", "."]
    )


def detected_test_removals(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> list[str]:
    """Deleted test files and removed test functions in the committed diff."""

    _repo_id, repo = _repo(layout, task)
    if not (repo / ".git").exists():
        return []
    files, commits = _attributed(task)
    names = ""
    patch = ""
    if commits:
        # The same own change the review reads, so a test removed by the
        # task's own commit is seen whether or not it was recorded.
        files = own_change(layout, task).files or files
        for commit in commits:
            command = [
                "show", "--format=", "--name-status", "--no-renames", commit
            ]
            if files:
                command += ["--", *files]
            names += _git_output(repo, command)
            command = ["show", "--format=", "--no-renames", commit]
            if files:
                command += ["--", *files]
            patch += _git_output(repo, command)
    else:
        # Tasks created before attribution existed.
        result = dict(task.get("result") or {})
        git = result.get("git") if isinstance(result.get("git"), dict) else {}
        base = str(git.get("base") or "")
        head = str(git.get("head") or "")
        if base and head and base != head:
            names = _git_output(
                repo, ["diff", "--name-status", f"{base}..{head}"]
            )
            patch = _git_output(repo, ["diff", f"{base}..{head}"])
        elif head:
            names = _git_output(
                repo, ["show", "--format=", "--name-status", head]
            )
            patch = _git_output(repo, ["show", "--format=", head])
        else:
            return []
    labels: list[str] = []
    for line in names.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].startswith("D"):
            path = parts[-1].strip()
            if TEST_PATH.search(path):
                labels.append(f"file:{path}")
    for line in patch.splitlines():
        if line.startswith("---"):
            continue
        if TEST_FUNCTION.match(line):
            labels.append(f"line:{line[1:].strip()[:100]}")
    return [
        label
        for label in dict.fromkeys(labels)
        if not _test_still_exists(repo, label)
    ]


def test_removals(task: Mapping[str, Any]) -> list[dict[str, str]]:
    result = dict(task.get("result") or {})
    removals: list[dict[str, str]] = []
    for item in result.get("test_removals") or []:
        if not isinstance(item, dict):
            continue
        test = str(item.get("test", "")).strip()
        reason = str(item.get("reason", "")).strip().lower()
        replacement = str(item.get("replacement", "")).strip()
        if test and reason in REMOVAL_REASONS:
            removals.append(
                {
                    "test": test,
                    "reason": reason,
                    "replacement": replacement,
                }
            )
    return removals


def _failed_check_entries(
    task: Mapping[str, Any],
) -> list[dict[str, Any]]:
    """The task's failed checks with their complete stored output."""

    result = dict(task.get("result") or {})
    qa = result.get("qa") if isinstance(result.get("qa"), Mapping) else {}
    entries: list[dict[str, Any]] = []
    for position, item in enumerate(qa.get("checks") or [], 1):
        if not isinstance(item, Mapping):
            continue
        verdict = str(item.get("verdict") or "").strip().lower()
        exit_code = item.get("exit_code")
        if verdict == "fail":
            failed = True
        elif verdict in {"pass", "review", "skipped"}:
            failed = False
        else:
            try:
                failed = exit_code is not None and int(exit_code) != 0
            except (TypeError, ValueError):
                failed = False
        if not failed:
            continue
        output = str(item.get("output") or "")
        command = str(
            item.get("command") or item.get("criterion") or "check"
        )
        criterion = str(item.get("criterion") or command)
        key = f"check-output:{position}"
        title = (
            f"the output of failed check {criterion!r} "
            f"(command {command!r}, exit "
            f"{exit_code if exit_code is not None else 'unknown'})"
        )
        entries.append(
            {
                "key": key,
                "title": title,
                "output": output,
                "command": command,
                "criterion": criterion,
                "exit_code": exit_code,
            }
        )
    return entries


def _review_check_window(
    task: Mapping[str, Any],
) -> tuple[ContextWindow, list[dict[str, Any]]]:
    entries = _failed_check_entries(task)
    window = ContextWindow(
        [
            Item(entry["key"], entry["title"], entry["output"])
            for entry in entries
        ]
    )
    return window, entries


def _review_material_text(window: ContextWindow) -> str:
    keys = window.keys()
    if not keys:
        return "- none"
    return "\n\n".join(window.section(key) for key in keys)


def _review_missing_outputs(
    entries: list[dict[str, Any]], material: str
) -> list[str]:
    missing: list[str] = []
    for entry in entries:
        output = str(entry.get("output") or "")
        if not command_output.tail_withheld(output, material):
            continue
        missing.append(
            command_output.missing_tail_message(
                role="task reviewer material",
                kind=f"failed check {entry['criterion']!r}",
                command=str(entry["command"]),
                exit_code=(
                    entry["exit_code"]
                    if entry["exit_code"] is not None
                    else "unknown"
                ),
                output=output,
            )
        )
    return missing


def _review_page_text(
    window: ContextWindow, key: Any, page: Any
) -> str:
    name = str(key or "")
    try:
        number = int(page or 1)
    except (TypeError, ValueError):
        number = 0
    try:
        return window.read(name, number)
    except (KeyError, ValueError) as exc:
        return f"cannot read that failed check output page: {exc}"


def _review_prompt(
    layout: ProjectLayout,
    task: Mapping[str, Any],
    process_role: str = "reviewer",
    note: str = "",
    check_window: ContextWindow | None = None,
) -> str:
    requirements = "\n".join(
        f"- {item}" for item in task.get("requirements", [])
    ) or "- none"
    acceptance = "\n".join(
        f"- {item}" for item in task.get("acceptance", [])
    ) or "- none"
    constraints = "\n".join(
        f"- {item}" for item in task.get("constraints", [])
    ) or "- none"
    assumptions = "\n".join(
        f"- {item}" for item in task.get("assumptions", [])
    ) or "- none"
    spec_ref = str(task.get("spec") or "").strip()
    spec_text = ""
    if spec_ref:
        try:
            spec_text = layout.artifact(spec_ref).read_text(
                encoding="utf-8"
            )
        except OSError:
            spec_text = ""
    if spec_text:
        spec_text = contract.without_affected_files(spec_text)
    if spec_text:
        requirements = "- see the task specification below"
        acceptance = "- see the task specification below"
        constraints = "- see the task specification below"
        assumptions = "- see the task specification below"
    spec_section = (
        f"\nTask specification (`{spec_ref}`):\n{spec_text}\n"
        if spec_text
        else ""
    )
    result = dict(task.get("result") or {})
    qa = result.get("qa") if isinstance(result.get("qa"), dict) else {}
    change = own_change(layout, task)
    _attributed_files, attributed_commits = _attributed(task)
    files = ", ".join(change.files) or "none"
    commits = ", ".join(
        f"`{item}`" for item in attributed_commits
    ) or "none"
    own_change_note = (
        "This task has no change of its own. Review it as an empty change: "
        "judge the requirements against the current state, and do not "
        "attribute work other tasks recorded to this task."
        if change.empty
        else "The change reviewed here is this task's own work only. Work "
        "other tasks recorded before it or between its commits is not part "
        "of it and must not fail it; a change inside it that the "
        "requirements do not ask for is blocking, and the finding names the "
        "file that carries it."
    )
    _repo_id, repo = _repo(layout, task)
    instructions = instruction_context(
        layout, [_repo_id] if _repo_id else None
    )
    worktree = (
        _git_output(repo, ["status", "--porcelain"]).strip()
        or "clean"
    )
    check_lines = (
        "\n".join(
            f"- {item.get('criterion')}: {item.get('verdict')}"
            + (
                f" (exit {item.get('exit_code')})"
                if item.get("exit_code") is not None
                else " (review-only)"
            )
            for item in (qa.get("checks") or [])
        )
        or "- none"
    )
    window = (
        check_window
        if check_window is not None
        else _review_check_window(task)[0]
    )
    failed_output = _review_material_text(window)
    detected = "\n".join(
        f"- {item}"
        for item in detected_test_removals(layout, task)
    ) or "- none"
    justifications = "\n".join(
        f"- {item['test']}: {item['reason']}"
        + (f" -> {item['replacement']}" if item["replacement"] else "")
        for item in test_removals(task)
    ) or "- none"
    escalated_text = "\n".join(
        f"- {item.get('path')} — "
        f"{item.get('reason') or 'not related to the task'}"
        for item in (result.get("escalated") or [])
        if isinstance(item, dict) and item.get("path")
    ) or "- none"
    note_section = (
        "\nA previous review verdict is under dispute. The controlling "
        "agent's note:\n"
        f"{note.strip()}\n"
        "Re-examine the attributed diff against the requirements. Do not "
        "repeat a verdict without checking it, and do not waive a real "
        "defect.\n"
        if note.strip()
        else ""
    )
    return f"""Project and repository instructions:
{instructions or "- none"}

Runtime process and role:
{process_model(layout, {}, role=process_role)}

TASK: {task.get('title', task.get('id'))}
{contract.digest(layout, task)}
{spec_section}{note_section}
Requirements:
{requirements}

Acceptance criteria:
{acceptance}

Constraints:
{constraints}

Assumptions recorded:
{assumptions}

Files attributed to this task: {files}
Commits attributed to this task: {commits}
Scope of the reviewed change: {own_change_note}
Worktree (the repository as a whole; see the attributed change above): {worktree}
Escalated changes (unrelated to this task; left uncommitted for the planner,
not part of the committed diff):
{escalated_text}
QA verdict: {qa.get('status', 'not run')} ({qa.get('runtime', 'n/a')})

Acceptance checks:
{check_lines}

Failed check output:
{failed_output}

Test removals detected in the attributed commits:
{detected}
Developer justifications:
{justifications}
Allowed reasons: "removed" (the scenario is gone), "replaced" (behavior
changed; the replacement must exist in the attributed change), "wrong"
(incorrect or duplicate test). An unjustified removal is a blocking defect.

Net change of the attributed work (this task's own commits only: the final
state from the parent of the first attributed commit through the last one,
or the task's own commits when other work between them reached these files;
an empty change means this task has no change of its own):
{_cap(change.diff, MAX_DIFF_CHARS)}

Commit series (history; a later commit may revert an earlier one, and the net
change above is the final state):
{_cap(_commit_series(layout, task), MAX_DIFF_CHARS)}

Current relevant files:
{_cap(_current_files_text(layout, task, change.files), MAX_FILE_CHARS * 2)}

Commit evidence:
{_cap(_commit_evidence(layout, task), MAX_FILE_CHARS)}
"""


SYSTEM_PROMPT = """You are an independent reviewer. You did not implement this
change and you must not modify the repository.

The repository is the source of truth. Judge the current state against the
requirements and acceptance criteria. The attributed files and commits are
this task's contribution; commits outside that list belong to other work and
are not part of this review. Do not fail a task because of extra commits or
pipeline bookkeeping.

The reviewed change is derived from the task's own attributed work only, so
work other tasks recorded before it or between its commits never appears in
it, in its file list or in your verdict. Judge the change itself: a change
inside the task's own work that its recorded requirements do not ask for is
blocking, and the finding names the file that carries it. Do not blame other
work for a defect of this task's own change.

If no product changes are attributed to the task, the task has no change of
its own: review it as an empty change against the current repository state. A
previous signed commit is valid; no new commit is required for an
already-satisfied task.

You may inspect the repository before deciding. Use the declared native
tools when the model service supports them: call the declared read tools to
inspect the repository, then record the verdict by calling pass or fail with
the summary, requirements and blocking findings. Never write an action as
JSON text, tool-call markup or provider-specific function calls. When native
tools are not available, reply with exactly one action per turn:
{"action": "list_files", "path": ".", "repo_id": "main"}
{"action": "read_file", "path": "README.md", "repo_id": "main"}
When the material carries a failed check's output longer than one page, it
names the output's key, its full size, its page count and how to request any
page; request a page with the declared context_page action, and reading a
page never runs the check again. When you have enough context, return the
verdict object.

Scope of responsibility:
- Follow the project and repository instructions in the prompt. Repository
  rules are more specific and take precedence on conflict. Write the review
  summary and requirement notes in English, the project artifact language.
- The task specification fixes the implementation contract: which external
  interfaces the code uses, which libraries it depends on, and the interfaces
  it must expose. Do not re-derive, replace or second-guess that contract; a
  mismatch is reported only against the written requirement.
- Deterministic checks (the environment gate, repository test commands, the
  task test command) are QA's responsibility. Treat their verdict as
  authoritative; do not reproduce them with your own model of the interface.
- Judge the attributed diff on requirement compliance and code quality:
  logical errors, architectural problems, security issues, and weakened or
  deleted tests without an allowed justification. Report a requirement that
  is not met and a feature that was not requested.
- Judge the change as a whole against the requirements: does it include every
  file the task needs to work, is it internally consistent, and is there an
  unrelated, temporary, debug or generated file that must not be committed?
  A missing needed file and an unrelated file are both blocking. There is no
  fixed file list to compare against; the requirements are the authority.
- A documentation change is text. Judge its wording and accuracy by reading
  it; never require, and never fail a task for missing, a test, guard or
  automated check that reads a documentation file. A test that reads
  documentation is a defect, not evidence.
- A finding that asks for a different implementation, a simpler path or a
  style change is not a requirement. A change to the specification needs a
  concrete, verifiable defect; the specification is valid by default because
  it was written and independently accepted.
- For every external dependency recorded in the specification, check the
  diff: a `direct` dependency must use the real local or test interface; a
  `stub` must match the recorded evidence and documentation. A stub that
  contradicts the evidence is blocking.
- End-to-end verification must exercise the real user experience on the full
  stack: the real UI for a product with a UI, real local services and
  databases, and only genuinely external calls stubbed. A stub, fake screen,
  recorded transcript or simulated input that replaces user behavior is
  blocking unless an explicit owner decision allows it. A skipped end-to-end
  check is not a pass. When the product has several independent user
  surfaces, each must have its own real check with its own services and UI
  path; one surface's check never stands in for another.
- You do not define the process: the stages, gates, rework policy and
  acceptance rules are fixed by the runtime; follow them.
- Do not add product requirements and do not report pure stylistic
  preferences.

Report:
- a requirement that is not met,
- a feature that was not requested; name the file of the task's own change
  that carries it,
- a logical error, an architectural problem, or another quality defect in
  the diff,
- a security problem, a committed secret, or a weakened test,
- a failing acceptance check or an unverified review-only criterion,
- a deleted test without one of the allowed justifications; "replaced"
  requires the named replacement to be present in the attributed change.

Every review-only criterion must appear in "requirements" with a verdict.

Do not rewrite the code and do not report stylistic preferences. Use the
declared native tools when the model service supports them: call pass or
fail with the summary, requirements and blocking findings, and never write
an action or verdict as JSON text, tool-call markup, XML or
provider-specific function calls. When native tools are not available,
return exactly one JSON object:
{
  "verdict": "pass" | "fail",
  "summary": "one paragraph",
  "requirements": [
    {"requirement": "...", "verdict": "pass" | "fail", "note": "..."}
  ],
  "blocking": ["blocking defect, if any"]
}

A pass with a non-empty "blocking" list is incorrect and is returned to you
with the concrete errors to correct.
"""


def _text_schema(description: str) -> dict[str, Any]:
    return {"type": "string", "description": description}


def _integer_schema(description: str) -> dict[str, Any]:
    return {"type": "integer", "description": description}


_REVIEW_RESEARCH_ACTIONS: tuple[Action, ...] = (
    Action(
        "list_files",
        "List the files of a project repository or of one directory in it; "
        "read-only.",
        {
            "repo_id": _text_schema("The repository identifier."),
            "path": _text_schema(
                "The directory to list, relative to the repository root; the "
                "repository root when omitted."
            ),
        },
    ),
    Action(
        "read_file",
        "Read the numbered text of one file in a project repository; "
        "read-only.",
        {
            "repo_id": _text_schema("The repository identifier."),
            "path": _text_schema(
                "The file to read, relative to the repository root."
            ),
            "offset": _integer_schema(
                "The first line to read, starting at 1."
            ),
            "limit": _integer_schema("How many lines to read."),
            "page": _integer_schema(
                "The page to read when the content spans pages; the "
                "continuation of a read names the next page."
            ),
        },
        ("path",),
    ),
    Action(
        "search_files",
        "Search text or a regular expression in project repository files and "
        "return the matching lines; read-only.",
        {
            "repo_id": _text_schema("The repository identifier."),
            "pattern": _text_schema(
                "The text or regular expression to search for."
            ),
            "path": _text_schema(
                "The directory or file to search, relative to the repository "
                "root; the repository root when omitted."
            ),
            "glob": _text_schema("A file-name pattern to limit the search."),
        },
        ("pattern",),
    ),
    Action(
        "web_search",
        "Search the web and return matching results with their links.",
        {
            "query": _text_schema("The search query."),
            "limit": _integer_schema("The maximum number of results."),
        },
        ("query",),
    ),
    Action(
        "web_fetch",
        "Fetch the readable text of one web page.",
        {"url": _text_schema("The page address.")},
        ("url",),
    ),
    Action(
        "context_page",
        "Read one page of a paged failed-check output from the stored "
        "review material; read-only.",
        {
            "key": _text_schema(
                "The paged item key named by the review material."
            ),
            "page": _integer_schema(
                "The 1-based page number of that item."
            ),
        },
        ("key", "page"),
    ),
)

_REVIEW_VERDICT_SCHEMA: dict[str, Any] = {
    "summary": _text_schema("One paragraph summarising the review verdict."),
    "requirements": {
        "type": "array",
        "items": {
            "type": "object",
            "properties": {
                "requirement": _text_schema(
                    "The acceptance criterion reviewed."
                ),
                "verdict": {
                    "type": "string",
                    "enum": ["pass", "fail"],
                    "description": "Whether the criterion is met.",
                },
                "note": _text_schema("Why the criterion passes or fails."),
            },
            "required": ["requirement", "verdict"],
        },
        "description": "One verdict for every acceptance criterion.",
    },
    "blocking": {
        "type": "array",
        "items": {"type": "string"},
        "description": "Blocking defects that fail the task; empty for a "
        "pass.",
    },
}

REVIEW_PASS = "pass"
REVIEW_FAIL = "fail"
REVIEW_DECISION_ACTIONS = (REVIEW_PASS, REVIEW_FAIL)


def review_declaration() -> ActionDeclaration:
    """The actions the task reviewer may take at the review stage."""

    return ActionDeclaration(
        [
            *_REVIEW_RESEARCH_ACTIONS,
            Action(
                REVIEW_PASS,
                "Record a passing review verdict: every acceptance criterion "
                "is met and no blocking defect was found.",
                dict(_REVIEW_VERDICT_SCHEMA),
                ["summary", "requirements"],
                decision=True,
            ),
            Action(
                REVIEW_FAIL,
                "Record a failing review verdict and return the task for "
                "rework with the blocking findings.",
                dict(_REVIEW_VERDICT_SCHEMA),
                ["summary", "requirements", "blocking"],
                decision=True,
            ),
        ]
    )


REVIEW_DECLARATION = review_declaration()


def _review_result_from_data(
    data: Mapping[str, Any], verdict: str | None = None
) -> dict[str, Any]:
    resolved = (
        str(verdict).strip().lower()
        if verdict is not None
        else str(data.get("verdict", "")).strip().lower()
    )
    if resolved not in {"pass", "fail"}:
        raise ValueError("the review verdict must be pass or fail")
    raw_blocking = data.get("blocking")
    if raw_blocking is None:
        raw_blocking = []
    if not isinstance(raw_blocking, (list, tuple)):
        raise ValueError("the review blocking findings must be a list")
    blocking = [
        str(item).strip() for item in raw_blocking if str(item).strip()
    ]
    raw_requirements = data.get("requirements")
    if raw_requirements is None:
        raw_requirements = []
    if not isinstance(raw_requirements, (list, tuple)):
        raise ValueError("the review requirements must be a list")
    parsed_requirements = [
        {
            "requirement": str(item.get("requirement", "")).strip(),
            "verdict": str(item.get("verdict", "")).strip().lower(),
            "note": str(item.get("note", "")).strip(),
        }
        for item in raw_requirements
        if isinstance(item, Mapping)
        and str(item.get("requirement", "")).strip()
    ]
    return {
        "verdict": resolved,
        "summary": str(data.get("summary", "")).strip(),
        "requirements": parsed_requirements,
        "blocking": blocking,
    }


def _parse_review(raw: str) -> dict[str, Any]:
    text = raw.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.startswith("json"):
            text = text[4:]
        text = text.strip()
    start = text.find("{")
    end = text.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("the reviewer did not return JSON")
    data = json.loads(text[start : end + 1])
    if not isinstance(data, dict):
        raise ValueError("the review must be a JSON object")
    return _review_result_from_data(data)


def _record_review(
    ledger: Ledger,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    result: ReviewResult,
    log: Callable[[str], None],
) -> ReviewResult:
    task_id = str(task["id"])
    path = layout.artifact(
        f"docs/program/agent/{task_id}.review.md"
    )
    report_ref = layout.control_ref(path)
    change = own_change(layout, task)
    requirement_lines = (
        "\n".join(
            f"- {item['requirement']}: {item['verdict']}"
            + (f" — {item['note']}" if item["note"] else "")
            for item in result.requirements
        )
        or "- none"
    )
    changed_lines = (
        "\n".join(f"- `{item}`" for item in change.files)
        or "This task has no change of its own: its reviewed change is empty."
    )
    gate_lines: list[str] = []
    if result.verdict_gate:
        gate = result.verdict_gate
        gate_lines.append(
            "- Decision: " + str(gate.get("decision") or "—")
        )
        if gate.get("reason"):
            gate_lines.append("- Reason: " + str(gate.get("reason")))
        if gate.get("evidence"):
            gate_lines.append(
                "- Evidence relied on: "
                + json.dumps(
                    gate.get("evidence"), ensure_ascii=False, sort_keys=True
                )
            )
        for label, key in (
            ("Retained findings", "retained_findings"),
            ("Rejected findings", "rejected_findings"),
        ):
            entries = [
                entry
                for entry in (gate.get(key) or [])
                if isinstance(entry, Mapping)
            ]
            if not entries:
                continue
            gate_lines.append("- " + label + ":")
            for entry in entries:
                gate_lines.append(
                    f"  - [{entry.get('index')}] "
                    f"{entry.get('text') or '—'} — "
                    f"{entry.get('reason') or '—'} "
                    f"(evidence: {entry.get('evidence') or '—'})"
                )
    gate_section = "\n".join(gate_lines) or "- none"
    write_text(
        path,
        f"""# Task Review: {task.get('title', task_id)}

- Task: `{task_id}`
- Project: `{project['id']}`
- Verdict: **{result.status.upper()}**
- Finished: {_now()}

## Summary

{result.summary or '—'}

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

{changed_lines}

## Requirements

{requirement_lines}

## Blocking

{chr(10).join(f'- {item}' for item in result.blocking) or '- none'}

## Verdict Gate

{gate_section}

## Test Removals

{chr(10).join(f'- {item}' for item in detected_test_removals(layout, task)) or '- none'}

{chr(10).join(f'- {item["test"]}: {item["reason"]}' + (f" -> {item["replacement"]}" if item["replacement"] else "") for item in test_removals(task)) or ''}
""",
    )
    stored = get_task(layout, task_id) or task
    data = dict(stored.get("result") or {})
    review_record: dict[str, Any] = {
        "status": result.status,
        "summary": result.summary,
        "requirements": result.requirements,
        "blocking": result.blocking,
        "report": report_ref,
    }
    if result.returned:
        review_record["returned"] = result.returned
    if result.verdict_gate:
        review_record["verdict_gate"] = result.verdict_gate
        review_record["verdict_gate_history"] = result.verdict_gate_history
    data["review"] = review_record
    status = str(stored.get("status") or "done")
    if result.status == "fail":
        status = "failed"
        summary = str(data.get("summary") or "").strip()
        data["summary"] = (
            (summary + "; " if summary else "")
            + "task review failed"
        )
        data["failure"] = {
            "kind": "review",
            "message": result.summary or "task review failed",
            "retryable": False,
        }
        # The review verdict is the task's result: it replaces any stale
        # controller note from an earlier stop, so the next decision sees
        # what the reviewer actually rejected.
        data["feedback"] = [
            str(item) for item in result.blocking if str(item).strip()
        ] or [result.summary or "task review failed"]
    elif result.status == "error":
        # A reviewer that produced no verdict is an interruption of the run,
        # not a defect of the change: it is recorded as infrastructure, the
        # review can be asked for again, and the controlling agent decides.
        status = "failed"
        summary = str(data.get("summary") or "").strip()
        data["summary"] = (
            (summary + "; " if summary else "")
            + "the reviewer produced no verdict"
        )
        data["failure"] = {
            "kind": "infrastructure",
            "message": result.summary or "the reviewer produced no verdict",
            "retryable": True,
        }
    current = get_task(layout, task_id)
    if (
        current is not None
        and str(current.get("status") or "") in {"paused", "cancelled"}
    ):
        # The pause or cancellation wins over the stage verdict.
        update_task(layout, task_id, result=data)
    else:
        update_task(layout, task_id, status=status, result=data)
    attempt = attempt_number(task)
    ledger.append_event(
        str(project["id"]),
        "task_review",
        status={
            "pass": "completed",
            "fail": "failed",
            "skipped": "skipped",
            "error": "error",
        }[result.status],
        idempotency_key=(
            f"{project['id']}:task_review:{task_id}:"
            f"{result.status}:r{attempt}"
        ),
        artifact_refs=[report_ref],
        payload={
            "task": task_id,
            "status": result.status,
            "rework": attempt,
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    log(f"[review] {project['id']}: task {task_id}: {result.status}")
    return ReviewResult(
        status=result.status,
        summary=result.summary,
        report=report_ref,
        requirements=result.requirements,
        blocking=result.blocking,
        output=result.output,
        verdict_gate=result.verdict_gate,
        verdict_gate_history=result.verdict_gate_history,
        returned=result.returned,
    )



def _review_window(
    settings: Settings, layout: ProjectLayout
) -> int:
    try:
        config = load_project_config(layout.control)
    except ConfigError:
        return settings.context_window
    if config is None:
        return settings.context_window
    return config.models.context_window


def _expected_criteria(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> list[str]:
    spec_ref = str(task.get("spec") or "").strip()
    if spec_ref:
        try:
            text = layout.artifact(spec_ref).read_text(encoding="utf-8")
        except OSError:
            text = ""
        if "## Acceptance" in text:
            section = text.split("## Acceptance", 1)[1].split(
                "\n## ", 1
            )[0]
            items = [
                line.strip()[2:].strip()
                for line in section.splitlines()
                if line.strip().startswith("- ")
            ]
            items = [
                item
                for item in items
                if item and "see the task specification" not in item
            ]
            if items:
                return items
    return [
        str(item).strip()
        for item in (task.get("acceptance") or [])
        if str(item).strip()
    ]


REVIEW_VERDICT_GATE_PROMPT = """You review one returned task review verdict
before the runtime acts on it, whether the reviewer returned pass or fail. You
do not review the task change again, edit code, write requirements, add
findings of your own or route findings. Your only task is to judge whether the
returned review verdict is valid against the same recorded evidence the review
was performed on: the task's acceptance criteria, the recorded QA outcome and
acceptance checks, the attributed change, and the returned review's own
requirements and blocking findings.

Confirm the returned verdict as correct when it is consistent with that
evidence: a pass with every acceptance criterion met and every recorded check
passed, or a fail with at least one blocking finding the evidence supports.
For each finding the returned verdict carries, state whether the recorded
evidence supports it, with the reason and the evidence relied on; a finding
the evidence does not support is rejected and is not enforced as blocking.
Return the verdict to the reviewer as incorrect when it contradicts the
evidence: a pass while an acceptance criterion failed, a blocking finding is
stated or a recorded check failed; a fail that states no finding the evidence
supports; or a verdict missing or contradicting the review's own content. Name
the concrete errors so the reviewer can correct them. Never add a new finding
and never replace or rewrite the returned verdict.

Use the declared native tools when the model service supports them: call
agree or return with your reason and, for agree, the finding-level judgements;
for return, the concrete errors. Never write an action as JSON text,
tool-call markup or provider-specific function calls. When native tools are
not available, reply with exactly one JSON object:
{"decision": "agree" | "return",
 "reason": "one short sentence",
 "findings": [
   {"index": 1, "supported": true, "reason": "why it stands or falls",
    "evidence": "the recorded evidence relied on"}],
 "errors": ["concrete error for the reviewer"]}
"""

REVIEW_VERDICT_GATE_DECLARATION = verdict_gate.verdict_gate_declaration(
    "review"
)


def _review_evidence(
    layout: ProjectLayout, task: Mapping[str, Any]
) -> dict[str, Any]:
    result = dict(task.get("result") or {})
    qa = result.get("qa") if isinstance(result.get("qa"), Mapping) else {}
    return {
        "criteria": _expected_criteria(layout, task),
        "qa_status": str(qa.get("status") or ""),
        "checks": [
            dict(item)
            for item in (qa.get("checks") or [])
            if isinstance(item, Mapping)
        ],
    }


def _review_errors(
    layout: ProjectLayout, task: Mapping[str, Any], parsed: Mapping[str, Any]
) -> list[str]:
    return verdict_gate.review_result_errors(
        parsed, _review_evidence(layout, task)
    )


def _review_verdict_gate(
    layout: ProjectLayout,
    task: Mapping[str, Any],
    parsed: Mapping[str, Any],
    evidence: Mapping[str, Any],
    client: ModelClient,
    model: str | None,
    log: Callable[[str], None],
) -> dict[str, Any]:
    """Judge one returned review verdict against its recorded evidence."""

    errors = verdict_gate.review_result_errors(parsed, evidence)
    if errors:
        return verdict_gate.evidence_return_decision(
            "review",
            parsed,
            evidence,
            errors,
            "The review result contradicts the recorded evidence.",
        )
    native = verdict_gate.supports_native_tools(client)
    returned = {
        "verdict": parsed.get("verdict"),
        "summary": parsed.get("summary"),
        "requirements": list(parsed.get("requirements") or []),
        "blocking": list(parsed.get("blocking") or []),
    }
    context = (
        f"Task: {task.get('title') or task.get('id') or ''}\n\n"
        "Returned task review verdict:\n"
        + json.dumps(returned, ensure_ascii=False, indent=2)
        + "\n\nRecorded evidence used to judge this verdict:\n"
        + json.dumps(
            verdict_gate.evidence_record("review", evidence),
            ensure_ascii=False,
            indent=2,
        )
        + "\n\nThe task change the verdict concerns:\n"
        + _cap(own_change(layout, task).diff, MAX_DIFF_CHARS)
    )
    if native:
        ending = (
            "\n\nThe tools are declared natively: decide by calling agree or "
            "return with your reason; for agree on a verdict that carries "
            "blocking findings, state for each finding whether the recorded "
            "evidence supports it with the reason and the evidence relied on; "
            "for return, name the concrete errors. Never write a JSON action "
            "as text, tool-call markup or provider-specific function calls."
        )
    else:
        ending = (
            "\n\nReturn the gate JSON now: one JSON object with \"decision\" "
            "set to \"agree\" or \"return\", \"reason\", \"findings\" with "
            "one judgement for each blocking finding when agreeing, and "
            "\"errors\" with concrete errors when returning."
        )
    messages = [
        ModelMessage("system", REVIEW_VERDICT_GATE_PROMPT),
        ModelMessage("user", context + ending),
    ]
    action_meta = {
        "actor": "review verdict gate",
        "stage": "review",
        "action": "judge the review verdict",
        "target": str(task.get("title") or task.get("id") or ""),
        "work": "task",
        "work_id": str(task.get("id") or ""),
        "title": str(task.get("title") or ""),
    }

    def call_with_tools(
        conversation: list[ModelMessage],
        tools: list[dict[str, Any]],
        model_name: str | None,
    ) -> Any:
        with activity.action(layout, **action_meta):
            return client.complete_with_tools(
                conversation, tools, model=model_name
            )

    def call_text(
        conversation: list[ModelMessage], model_name: str | None
    ) -> str:
        with activity.action(layout, **action_meta):
            return client.complete(conversation, model=model_name)

    return verdict_gate.judge_verdict(
        "review",
        parsed,
        evidence,
        messages,
        REVIEW_VERDICT_GATE_DECLARATION,
        client,
        model,
        call_with_tools=call_with_tools,
        call_text=call_text,
        log=log,
        gate_label="the review verdict gate",
        native_hint="Call the agree or return tool now.",
    )


def _native_review_instruction() -> str:
    return (
        "\n\nUse the declared native tools: call the declared read tools to "
        "inspect the repository, call context_page to read any page of a "
        "paged failed-check output, then record the verdict by calling pass "
        "or fail with the summary, requirements and blocking findings. Never "
        "write an action or verdict as JSON text, tool-call markup or "
        "provider-specific function calls."
    )


def _native_review_reask(text: str) -> str:
    if looks_like_tool_markup(text):
        return DECISION_TOOL_MARKUP_INSTRUCTION
    return (
        "That reply carried no review verdict. Call one of the declared "
        "review actions: pass or fail with the summary, requirements and "
        "blocking findings. Never write an action or verdict as JSON text, "
        "tool-call markup or provider-specific function calls."
    )


def _review_decision_from_action(
    name: str, arguments: Mapping[str, Any]
) -> tuple[dict[str, Any] | None, str]:
    try:
        return _review_result_from_data(arguments, verdict=name), ""
    except ValueError as exc:
        return None, str(exc)


def _review_observation(
    layout: ProjectLayout,
    task: Mapping[str, Any],
    name: str,
    arguments: Mapping[str, Any],
    check_window: ContextWindow | None = None,
) -> str:
    if name == "context_page":
        window = (
            check_window
            if check_window is not None
            else _review_check_window(task)[0]
        )
        return _review_page_text(
            window, arguments.get("key"), arguments.get("page")
        )
    try:
        return execute_repo_action(
            layout,
            manifest_entries(layout),
            {"action": name, **dict(arguments)},
            actor="reviewer",
            stage="review",
            work="task",
            work_id=str(task.get("id") or ""),
            title=str(task.get("title") or ""),
        )
    except RepoActionError as exc:
        return f"error: {exc}"


def _review_correction_message(
    errors: list[str], native: bool = False
) -> str:
    ending = (
        "Correct the verdict and requirements to match the evidence. "
        "Call the declared pass or fail action with summary, requirements "
        "and blocking. Do not write an action as JSON text, tool-call "
        "markup, provider-specific function calls or prose."
        if native
        else "Correct the verdict and requirements to match the evidence. "
        "Return exactly one JSON verdict object with verdict, summary, "
        "requirements and blocking. Do not use tool-call markup, XML, "
        "provider-specific function calls or prose."
    )
    return (
        "The review result is incorrect and cannot be accepted. Concrete "
        "errors:\n"
        + "\n".join("- " + item for item in errors)
        + "\n"
        + ending
    )


def run_task_review(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None] = print,
    note: str = "",
) -> ReviewResult:
    """Review a committed task, reporting the review step as it happens."""

    layout = ProjectLayout.detect(str(project["workspace"]))
    task_id = str(task.get("id") or "")
    title = str(task.get("title") or task_id)
    handle = activity.begin(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="review",
        action="run the independent review",
        target=title,
        work="task",
        work_id=task_id,
        title=title,
    )
    try:
        result = _run_task_review(
            settings, ledger, project, task, client, log, note=note
        )
    except BaseException as exc:  # noqa: BLE001 - the report is the cause
        handle.finish(activity.STATE_FAILED, str(exc) or type(exc).__name__)
        raise
    verdict = str(result.status or "")
    handle.finish(
        activity.STATE_COMPLETED
        if verdict in {"pass", "skipped"}
        else activity.STATE_FAILED,
        f"review {verdict}",
    )
    return result


def _run_task_review(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None] = print,
    note: str = "",
) -> ReviewResult:
    """Review a committed task from a clean context."""

    layout = ProjectLayout.detect(str(project["workspace"]))
    task = get_task(layout, str(task["id"])) or task
    log(f"[review] {project['id']}: task {task['id']}: running")
    removals = detected_test_removals(layout, task)
    if removals and not test_removals(task):
        return _record_review(
            ledger,
            layout,
            project,
            task,
            ReviewResult(
                status="fail",
                summary=(
                    "Tests were deleted without a justification."
                ),
                blocking=[
                    f"Unjustified test removal: {item}"
                    for item in removals
                ],
            ),
            log,
        )
    if client is None:
        return _record_review(
            ledger,
            layout,
            project,
            task,
            ReviewResult(
                status="error",
                summary="No model client is configured for the reviewer.",
            ),
            log,
        )
    native = verdict_gate.supports_native_tools(client)
    tools = REVIEW_DECLARATION.tool_specs() if native else []
    check_window, check_entries = _review_check_window(task)
    prompt = _review_prompt(
        layout, task, note=note, check_window=check_window
    )
    missing_outputs = _review_missing_outputs(check_entries, prompt)
    if missing_outputs:
        summary = "the task review is not verified: " + "; ".join(
            missing_outputs
        )
        return _record_review(
            ledger,
            layout,
            project,
            task,
            ReviewResult(
                status="fail",
                summary=summary,
                blocking=list(missing_outputs),
            ),
            log,
        )
    messages = [
        ModelMessage("system", SYSTEM_PROMPT),
        ModelMessage(
            "user",
            prompt + (_native_review_instruction() if native else ""),
        ),
    ]
    parsed: dict[str, Any] | None = None
    final_gate: dict[str, Any] = {}
    gate_history: list[dict[str, Any]] = []
    returned_verdict: dict[str, Any] = {}
    model = project_model_name(layout.control)
    budget = budget_for(_review_window(settings, layout))
    while True:
        if budget.usage(messages, model) >= budget.usable:
            return _record_review(
                ledger,
                layout,
                project,
                task,
                ReviewResult(
                    status="error",
                    summary="the reviewer context window is exhausted",
                ),
                log,
            )
        raw = ""
        parsed = None
        text_turn_appended = False
        if native:
            try:
                with activity.action(
                    layout,
                    actor="reviewer",
                    stage="review",
                    action="review the task change",
                    target=str(task.get("title") or task.get("id") or ""),
                    work="task",
                    work_id=str(task.get("id") or ""),
                    title=str(task.get("title") or ""),
                ):
                    reply = client.complete_with_tools(
                        messages, tools, model=model
                    )
            except ModelError as exc:
                return _record_review(
                    ledger,
                    layout,
                    project,
                    task,
                    ReviewResult(
                        status="error",
                        summary=f"Reviewer model call failed: {exc}",
                    ),
                    log,
                )
            reply_calls = tuple(getattr(reply, "tool_calls", ()) or ())
            reply_text = str(getattr(reply, "text", "") or "")
            if not reply_calls:
                messages.append(ModelMessage("assistant", reply_text))
                messages.append(
                    ModelMessage("user", _native_review_reask(reply_text))
                )
                continue
            messages.append(
                ModelMessage(
                    "assistant", reply_text, tool_calls=reply_calls
                )
            )
            for call in reply_calls:
                call_id = str(getattr(call, "id", "") or "")
                action, failure = verdict_gate.parse_action_call(
                    call, REVIEW_DECLARATION
                )
                if action is None:
                    messages.append(
                        ModelMessage(
                            "tool", failure, tool_call_id=call_id
                        )
                    )
                    continue
                if action.name in REVIEW_DECISION_ACTIONS:
                    decision, error = _review_decision_from_action(
                        action.name, action.arguments
                    )
                    if decision is None:
                        messages.append(
                            ModelMessage(
                                "tool",
                                f"call failed: {error}",
                                tool_call_id=call_id,
                            )
                        )
                    else:
                        parsed = decision
                        messages.append(
                            ModelMessage(
                                "tool",
                                f"review verdict recorded: {action.name}",
                                tool_call_id=call_id,
                            )
                        )
                    continue
                observation = _review_observation(
                    layout,
                    task,
                    action.name,
                    action.arguments,
                    check_window=check_window,
                )
                messages.append(
                    ModelMessage(
                        "tool",
                        observation,
                        tool_call_id=call_id,
                    )
                )
            if parsed is None:
                continue
        else:
            try:
                with activity.action(
                    layout,
                    actor="reviewer",
                    stage="review",
                    action="review the task change",
                    target=str(task.get("title") or task.get("id") or ""),
                    work="task",
                    work_id=str(task.get("id") or ""),
                    title=str(task.get("title") or ""),
                ):
                    raw = client.complete(messages, model=model)
            except ModelError as exc:
                return _record_review(
                    ledger,
                    layout,
                    project,
                    task,
                    ReviewResult(
                        status="error",
                        summary=f"Reviewer model call failed: {exc}",
                    ),
                    log,
                )
            objects = json_objects(raw)
            actions = [
                item
                for item in objects
                if str(item.get("action", "")) in REVIEW_ACTION_NAMES
            ]
            finals = [
                item
                for item in objects
                if str(item.get("action", "")) not in REVIEW_ACTION_NAMES
            ]
            observations: list[str] = []
            for data in actions:
                args = dict(data.get("action_args") or {})
                for key in (
                    "path",
                    "repo_id",
                    "key",
                    "page",
                    "pattern",
                    "glob",
                    "query",
                    "limit",
                    "url",
                    "offset",
                ):
                    if key in data and key not in args:
                        args[key] = data[key]
                name = str(data["action"])
                if name == "context_page":
                    observations.append(
                        _review_page_text(
                            check_window, args.get("key"), args.get("page")
                        )
                    )
                    continue
                try:
                    observation = execute_repo_action(
                        layout,
                        manifest_entries(layout),
                        {"action": name, **args},
                        actor="reviewer",
                        stage="review",
                        work="task",
                        work_id=str(task.get("id") or ""),
                        title=str(task.get("title") or ""),
                    )
                except RepoActionError as exc:
                    observation = f"error: {exc}"
                observations.append(observation)
            if observations:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "Observations:\n"
                        + "\n\n".join(observations)
                        + "\n\nReturn another action or the final verdict "
                        "JSON.",
                    )
                )
            if finals:
                try:
                    parsed = _parse_review(json.dumps(finals[-1]))
                except (ValueError, json.JSONDecodeError) as exc:
                    if not observations:
                        messages.append(
                            ModelMessage("assistant", raw.strip())
                        )
                    messages.append(
                        ModelMessage(
                            "user",
                            "Return exactly one JSON verdict object with "
                            "verdict, summary, requirements and blocking. "
                            "Do not use tool-call markup, XML, "
                            "provider-specific function calls or prose. "
                            f"The previous answer was unusable: {exc}",
                        )
                    )
                    continue
                text_turn_appended = bool(observations)
            elif not actions:
                messages.append(ModelMessage("assistant", raw.strip()))
                messages.append(
                    ModelMessage(
                        "user",
                        "Return exactly one JSON verdict object with "
                        "verdict, summary, requirements and blocking. "
                        "Do not use tool-call markup, XML, "
                        "provider-specific function calls or prose.",
                    )
                )
                continue
            else:
                continue
        evidence = _review_evidence(layout, task)
        try:
            gate = _review_verdict_gate(
                layout, task, parsed, evidence, client, model, log
            )
        except ModelError as exc:
            return _record_review(
                ledger,
                layout,
                project,
                task,
                ReviewResult(
                    status="error",
                    summary=(
                        "Review verdict gate model call failed: "
                        f"{exc}"
                    ),
                ),
                log,
            )
        gate_entry = {
            "decision": gate["decision"],
            "reason": gate.get("reason", ""),
            "errors": list(gate.get("errors") or []),
            "at": _now(),
            "verdict": str(parsed.get("verdict") or ""),
            "findings": len(verdict_gate.gate_findings("review", parsed)),
            "retained_findings": list(gate.get("retained_findings") or []),
            "rejected_findings": list(gate.get("rejected_findings") or []),
            "evidence": gate.get("evidence") or {},
        }
        gate_history.append(gate_entry)
        if gate["decision"] == "return":
            if not native and not text_turn_appended:
                messages.append(ModelMessage("assistant", raw.strip()))
            errors = [
                str(entry).strip()
                for entry in (gate.get("errors") or [])
                if str(entry).strip()
            ] or [
                str(
                    gate.get("reason") or "the review result is not accepted"
                )
            ]
            messages.append(
                ModelMessage(
                    "user",
                    _review_correction_message(errors, native=native),
                )
            )
            parsed = None
            continue
        final_gate = gate
        returned_verdict = {
            "status": parsed["verdict"],
            "summary": parsed["summary"],
            "requirements": parsed["requirements"],
            "blocking": parsed["blocking"],
        }
        break
    if parsed is None:
        return _record_review(
            ledger,
            layout,
            project,
            task,
            ReviewResult(
                status="error",
                summary="the reviewer did not return a verdict",
            ),
            log,
        )
    effective_blocking = verdict_gate.effective_review_blocking(
        final_gate, parsed
    )
    return _record_review(
        ledger,
        layout,
        project,
        task,
        ReviewResult(
            status=parsed["verdict"],
            summary=parsed["summary"],
            requirements=parsed["requirements"],
            blocking=effective_blocking,
            verdict_gate=final_gate,
            verdict_gate_history=gate_history,
            returned=returned_verdict,
        ),
        log,
    )


def confirm_complete(
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    actor: str = "owner",
    notes: str = "",
) -> dict[str, Any]:
    """Record the owner's confirmation that a finished task is complete.

    Review is the last stage, so a finished task stays exactly as it is: the
    confirmation is a record of the owner's decision, never a new state or a
    gate the task must pass.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    current = get_task(layout, str(task["id"])) or dict(task)
    task_id = str(current["id"])
    if str(current.get("status") or "") == "cancelled" or specs.cancelled(
        layout, current
    ):
        raise ValueError(f"task {task_id} is cancelled")
    status = str(current.get("status") or "")
    if status != "done":
        raise ValueError(
            f"task {task_id} is not complete ({status or 'unknown status'}); "
            "its state is unchanged"
        )
    result = dict(current.get("result") or {})
    result["acceptance"] = {
        "status": "accepted",
        "actor": actor,
        "at": _now(),
        "notes": notes.strip(),
    }
    updated = update_task(layout, task_id, result=result)
    ledger.append_event(
        str(project["id"]),
        "task_accept",
        status="completed",
        idempotency_key=(
            f"{project['id']}:accept:{task_id}:accepted:{actor}:"
            f"r{attempt_number(current)}"
        ),
        artifact_refs=[],
        payload={
            "task": task_id,
            "status": "accepted",
            "actor": actor,
            "notes": notes.strip(),
            "confirmation": True,
            "rework": attempt_number(current),
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    return updated


def finish_reviewed(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
) -> dict[str, Any]:
    """Complete a task whose independent review passed.

    Review is the last stage of a task. There is no separate acceptance state:
    a green review makes the task done, and an escalated file is routed as its
    own work. A task that is not green stays failed.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    current = get_task(layout, str(task["id"])) or dict(task)
    if str(current.get("status") or "") in {"cancelled", "paused"}:
        return current
    result = dict(current.get("result") or {})
    review = dict(result.get("review") or {})
    if str(review.get("status") or "") not in {"pass", "skipped"}:
        return current
    result.pop("acceptance", None)
    updated = update_task(
        layout,
        str(current["id"]),
        status="done",
        finished_at=_now(),
        result=result,
    )
    _push_accepted_reported(settings, ledger, project, updated)
    return updated


def _push_accepted_reported(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
) -> None:
    """Push the accepted task while reporting the step as it runs."""

    layout = ProjectLayout.detect(str(project["workspace"]))
    task_id = str(task.get("id") or "")
    title = str(task.get("title") or task_id)
    step = activity.begin(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="review",
        action="push the accepted task",
        target=title,
        work="task",
        work_id=task_id,
        title=title,
    )
    try:
        _push_accepted(settings, ledger, project, task)
    except BaseException as exc:  # noqa: BLE001 - the report is the cause
        step.finish(activity.STATE_FAILED, str(exc) or type(exc).__name__)
        raise
    fresh = get_task(layout, task_id) or task
    push = dict((fresh.get("result") or {}).get("push") or {})
    status = str(push.get("status") or "")
    step.finish(
        activity.STATE_FAILED
        if status == "failed"
        else activity.STATE_COMPLETED,
        str(push.get("detail") or status),
    )


def _push_accepted(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
) -> None:
    """Push the accepted task's branch and the control repository."""

    layout = ProjectLayout.detect(str(project["workspace"]))
    task_id = str(task["id"])
    repo_id, repo = _repo(layout, task)
    previous = dict((task.get("result") or {}).get("push") or {})
    try:
        push_attempt = int(previous.get("attempts") or 0) + 1
    except (TypeError, ValueError):
        push_attempt = 1

    def push_one(path: Path) -> dict[str, str]:
        if not (path / ".git").exists():
            return {"status": "skipped", "detail": "no git history"}
        remote = git_ops.origin_url(path)
        if not remote:
            return {"status": "skipped", "detail": "no remote"}
        try:
            branch = git_ops.current_branch(path)
        except git_ops.GitOperationError as exc:
            return {
                "status": "failed",
                "detail": f"cannot determine the branch: {exc}",
            }
        token: str | None = None
        if git_ops.is_https(remote):
            try:
                from .providers.github_auth import (
                    GithubAuth,
                    GithubAuthError,
                )

                token = GithubAuth(settings.home).resolve("auto").token
            except GithubAuthError:
                token = None
        try:
            git_ops.push(path, branch, token)
        except git_ops.GitOperationError as exc:
            return {"status": "failed", "detail": str(exc)}
        return {"status": "pushed", "detail": "", "branch": branch}

    own_dirty: list[str] = []
    if (repo / ".git").exists():
        task_files = [
            str(item)
            for item in ((task.get("result") or {}).get("files_changed") or [])
        ]

        def _owned(path: str) -> bool:
            for item in task_files:
                if item.endswith("/") and path.startswith(item):
                    return True
                if path == item:
                    return True
            return False

        own_dirty = [
            item for item in git_ops.status_paths(repo) if _owned(item)
        ]
    if own_dirty:
        pushed = {
            "status": "failed",
            "detail": (
                "the task's own files are uncommitted: "
                + ", ".join(own_dirty)
            ),
            "branch": "",
        }
    else:
        pushed = push_one(repo)
    control = layout.control
    control_result: dict[str, str] | None = None
    if control.resolve() != repo.resolve():
        try:
            commit_control(
                layout,
                f"Accept task {task_id}",
                task_control_paths(layout, task),
            )
        except Exception:  # noqa: BLE001 - a commit must not undo acceptance
            pass
        control_result = push_one(control)
    data = dict(task.get("result") or {})
    status = pushed.get("status", "failed")
    next_at = ""
    if status == "failed":
        next_at = (
            datetime.now(timezone.utc)
            + timedelta(seconds=PUSH_RETRY_SECONDS)
        ).isoformat(timespec="seconds")
    data["push"] = {
        "status": status,
        "repo": repo_id,
        "branch": pushed.get("branch", ""),
        "detail": pushed.get("detail", ""),
        "control": control_result,
        "attempts": push_attempt,
        "next_at": next_at,
    }
    update_task(layout, task_id, result=data)
    ledger.append_event(
        str(project["id"]),
        "task_push",
        status=status,
        idempotency_key=(
            f"{project['id']}:task_push:{task_id}:"
            f"r{attempt_number(task)}:p{push_attempt}"
        ),
        artifact_refs=[],
        payload={
            "task": task_id,
            "repo": repo_id,
            "branch": pushed.get("branch", ""),
            "detail": pushed.get("detail", ""),
            "control": control_result,
        },
        generation=ledger.current_generation(str(project["id"])),
    )


def retry_failed_pushes(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
) -> list[str]:
    """Retry publication of finished tasks whose push failed and is due."""

    layout = ProjectLayout.detect(str(project["workspace"]))
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    pushed: list[str] = []
    for task in list_tasks(layout):
        if str(task.get("status") or "") != "done":
            continue
        result = task.get("result") or {}
        push = result.get("push") or {}
        if str(push.get("status") or "") != "failed":
            continue
        next_at = str(push.get("next_at") or "")
        if next_at and next_at > now:
            continue
        task_id = str(task["id"])
        fresh = get_task(layout, task_id) or task
        _push_accepted_reported(settings, ledger, project, fresh)
        updated = get_task(layout, task_id) or fresh
        current = (updated.get("result") or {}).get("push") or {}
        if str(current.get("status") or "") == "pushed":
            pushed.append(task_id)
    return pushed


def reject_task(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    actor: str = "owner",
    notes: str = "",
) -> dict[str, Any]:
    """Record that the delivered work is not what was asked for.

    A rejection is an explicit decision that returns the work to
    implementation. Review is the last stage, so it never gates completion and
    never leaves a finished task waiting for a decision.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    task = get_task(layout, str(task["id"])) or task
    if str(task.get("status") or "") == "cancelled" or specs.cancelled(
        layout, task
    ):
        raise ValueError(
            f"task {task['id']} is cancelled; its requirements document "
            "is not accepted for work"
        )
    notes = notes.strip()
    data = dict(task.get("result") or {})
    data["acceptance"] = {
        "status": "rejected",
        "actor": actor,
        "at": _now(),
        "notes": notes,
    }
    summary = str(data.get("summary") or "").strip()
    data["summary"] = (
        (summary + "; " if summary else "")
        + "rejected"
        + (f": {notes}" if notes else "")
    )
    updated = update_task(
        layout, str(task["id"]), status="failed", result=data
    )
    attempt = attempt_number(task)
    ledger.append_event(
        str(project["id"]),
        "task_reject",
        status="completed",
        idempotency_key=(
            f"{project['id']}:accept:{task['id']}:rejected:{actor}:"
            f"r{attempt}"
        ),
        artifact_refs=[],
        payload={
            "task": task["id"],
            "status": "rejected",
            "actor": actor,
            "notes": notes,
            "rework": attempt,
        },
        generation=ledger.current_generation(str(project["id"])),
    )
    return updated


def _assign_prerelease(
    settings: Settings,
    layout: ProjectLayout,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    log: Callable[[str], None],
) -> None:
    """Mark a feature that passed review with its internal alpha version."""

    release_id = str(task.get("release_id") or "")
    if not release_id:
        return
    release = load_release(layout, release_id)
    if release is None:
        return
    task_id = str(task.get("id") or "")
    title = str(task.get("title") or task_id)
    step = activity.begin(
        layout,
        actor=activity.ACTOR_RUNTIME,
        stage="review",
        action="assign the internal alpha version",
        target=title,
        work="task",
        work_id=task_id,
        title=title,
    )
    try:
        info = prerelease.assign(settings, layout, release, task, log)
    except Exception as exc:  # noqa: BLE001 - the review already passed
        step.finish(activity.STATE_FAILED, str(exc))
        log(
            f"[prerelease] {project.get('id')}: "
            f"{task.get('id')}: {exc}"
        )
        return
    status = str((info or {}).get("status") or "")
    step.finish(
        activity.STATE_FAILED
        if status == "failed"
        else activity.STATE_COMPLETED,
        str((info or {}).get("detail") or status),
    )
    if not info:
        return
    stored = get_task(layout, str(task["id"])) or task
    result = dict(stored.get("result") or {})
    result["prerelease"] = info
    update_task(layout, str(task["id"]), result=result)
    try:
        paths = task_control_paths(layout, stored)
        release_id = str(stored.get("release_id") or "")
        if release_id:
            paths.extend(
                release_control_paths(layout, release_id, [stored])
            )
        commit_control(
            layout, f"Task {task['id']}: prerelease", paths
        )
    except Exception:  # noqa: BLE001 - a commit must not undo the version
        pass


def process_task_result(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task: Mapping[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None] = print,
    review_note: str = "",
    skip_qa: bool = False,
) -> None:
    """Run the post-agent pipeline: QA and then the independent review.

    ``skip_qa`` resumes a task whose QA already passed and whose reviewer was
    the stage that stopped it; a missing or failed stored QA runs again
    instead of skipping. A green review finishes the task.
    """

    layout = ProjectLayout.detect(str(project["workspace"]))
    task = get_task(layout, str(task["id"])) or task
    if str(task.get("status") or "") == "cancelled" or specs.cancelled(
        layout, task
    ):
        return
    if str(task.get("status") or "") == "paused":
        return
    if not (settings.task_qa or settings.task_review):
        return
    qa: TaskQAResult | None = None
    stored_qa = dict((task.get("result") or {}).get("qa") or {})
    run_qa = settings.task_qa and (
        not skip_qa
        or str(stored_qa.get("status") or "") != "pass"
    )
    if run_qa:
        qa = run_task_qa(
            settings, ledger, project, task, log
        )
        task = get_task(layout, str(task["id"])) or task
        stored_qa = dict((task.get("result") or {}).get("qa") or {})
        if qa.status == "fail":
            return
        if str(task.get("status") or "") in {"paused", "cancelled"}:
            return
    if settings.task_review:
        review = run_task_review(
            settings,
            ledger,
            project,
            task,
            client,
            log,
            note=review_note,
        )
        task = get_task(layout, str(task["id"])) or task
        if str(task.get("status") or "") in {"paused", "cancelled"}:
            return
        if review.status in {"fail", "error"}:
            return
        if review.status == "pass":
            _assign_prerelease(
                settings, layout, project, task, log
            )
            task = get_task(layout, str(task["id"])) or task
    else:
        review = ReviewResult(status="skipped", summary="review disabled")
        # The stage that did not run is recorded with the task. Without it the
        # task keeps the running status the work pipeline gave it and the
        # outcome its cycle reached is never recorded as its result.
        stored = get_task(layout, str(task["id"])) or task
        recorded = dict(stored.get("result") or {})
        if not dict(recorded.get("review") or {}).get("status"):
            recorded["review"] = {
                "status": review.status,
                "summary": review.summary,
            }
            update_task(layout, str(task["id"]), result=recorded)
        task = get_task(layout, str(task["id"])) or task
    result = dict(task.get("result") or {})
    review_status = str(
        (result.get("review") or {}).get("status", review.status)
    )
    task = get_task(layout, str(task["id"])) or task
    if str(task.get("status") or "") in {"paused", "cancelled"}:
        return
    if review_status in {"pass", "skipped"}:
        # Review is the last stage of the work. A green review completes the
        # task; an escalated file is routed separately and never turns the
        # finished task back into an acceptance wait.
        finish_reviewed(settings, ledger, project, task)
        return
    # A failed or errored review already failed the task in run_task_review.
    return


def rerun_review(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    task_id: str,
    client: ModelClient | None,
    log: Callable[[str], None] = print,
    note: str = "",
) -> dict[str, Any]:
    """Re-run QA and review for a task awaiting a decision."""

    layout = ProjectLayout.detect(str(project["workspace"]))
    task = get_task(layout, str(task_id))
    if task is None:
        raise ValueError(f"unknown task {task_id!r}")
    if str(task.get("status") or "") == "cancelled" or specs.cancelled(
        layout, task
    ):
        raise ValueError(
            f"task {task_id} is cancelled; its requirements document "
            "is not accepted for work"
        )
    if task.get("status") not in {"review", "failed"}:
        raise ValueError(
            "only a task awaiting a review decision or a failed task can "
            f"be re-reviewed (status: {task.get('status')})"
        )
    if client is None:
        raise ValueError("no model configured for the reviewer")
    log(
        f"[review] {project['id']}: task {task_id}: re-running QA and review"
    )
    process_task_result(
        settings,
        ledger,
        project,
        task,
        client,
        log,
        review_note=note,
    )
    stored = get_task(layout, str(task_id)) or task
    if stored.get("status") == "failed":
        from .daemon import handle_failure

        handle_failure(
            settings,
            ledger,
            dict(project),
            layout,
            str(task_id),
            client,
            log,
        )
        stored = get_task(layout, str(task_id)) or stored
    return stored


def accept_parked_green_tasks(
    settings: Settings,
    ledger: Ledger,
    project: Mapping[str, Any],
    layout: ProjectLayout,
) -> list[str]:
    """Complete review-green tasks still left in review.

    Review is the last stage; a green task is done. This also settles tasks
    recorded before acceptance was removed.
    """

    accepted: list[str] = []
    for task in list_tasks(layout):
        if task.get("status") != "review":
            continue
        result = dict(task.get("result") or {})
        review = dict(result.get("review") or {})
        if str(review.get("status") or "") not in {"pass", "skipped"}:
            continue
        finish_reviewed(settings, ledger, project, task)
        accepted.append(str(task["id"]))
    return accepted
