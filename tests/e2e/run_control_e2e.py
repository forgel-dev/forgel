#!/usr/bin/env python3
"""End-to-end probe of a project whose control repository is separate.

The fixture is adopted in place (control starts in the working repository),
the control state is extracted into its own repository, and one scripted task
runs through planning, development, QA, review, internal alpha versioning, the
release audit, the version finalizer and publication. Everything is local: the
model is scripted, every remote is a bare folder, and the temporary tree is
printed so it can be inspected.

Every answer of this run is supplied from outside the product, so the
provider's peak-hours pause is in effect for the whole run and must not hold
any of it: the steps execute and the run reports a pass or a fail, never an
abort on the pause.

The gate fails on the first assertion that does not hold.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path
from typing import Any, Mapping, Sequence
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel import command_output, engine_version, transcripts  # noqa: E402
from forgel.adopt import adopt_repository, extract_control  # noqa: E402
from forgel.artifacts import write_text  # noqa: E402
from forgel.coding_agent import CodingAgent  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.context_window import page_text  # noqa: E402
from forgel.daemon import run_once  # noqa: E402
from forgel.e2e_layout import ensure_e2e_location  # noqa: E402
from forgel.environment import (  # noqa: E402
    load_e2e_environment,
    load_environment,
)
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.model import ScriptedModelClient, project_model_name  # noqa: E402
from forgel.planner import plan_project  # noqa: E402
from forgel.program_manifest import (  # noqa: E402
    entries,
    set_entries,
    write_program,
)
from forgel.project_config import render_project_config  # noqa: E402
from forgel.projects import create_project  # noqa: E402
from forgel.release_train import (  # noqa: E402
    _run_program_e2e,
    audit_release,
    list_releases,
    load_release,
    save_release,
)
from forgel.session_context import budget_for  # noqa: E402
from forgel.task_qa import run_task_qa  # noqa: E402
from forgel.task_review import run_task_review  # noqa: E402
from forgel.tokens import count_tokens  # noqa: E402
from forgel.tasks import create_task, get_task, update_task  # noqa: E402
import scenario_progress  # noqa: E402

CONTROL_SCENARIO = "control_extraction"
ACCEPTANCE_SCENARIO = "acceptance_e2e"
LONG_OUTPUT_SCENARIO = "long_output_reaches_reading_roles"
SCENARIOS = (CONTROL_SCENARIO, ACCEPTANCE_SCENARIO, LONG_OUTPUT_SCENARIO)
ACCEPTANCE_COMMAND = "python e2e/check.py"
ACCEPTANCE_SCRIPT = (
    "import os\n"
    "from pathlib import Path\n"
    "root = Path(__file__).resolve().parents[1]\n"
    "if Path.cwd().resolve() != root:\n"
    "    print('wrong cwd', Path.cwd().resolve(), root)\n"
    "    raise SystemExit(3)\n"
    "print('ACCEPTANCE_E2E ' + os.environ.get('FORGEL_E2E_SCENARIOS', ''))\n"
)

# The scenario gives the model a small context window so that one step's
# output is larger than the whole window, not only larger than one page.
LONG_OUTPUT_WINDOW = 49_152
LONG_OUTPUT_LINES = 3_200
LONG_OUTPUT_BEGIN = "LONG-OUTPUT-BEGIN-MARKER"
LONG_OUTPUT_MIDDLE = (
    "LONG-OUTPUT-MIDDLE-MARKER: text beyond the first and tail pages"
)
LONG_OUTPUT_TAIL = (
    "LONG-OUTPUT-FAILURE-SUMMARY: the failing check reports its cause at "
    "the end of the output"
)
LONG_OUTPUT_LINE_TEMPLATE = (
    "LONG-OUTPUT-LINE {index:05d} the quick brown fox jumps over the lazy "
    "dog while the failing check keeps every page reachable in order\n"
)
LONG_OUTPUT_COMMAND = ["python3", "long_failure.py"]
_LONG_OUTPUT_MANIFEST = re.compile(
    r"(?P<chars>\d+) chars, (?P<pages>\d+) page\(s\)"
)
_LONG_OUTPUT_KEY = re.compile(r'"key": "(?P<key>obs-\d+)"')
_RECALL_MANIFEST = re.compile(r"\[recall: (?P<chars>\d+) chars in steps")
_HANDOFF_MARKER = (
    "SESSION HANDOFF. A previous session of this task ran out of context."
)
_AUDIT_TAIL_PAGE = re.compile(r'"tail_page": (?P<page>\d+)')
_AUDIT_OUTPUT_KEY = re.compile(r'"output_key": "(?P<key>[^"]+)"')


def _long_output_text() -> str:
    """The exact complete stdout of the scenario's failing command."""

    parts = [LONG_OUTPUT_BEGIN + "\n"]
    for index in range(LONG_OUTPUT_LINES):
        if index == LONG_OUTPUT_LINES // 2:
            parts.append(LONG_OUTPUT_MIDDLE + "\n")
        parts.append(LONG_OUTPUT_LINE_TEMPLATE.format(index=index))
    parts.append(LONG_OUTPUT_TAIL + "\n")
    return "".join(parts)


LONG_OUTPUT_SCRIPT = (
    "import sys\n"
    "from pathlib import Path\n"
    "counter = Path(sys.argv[1])\n"
    "with counter.open('a', encoding='utf-8') as handle:\n"
    "    handle.write('run\\n')\n"
    f"sys.stdout.write({LONG_OUTPUT_BEGIN!r} + '\\n')\n"
    f"line_template = {LONG_OUTPUT_LINE_TEMPLATE!r}\n"
    f"for index in range({LONG_OUTPUT_LINES}):\n"
    f"    if index == {LONG_OUTPUT_LINES // 2}:\n"
    f"        sys.stdout.write({LONG_OUTPUT_MIDDLE!r} + '\\n')\n"
    "    sys.stdout.write(line_template.format(index=index))\n"
    f"sys.stdout.write({LONG_OUTPUT_TAIL!r} + '\\n')\n"
    "sys.exit(1)\n"
)


@contextlib.contextmanager
def installed_engine(version: str | None):
    """Report ``version`` as the installed engine distribution while active.

    The declared end-to-end entries are checked against the installed engine
    version their declaration names. An isolated distribution metadata entry
    represents that installation so the run never depends on the host or on
    engine sources of a working repository.
    """

    if version is None:
        yield
        return
    directory = Path(
        tempfile.mkdtemp(prefix="forgel-installed-engine-")
    )
    dist_info = directory / f"forgel-{version}.dist-info"
    dist_info.mkdir()
    (dist_info / "METADATA").write_text(
        "Metadata-Version: 2.1\n"
        "Name: forgel\n"
        f"Version: {version}\n",
        encoding="utf-8",
    )
    sys.path.insert(0, str(directory))
    importlib.invalidate_caches()
    try:
        yield
    finally:
        if str(directory) in sys.path:
            sys.path.remove(str(directory))
        importlib.invalidate_caches()
        shutil.rmtree(directory, ignore_errors=True)


class ScenarioSelectionError(ValueError):
    """The run was asked for a scenario the gate does not declare."""


def scenario_selection(raw: str) -> list[str]:
    names = [item.strip() for item in raw.split(",") if item.strip()]
    if not names:
        return list(SCENARIOS)
    unknown = sorted(set(names) - set(SCENARIOS))
    if unknown:
        raise ScenarioSelectionError(
            "unknown e2e scenario(s): " + ", ".join(unknown)
        )
    selected: list[str] = []
    for name in names:
        if name not in selected:
            selected.append(name)
    return selected

# How the fixture says it is prepared and exercised end to end. Neither step is
# a unit-test step: the fixture's own repository gate owns those.
PREPARE = 'python -c "print(\'prepared\')"'
EXERCISE = 'python -c "print(\'e2e\')"'

PLAN = {
    "notes": "One small task.",
    "repositories": [],
    "tasks": [
        {
            "title": "Add a greeting module",
            "summary": "Add a greeting.",
            "repo_id": "code",
            "depends_on": [],
        }
    ],
}
SPEC = {
    "problem": "The fixture has no greeting module.",
    "outcome": "The fixture offers a short greeting.",
    "scope": ["Offer a short greeting from the fixture."],
    "non_goals": [],
    "requirements": ["The fixture offers a short greeting message."],
    "acceptance": ["The fixture offers a short greeting."],
    "constraints": ["Python standard library only."],
    "assumptions": [],
    "risks": [],
    "checks": [
        {
            "criterion": "The gate command exits 0",
            "verification": "command",
            "command": ["python", "-c", "print('ok')"],
        }
    ],
    "test_command": ["python", "--version"],
}
CRITIC = {"sufficient": True, "findings": []}
AGENT_WRITE = {
    "action": "write_file",
    "path": "greeting.py",
    "content": 'print("hello from the fixture")\n',
}
AGENT_DONE = {"action": "done", "summary": "added the greeting module"}
COMMIT = {
    "commit": ["greeting.py", ".gitignore"],
    "revert": [],
    "ignore": [],
    "escalate": [],
}
REVIEW = {
    "verdict": "pass",
    "summary": "The tiny change meets every explicit requirement.",
    "requirements": [
        {
            "requirement": "The fixture offers a short greeting.",
            "verdict": "pass",
            "note": "added",
        }
    ],
    "blocking": [],
}
AUDIT = {"verdict": "pass", "summary": "The release holds.", "findings": []}
GATE_AGREE = {
    "decision": "agree",
    "reason": "The audit result is correct.",
    "errors": [],
}
FINALIZER = {
    "replacements": [{"repo": "code", "path": "pyproject.toml", "from": "0.1.0-alpha.1", "to": "0.1.0"}]
}
VERSION_DECLARATION = re.compile(
    r"\bversion\s*=\s*[\"'](?P<version>[^\"']+)[\"']"
)


class ControlFinalizerClient(ScriptedModelClient):
    """Scripted answers plus the release finalizer's control decision."""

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


class LongOutputAuditClient(ScriptedModelClient):
    """Deterministic external model answers for the real release audit path.

    The audit, the command execution, the stored command output and the page
    serving stay real; only the external model's answers are produced here.
    The client reads the output key and the tail page from the audit material
    it actually receives, asks for that page, then reports the failure seen
    at the end of the output.
    """

    def __init__(self) -> None:
        super().__init__([])
        self.initial_prompt = ""
        self.material = ""
        self.page_response = ""
        self.key = ""
        self.page = 0
        self.scanned = 1
        self.stage = "initial"

    def complete(self, messages, model=None):  # noqa: ANN001
        system = str(messages[0].content) if messages else ""
        last = str(messages[-1].content) if messages else ""
        if "You audit a completed release" in system:
            if self.stage in {"initial", "scan"}:
                if self.stage == "initial":
                    self.initial_prompt = last
                    self.material = last
                else:
                    self.material = self.material + "\n" + last
                page = _AUDIT_TAIL_PAGE.search(self.material)
                key = _AUDIT_OUTPUT_KEY.search(self.material)
                if page is None or key is None:
                    self.stage = "scan"
                    self.scanned += 1
                    if self.scanned > 20:
                        self.stage = "unparsed"
                        return json.dumps(
                            {
                                "action": "context_page",
                                "key": "observation",
                                "page": 1,
                            }
                        )
                    return json.dumps(
                        {
                            "action": "context_page",
                            "key": "observation",
                            "page": self.scanned,
                        }
                    )
                self.page = int(page.group("page"))
                self.key = key.group("key")
                self.stage = "after_page"
                return json.dumps(
                    {
                        "action": "context_page",
                        "key": self.key,
                        "page": self.page,
                    }
                )
            if self.stage == "after_page":
                self.page_response = last
                self.stage = "verdict"
                return json.dumps(
                    {
                        "verdict": "fail",
                        "summary": (
                            "The recorded long unit check fails with its "
                            "closing failure summary."
                        ),
                        "findings": [
                            {
                                "severity": "minor",
                                "issue": (
                                    "The recorded unit check still fails: "
                                    + LONG_OUTPUT_TAIL
                                ),
                                "suggestion": "Fix the failing check.",
                            }
                        ],
                    }
                )
        if "You review one release audit result" in system:
            return json.dumps(
                {
                    "decision": "agree",
                    "reason": (
                        "The failing recorded check supports the minor "
                        "finding."
                    ),
                    "findings": [
                        {
                            "index": 1,
                            "supported": True,
                            "reason": (
                                "The recorded failing check supports it."
                            ),
                            "evidence": LONG_OUTPUT_TAIL,
                        }
                    ],
                    "errors": [],
                }
            )
        return json.dumps({"action": "done", "summary": "unexpected"})


class LongOutputModelClient(ScriptedModelClient):
    """The deterministic external model service for the long-output scenario.

    Every stage under test stays real: command execution, observation
    pagination, page requests, reading earlier steps back and the session
    handoff. Only the model's answers are produced here, from what the prompt
    actually says, including a request for a page named by the manifest.
    """

    def __init__(self, counter: Path) -> None:
        super().__init__([])
        self.counter = Path(counter)
        self.actions: list[dict[str, Any]] = []
        self.handoff_sessions = 0
        self.stage = "initial"
        self.key = ""
        self.pages = 0
        self.chars = 0
        self.recall_total = 0
        self.page_requests = 0
        self.page_number = 0

    def _answer(self, action: dict[str, Any]) -> str:
        self.actions.append(action)
        return json.dumps(action)

    def complete(self, messages, model=None):  # noqa: ANN001
        self.requests.append(list(messages))
        last = str(messages[-1].content) if messages else ""
        if "Uncommitted product files:" in last:
            return self._answer(
                {"commit": [], "revert": [], "ignore": [], "escalate": []}
            )
        handoff_present = any(
            _HANDOFF_MARKER in str(message.content)
            for message in messages[1:]
        )
        if handoff_present:
            if messages and _HANDOFF_MARKER in str(messages[-1].content):
                self.handoff_sessions += 1
                if self.handoff_sessions > 1:
                    return self._answer(
                        {
                            "action": "done",
                            "summary": "stopped after a repeated handoff",
                        }
                    )
                if self.key and self.pages:
                    return self._answer(
                        {
                            "action": "context_page",
                            "key": self.key,
                            "page": self.pages,
                        }
                    )
                return self._answer({"action": "list_files", "path": "."})
            return self._answer(
                {
                    "action": "done",
                    "summary": "reached the end of the long output and finished",
                }
            )
        if self.stage == "initial":
            self.stage = "after_run"
            return self._answer(
                {
                    "action": "run",
                    "command": [*LONG_OUTPUT_COMMAND, str(self.counter)],
                }
            )
        if self.stage == "after_run":
            match = _LONG_OUTPUT_MANIFEST.search(last)
            key = _LONG_OUTPUT_KEY.search(last)
            if match is None or key is None:
                self.stage = "unparsed"
                return self._answer(
                    {
                        "action": "done",
                        "summary": "the prompt did not page the observation",
                    }
                )
            self.chars = int(match.group("chars"))
            self.pages = int(match.group("pages"))
            self.key = key.group("key")
            self.stage = "after_tail_page"
            return self._answer(
                {
                    "action": "context_page",
                    "key": self.key,
                    "page": self.pages,
                }
            )
        if self.stage == "after_tail_page":
            self.stage = "after_recall_manifest"
            return self._answer({"action": "recall", "from": 1, "count": 1})
        if self.stage == "after_recall_manifest":
            match = _RECALL_MANIFEST.search(last)
            if match is None:
                self.stage = "unparsed"
                return self._answer(
                    {
                        "action": "done",
                        "summary": "the read-back was not paged",
                    }
                )
            self.recall_total = int(match.group("chars"))
            self.stage = "after_recall_range"
            start = max(1, self.recall_total - 399)
            return self._answer(
                {
                    "action": "recall",
                    "from": 1,
                    "count": 1,
                    "start": start,
                    "end": self.recall_total,
                }
            )
        if self.stage == "after_recall_range":
            self.stage = "after_page_requests"
            self.page_requests = 0
            self.page_number = 2
            return self._answer(
                {
                    "action": "context_page",
                    "key": self.key,
                    "page": self.page_number,
                }
            )
        if self.stage == "after_page_requests":
            self.page_requests += 1
            if self.pages > 1 and self.page_requests > self.pages * 2:
                self.stage = "done"
                return self._answer(
                    {
                        "action": "done",
                        "summary": "the run did not hand off",
                    }
                )
            if self.pages > 1:
                self.page_number += 1
                if self.page_number > self.pages:
                    self.page_number = 2
                return self._answer(
                    {
                        "action": "context_page",
                        "key": self.key,
                        "page": self.page_number,
                    }
                )
        return self._answer({"action": "done", "summary": "finished"})


def _message_content(message: Any) -> str:
    return str(getattr(message, "content", message))


def _request_text(request: Sequence[Any]) -> str:
    return "\n".join(_message_content(message) for message in request)


def _last_content(request: Sequence[Any]) -> str:
    if not request:
        return ""
    return _message_content(request[-1])


def _is_handoff_request(request: Sequence[Any]) -> bool:
    return (
        len(request) == 2
        and _HANDOFF_MARKER in _message_content(request[-1])
    )


def _received_tail_line(text: str) -> str:
    prefix = "LONG-OUTPUT-FAILURE-SUMMARY"
    for line in text.splitlines():
        if line.startswith(prefix):
            return line
    return ""


def judge_long_output_scenario(
    observed: Mapping[str, Any],
) -> list[tuple[str, bool, str]]:
    """Judge what the model actually received in the long-output run.

    Every check names one property the scenario proves. A missing end, a
    whole oversized observation in a prompt or in the handoff state, or a
    repeated handoff turns its check red with that property named.
    """

    checks: list[tuple[str, bool, str]] = []
    requests = [list(request) for request in observed.get("requests") or []]
    actions = [dict(action) for action in observed.get("actions") or []]
    window = int(observed.get("window") or LONG_OUTPUT_WINDOW)
    model = str(observed.get("model") or "")
    budget = budget_for(window)
    usable = budget.usable
    expected = str(observed.get("expected_observation") or "")
    pages = command_output.page_count(expected) if expected else 0
    first_page = page_text(expected, 1) if expected else ""
    tail_page = page_text(expected, pages) if expected and pages else ""
    usages = [budget.usage(request, model) for request in requests]
    messages = [
        _message_content(message)
        for request in requests
        for message in request
    ]
    runs = int(observed.get("command_runs") or 0)

    observation_tokens = count_tokens(expected, model) if expected else 0
    checks.append(
        (
            "the single step produced output larger than the context window",
            bool(expected)
            and observation_tokens > window
            and runs >= 1,
            f"output {len(expected)} chars, {observation_tokens} tokens "
            f"> window {window}; command executions={runs}",
        )
    )

    whole = []
    for index, content in enumerate(messages):
        if expected and expected in content:
            whole.append(f"message {index}: the complete observation")
        elif LONG_OUTPUT_BEGIN in content and LONG_OUTPUT_MIDDLE in content:
            whole.append(f"message {index}: the first page with later text")
    checks.append(
        (
            "no observation larger than one page was handed whole to the model",
            not whole,
            "; ".join(whole)
            if whole
            else "the middle text stayed outside every prompt",
        )
    )

    paged_location = next(
        (
            (request_index, message_index)
            for request_index, request in enumerate(requests)
            for message_index, message in enumerate(request)
            if LONG_OUTPUT_BEGIN in _message_content(message)
        ),
        None,
    )
    paged = (
        _message_content(
            requests[paged_location[0]][paged_location[1]]
        )
        if paged_location is not None
        else ""
    )
    missing: list[str] = []
    if not paged:
        missing.append("the step prompt carrying the observation")
    else:
        if not first_page or first_page not in paged:
            missing.append("the first page")
        if not tail_page or tail_page not in paged:
            missing.append("the tail page")
        if expected and f"{len(expected)} chars" not in paged:
            missing.append("the full size in the manifest")
        if pages and f"{pages} page(s)" not in paged:
            missing.append("the page count in the manifest")
        if '"key": "obs-1"' not in paged:
            missing.append("the observation key in the manifest")
        if "context_page" not in paged:
            missing.append("how to ask for any page")
    used = (
        usages[paged_location[0]]
        if paged_location is not None and paged_location[0] < len(usages)
        else 0
    )
    checks.append(
        (
            "the prompt after the long step carried the first page, the tail "
            "page and the manifest",
            not missing,
            (
                f"first page {len(first_page)} chars, tail page "
                f"{len(tail_page)} chars, manifest {len(expected)} chars, "
                f"{pages} page(s), key obs-1; prompt {used}/{usable} tokens"
                if not missing
                else "missing " + ", ".join(missing)
                + f"; prompt {used}/{usable} tokens"
            ),
        )
    )

    received_tail = _received_tail_line(paged)
    end_ok = bool(
        paged
        and tail_page
        and tail_page in paged
        and received_tail == LONG_OUTPUT_TAIL
        and expected.endswith(LONG_OUTPUT_TAIL + "\n")
    )
    checks.append(
        (
            "the recorded end text the model received is exact and "
            "distinguishable from shortened output",
            end_ok,
            (
                f"exact end line received: {received_tail!r}"
                if end_ok
                else f"expected exact end line {LONG_OUTPUT_TAIL!r}; "
                f"received {received_tail!r}"
            ),
        )
    )

    max_usage = max(usages) if usages else 0
    over = [
        index for index, usage in enumerate(usages) if usage > usable
    ]
    checks.append(
        (
            "every model prompt stayed within the context budget",
            bool(usages) and not over,
            f"largest prompt {max_usage}/{usable} tokens over "
            f"{len(requests)} request(s)"
            + (f"; over budget at request(s) {over}" if over else ""),
        )
    )

    tail_action_index = next(
        (
            index
            for index, action in enumerate(actions)
            if str(action.get("action")) == "context_page"
            and str(action.get("key")) == "obs-1"
            and str(action.get("page")) == str(pages)
        ),
        None,
    )
    page_response = (
        _last_content(requests[tail_action_index + 1])
        if tail_action_index is not None
        and tail_action_index + 1 < len(requests)
        else ""
    )
    page_header = f"(page {pages}/{pages})"
    page_tail_line = _received_tail_line(page_response)
    page_ok = bool(
        tail_action_index is not None
        and page_response
        and page_header in page_response
        and tail_page
        and page_response.endswith(tail_page)
        and page_tail_line == LONG_OUTPUT_TAIL
        and runs == 1
    )
    checks.append(
        (
            "the tail page was obtained by asking for it without running the "
            "command again",
            page_ok,
            (
                f"requested obs-1 page {pages} of {pages}; received end line "
                f"{page_tail_line!r}; command executions={runs}"
                if page_ok
                else f"requested={tail_action_index is not None}, page "
                f"header={page_header in page_response}, exact tail page="
                f"{bool(tail_page and page_response.endswith(tail_page))}, "
                f"received end line {page_tail_line!r}, command "
                f"executions={runs}"
            ),
        )
    )

    unranged_index = next(
        (
            index
            for index, action in enumerate(actions)
            if str(action.get("action")) == "recall"
            and "start" not in action
            and "end" not in action
        ),
        None,
    )
    ranged_index = next(
        (
            index
            for index, action in enumerate(actions)
            if str(action.get("action")) == "recall"
            and "start" in action
            and "end" in action
        ),
        None,
    )
    recall_text = "step 1 [run]\n" + expected
    recall_total = len(recall_text)
    unranged_response = (
        _last_content(requests[unranged_index + 1])
        if unranged_index is not None and unranged_index + 1 < len(requests)
        else ""
    )
    ranged_response = (
        _last_content(requests[ranged_index + 1])
        if ranged_index is not None and ranged_index + 1 < len(requests)
        else ""
    )
    low = 0
    high = 0
    requested_slice = ""
    if ranged_index is not None:
        try:
            low = int(actions[ranged_index].get("start"))
            high = int(actions[ranged_index].get("end"))
        except (TypeError, ValueError):
            low = high = 0
        if 1 <= low <= high <= recall_total:
            requested_slice = recall_text[low - 1 : high]
    recall_paged_ok = bool(
        unranged_response
        and f"[recall: {recall_total} chars in steps 1..1" in unranged_response
        and "the tail" in unranged_response
        and "request any character range" in unranged_response
    )
    recall_range_ok = bool(
        ranged_response
        and requested_slice
        and f"showing characters {low}..{high} of {recall_total}"
        in ranged_response
        and ranged_response.endswith(requested_slice)
        and _received_tail_line(requested_slice) == LONG_OUTPUT_TAIL
    )
    recall_ok = recall_paged_ok and recall_range_ok and runs == 1
    recall_end = _received_tail_line(ranged_response)
    checks.append(
        (
            "reading the earlier step back returned its pages and the "
            "requested character range including its end",
            recall_ok,
            (
                f"paged read-back of {recall_total} chars; requested "
                f"characters {low}..{high} of {recall_total}; exact end line "
                f"received: {recall_end!r}; command executions={runs}"
                if recall_ok
                else f"paged read-back={recall_paged_ok}, requested range "
                f"{low}..{high} of {recall_total} returned="
                f"{recall_range_ok}, received end line {recall_end!r}, "
                f"command executions={runs}"
            ),
        )
    )

    transcript_observation = str(
        observed.get("transcript_observation") or ""
    )
    verified_pages: set[int] = set()
    mismatched_pages: list[int] = []
    for index, action in enumerate(actions):
        if (
            str(action.get("action")) != "context_page"
            or str(action.get("key")) != "obs-1"
        ):
            continue
        try:
            number = int(action.get("page") or 0)
        except (TypeError, ValueError):
            continue
        if not 1 <= number <= pages or index + 1 >= len(requests):
            continue
        if _is_handoff_request(requests[index + 1]):
            continue
        response = _last_content(requests[index + 1])
        expected_page = page_text(expected, number)
        if (
            f"(page {number}/{pages})" in response
            and response.endswith(expected_page)
        ):
            verified_pages.add(number)
        else:
            mismatched_pages.append(number)
    kept_ok = bool(
        expected
        and transcript_observation == expected
        and pages > 1
        and pages in verified_pages
        and not mismatched_pages
    )
    checks.append(
        (
            "the complete output stayed kept and reachable page by page",
            kept_ok,
            f"kept observation {len(transcript_observation)} chars exact="
            f"{transcript_observation == expected}; verified pages "
            f"{sorted(verified_pages)} of {pages}; mismatched pages "
            f"{mismatched_pages}",
        )
    )

    handoff_indices = [
        index
        for index, request in enumerate(requests)
        if _is_handoff_request(request)
    ]
    state_ok = False
    state_detail = "no handoff state was recorded"
    if handoff_indices:
        handoff_index = handoff_indices[0]
        handoff_text = _request_text(requests[handoff_index])
        state_usage = usages[handoff_index]
        middle_carried = LONG_OUTPUT_MIDDLE in handoff_text
        full_carried = bool(expected) and expected in handoff_text
        reference = "obs-1" in handoff_text and "context_page" in handoff_text
        next_session_page_ok = False
        for index in range(handoff_index, len(actions)):
            action = actions[index]
            if (
                str(action.get("action")) == "context_page"
                and str(action.get("key")) == "obs-1"
                and str(action.get("page")) == str(pages)
            ):
                if (
                    index + 1 < len(requests)
                    and not _is_handoff_request(requests[index + 1])
                ):
                    response = _last_content(requests[index + 1])
                    next_session_page_ok = bool(
                        tail_page
                        and response.endswith(tail_page)
                        and _received_tail_line(response) == LONG_OUTPUT_TAIL
                    )
                break
        state_ok = bool(
            state_usage <= usable
            and not middle_carried
            and not full_carried
            and reference
            and next_session_page_ok
        )
        state_detail = (
            f"handoff prompt {len(handoff_text)} chars, "
            f"{state_usage}/{usable} tokens; output text carried="
            f"{middle_carried or full_carried}; observation reference "
            f"present={reference}; next session reached the end through it="
            f"{next_session_page_ok}"
        )
    checks.append(
        (
            "the state handed to the next session carried no observation "
            "larger than the context budget and kept the observation "
            "reachable",
            state_ok,
            state_detail,
        )
    )

    context_stats = dict(observed.get("context_stats") or {})
    compactions = int(context_stats.get("compactions") or 0)
    sessions = int(context_stats.get("sessions") or 0)
    handoffs = len(handoff_indices)
    status = str(observed.get("status") or "")
    terminal_done = any(
        str(action.get("action")) == "done" for action in actions
    )
    handoff_ok = bool(
        handoffs == 1
        and sessions == 2
        and compactions == 1
        and status == "done"
        and terminal_done
    )
    handoff_note = (
        "repeated handoff; "
        if handoffs > 1
        else ("no handoff observed; " if handoffs == 0 else "")
    )
    checks.append(
        (
            "the run continued past the oversized observation without a "
            "second handoff",
            handoff_ok,
            handoff_note
            + f"session handoff prompts={handoffs}, sessions={sessions}, "
            f"compactions={compactions}, status={status}, terminal done="
            f"{terminal_done}",
        )
    )
    return checks


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo),
        capture_output=True,
        text=True,
        check=False,
    )


def make_fixture(root: Path) -> None:
    root.mkdir(parents=True)
    (root / "README.md").write_text(
        "# Fixture\n\nA local fixture.\n", encoding="utf-8"
    )
    # The accepted contract declares how the project is built, prepared and
    # exercised end to end; unit tests belong to the repository's own gate, so
    # the fixture declares no unit-test step.
    (root / "environment.yaml").write_text(
        "image: python:3.12-slim\n"
        "setup:\n"
        "  - '" + PREPARE + "'\n"
        "e2e:\n"
        "  - '" + EXERCISE + "'\n"
        "e2e_scenarios:\n"
        "  - " + json.dumps(EXERCISE + " :: first,second") + "\n"
        "env:\n"
        "  PYTHONPATH: src\n",
        encoding="utf-8",
    )
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = root.parent / "fixture-origin.git"
    git(root.parent, "init", "--bare", "-q", "-b", "main", str(origin))
    git(root, "remote", "add", "origin", str(origin))
    git(root, "push", "-q", "origin", "main")


def make_code_repo(root: Path) -> None:
    root.mkdir(parents=True)
    (root / "README.md").write_text(
        "# Code\n\nA sibling repository.\n", encoding="utf-8"
    )
    (root / "pyproject.toml").write_text(
        '[project]\nname = "code"\nversion = "0.1.0"\n',
        encoding="utf-8",
    )
    (root / ".gitignore").write_text("vendor/\n", encoding="utf-8")
    (root / "tests").mkdir()
    (root / "tests" / "test_versions.py").write_text(
        'ALPHA = "0.1.0-alpha.1"\n', encoding="utf-8"
    )
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = root.parent / "code-origin.git"
    git(root.parent, "init", "--bare", "-q", "-b", "main", str(origin))
    git(root, "remote", "add", "origin", str(origin))
    git(root, "push", "-q", "origin", "main")
    (root / "vendor").mkdir()
    (root / "vendor" / "lib.py").write_text(
        'VERSION = "0.1.0-alpha.1"\n', encoding="utf-8"
    )


def report(checks: list[tuple[str, bool, str]]) -> int:
    """Print every judged step and return the run's exit code.

    The run is green only when it judged at least one step and every one of
    them passed; a step that failed makes the run red.
    """

    print("=== CONTROL REPOSITORY E2E ===")
    for name, ok, detail in checks:
        suffix = f" [{detail}]" if detail else ""
        print(f"{'PASS' if ok else 'FAIL'} {name}{suffix}")
    failed = [name for name, ok, _ in checks if not ok]
    if not checks:
        print("FAIL no step was evaluated")
        return 1
    if failed:
        print("FAIL " + ", ".join(failed))
        return 1
    print("PASS control repository gate is green")
    return 0


def run_control_extraction(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    home = tmp / "home"
    home.mkdir()
    fixture = tmp / "fixture"
    make_fixture(fixture)
    code = tmp / "code"
    make_code_repo(code)
    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        # The provider's pause is in effect for the whole run; the answers of
        # this run come from outside the product, so no step may be held.
        peak_policy="off_peak",
        peak_hours="0-24",
        task_qa=True,
        task_review=True,
    )
    ledger = Ledger(settings.db_path)
    checks: list[tuple[str, bool, str]] = []
    try:
        adopted = adopt_repository(
            settings, ledger, str(fixture), brief="A fixture.", name="probe"
        )
        project = ledger.get_project(adopted.project_id)
        assert project is not None
        before = ProjectLayout.detect(project["workspace"])
        set_entries(
            before,
            [
                *entries(before),
                {
                    "id": "code",
                    "role": "application",
                    "provider": "local",
                    "url": str(tmp / "code-origin.git"),
                    "depends_on": ["main"],
                    "path": str(code),
                },
            ],
        )
        write_program(before, "probe", "")
        control = tmp / "probe-program"
        with patch(
            "forgel.adopt._maybe_create_remote", return_value=None
        ):
            result = extract_control(
                settings, ledger, project, str(control)
            )
        project = ledger.get_project(adopted.project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        checks.append(
            ("the control repository is separate",
             layout.control.resolve() == control.resolve(), str(layout.control))
        )
        checks.append(
            ("the working repository keeps its instructions",
             (layout.root / "FORGEL.md").is_file()
             and "program.yaml" not in
             (layout.root / "FORGEL.md").read_text(encoding="utf-8"), "")
        )
        checks.append(
            ("the control repository gets project instructions",
             (control / "FORGEL.md").is_file()
             and "program.yaml" in
             (control / "FORGEL.md").read_text(encoding="utf-8"), "")
        )
        program = (control / "program.yaml").read_text(encoding="utf-8")
        checks.append(
            ("both working repositories are in the program manifest",
             "../code" in program and "../fixture" in program, "")
        )
        acceptance = next(
            (item for item in entries(layout) if item["id"] == "e2e"), None
        )
        acceptance_path = (
            Path(str(acceptance["path"])) if acceptance is not None else None
        )
        checks.append(
            ("the acceptance repository is recorded",
             acceptance_path is not None
             and (acceptance_path / "environment.yaml").is_file(),
             str(acceptance_path))
        )
        declaration = load_e2e_environment(layout)
        checks.append(
            ("the acceptance repository declares the e2e commands",
             declaration is not None
             and declaration.repo == "e2e"
             and list(declaration.e2e) == [EXERCISE],
             str(declaration.e2e if declaration else ""))
        )
        checks.append(
            ("the acceptance repository names the scenarios each exposes",
             declaration is not None
             and declaration.scenarios(EXERCISE) == ("first", "second"),
             "")
        )
        checks.append(
            ("the acceptance repository prepares by installing the engine",
             declaration is not None
             and any(
                 item.startswith("python -m pip install forgel==")
                 for item in declaration.setup
             )
             and "PYTHONPATH" not in declaration.env_map,
             "")
        )
        working_contract = load_environment(layout)
        checks.append(
            ("the working repository declares no e2e runs",
             working_contract is not None
             and not working_contract.e2e
             and not working_contract.e2e_scenarios
             and not working_contract.e2e_requires,
             "")
        )
        checks.append(
            ("the working repository keeps its own declarations",
             working_contract is not None
             and working_contract.image == "python:3.12-slim"
             and list(working_contract.setup) == [PREPARE]
             and working_contract.env_map.get("PYTHONPATH") == "src",
             "")
        )
        checks.append(
            ("the acceptance repository holds no QA stage logic",
             acceptance_path is not None
             and sorted(
                 item.name
                 for item in acceptance_path.iterdir()
                 if item.name != ".git"
             )
             == ["README.md", "environment.yaml"],
             "")
        )
        if acceptance_path is not None:
            written = (acceptance_path / "environment.yaml").read_text(
                encoding="utf-8"
            )
            ensure_e2e_location(settings, ledger, project)
            repeated = load_environment(layout)
            checks.append(
                ("preparing the project again keeps one declaration",
                 (acceptance_path / "environment.yaml").read_text(
                     encoding="utf-8"
                 )
                 == written
                 and repeated is not None
                 and not repeated.e2e,
                 "")
            )
        corigin = tmp / "program-origin.git"
        git(tmp, "init", "--bare", "-q", "-b", "main", str(corigin))
        git(control, "remote", "add", "origin", str(corigin))
        git(control, "push", "-q", "origin", "HEAD:main")
        client = ScriptedModelClient(
            [
                json.dumps(PLAN),
                json.dumps(SPEC),
                json.dumps(CRITIC),
            ]
        )
        with installed_engine(engine_version.engine_version()):
            plan = plan_project(
                settings, ledger, project, "Add a greeting.", client=client,
                log=lambda _m: None,
            )
        checks.append(("the plan is recorded", len(plan.tasks) == 1, ""))
        release_id = str(list_releases(layout)[0]["id"])
        client = ControlFinalizerClient(
            [
                json.dumps(AGENT_WRITE),
                json.dumps(AGENT_DONE),
                json.dumps(COMMIT),
                json.dumps(REVIEW),
                json.dumps(GATE_AGREE),
                json.dumps(AUDIT),
                json.dumps(GATE_AGREE),
                json.dumps(FINALIZER),
            ]
        )
        with installed_engine(engine_version.engine_version()):
            run_once(settings, ledger, log=lambda _m: None, client=client)
            task_id = str(plan.tasks[0]["task_id"])
            stored = get_task(layout, task_id) or {}
            result = dict(stored.get("result") or {})
        checks.append(
            ("the task is accepted", stored.get("status") == "done", str(stored.get("status")))
        )
        checks.append(
            ("the control task exists",
             (control / "docs/program/tasks" / f"{task_id}.json").is_file(), "")
        )
        alpha = "v0.1.0-alpha.1"
        checks.append(
            ("the reviewed feature has an internal alpha tag",
             alpha in git(code, "tag", "--list").stdout
             and alpha in git(tmp / "code-origin.git", "tag", "--list").stdout,
             "")
        )
        checks.append(
            ("the declared version is the internal alpha",
             'version = "0.1.0-alpha.1"' in
             (code / "pyproject.toml").read_text(encoding="utf-8"), "")
        )
        checks.append(
            ("the final version is not present before publication",
             "v0.1.0\n" not in "\n" + git(code, "tag", "--list").stdout,
             "")
        )
        with installed_engine(engine_version.engine_version()):
            run_once(settings, ledger, log=lambda _m: None, client=client)
        code_tags = git(code, "tag", "--list").stdout.splitlines()
        origin_tags = git(
            tmp / "code-origin.git", "tag", "--list"
        ).stdout.splitlines()
        checks.append(
            ("the release is published",
             "v0.1.0" in code_tags and "v0.1.0" in origin_tags,
             f"local={code_tags} origin={origin_tags}")
        )
        checks.append(
            ("tests and ignored files keep their internal versions",
             "0.1.0-alpha.1" in
             (code / "tests" / "test_versions.py").read_text(encoding="utf-8")
             and "0.1.0-alpha.1" in
             (code / "vendor" / "lib.py").read_text(encoding="utf-8"), "")
        )
        product_files = [
            str(path)
            for path in git(code, "ls-files").stdout.splitlines()
            if not str(path).startswith(("tests/", "test/"))
        ]
        product_texts = {
            path: (code / path).read_text(encoding="utf-8")
            for path in product_files
        }
        alpha_left = [
            path
            for path, text in product_texts.items()
            if "0.1.0-alpha.1" in text
        ]
        pyproject_text = product_texts.get("pyproject.toml", "")
        checks.append(
            ("the finalizer replaced the internal version in every product "
             "file",
             bool(product_files)
             and not alpha_left
             and 'version = "0.1.0"' in pyproject_text
             and "alpha" not in pyproject_text,
             f"alpha in {alpha_left}")
        )
        declared = {
            path: VERSION_DECLARATION.findall(text)
            for path, text in product_texts.items()
        }
        declared_versions = {
            version
            for values in declared.values()
            for version in values
        }
        checks.append(
            ("all the product files show one and the same final version",
             declared_versions == {"0.1.0"},
             str(declared))
        )
        local_status = git(control, "status", "--porcelain").stdout.strip()
        local_head = git(control, "rev-parse", "HEAD").stdout.strip()
        remote_head = git(
            corigin, "rev-parse", "refs/heads/main"
        ).stdout.strip()
        release_record = (
            f"docs/program/releases/{release_id}/release.json"
        )
        local_release = (control / release_record).read_text(
            encoding="utf-8"
        )
        published_release = git(
            corigin, "show", f"main:{release_record}"
        ).stdout
        try:
            release_data = json.loads(local_release)
        except json.JSONDecodeError:
            release_data = {}
        checks.append(
            ("the control repository has no pending local change",
             not local_status,
             local_status)
        )
        checks.append(
            ("the published control copy contains the published control state",
             bool(local_head)
             and local_head == remote_head
             and published_release == local_release,
             f"local={local_head} remote={remote_head}")
        )
        checks.append(
            ("the published release record reports complete publication",
             str(release_data.get("status") or "")
             in {"tagged", "released"}
             and bool(release_data.get("versions_finalized"))
             and bool(release_data.get("version_replacements")),
             str(release_data.get("status")))
        )
        checks.append(
            ("the task result names the internal version",
             str((result.get("prerelease") or {}).get("version")) == "0.1.0-alpha.1",
             str(result.get("prerelease")))
        )
    except Exception:
        checks.append(("the driver did not crash", False, traceback.format_exc(limit=5)))
    finally:
        ledger.close()
    return checks


def make_acceptance_fixture(root: Path) -> None:
    root.mkdir(parents=True)
    (root / "README.md").write_text(
        "# Fixture\n\nA local fixture.\n", encoding="utf-8"
    )
    (root / "environment.yaml").write_text(
        "image: python:3.12-slim\n"
        "repo: main\n"
        "setup:\n  - " + json.dumps(PREPARE) + "\n"
        "env:\n  PYTHONPATH: src\n",
        encoding="utf-8",
    )
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(
        root,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    origin = root.parent / "fixture-origin.git"
    git(root.parent, "init", "--bare", "-q", "-b", "main", str(origin))
    git(root, "remote", "add", "origin", str(origin))
    git(root, "push", "-q", "origin", "main")


def add_acceptance_material(fixture: Path) -> None:
    (fixture / "e2e").mkdir()
    (fixture / "e2e" / "check.py").write_text(
        ACCEPTANCE_SCRIPT, encoding="utf-8"
    )
    (fixture / "environment.yaml").write_text(
        "image: python:3.12-slim\n"
        "repo: main\n"
        "setup:\n  - " + json.dumps(PREPARE) + "\n"
        "e2e:\n  - " + json.dumps(ACCEPTANCE_COMMAND) + "\n"
        "e2e_scenarios:\n"
        "  - " + json.dumps(ACCEPTANCE_COMMAND + " :: first,second") + "\n"
        "env:\n  PYTHONPATH: src\n",
        encoding="utf-8",
    )
    git(fixture, "add", "e2e", "environment.yaml")
    git(
        fixture,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "declare acceptance scenarios",
    )


def make_minimal_acceptance_project(
    root: Path, version: str | None
) -> tuple[Path, Path]:
    main = root / "main"
    (main / ".forgel").mkdir(parents=True)
    control = root / "program"
    control.mkdir()
    acceptance = root / "acceptance"
    acceptance.mkdir()
    (main / ".forgel" / "project.json").write_text(
        json.dumps(
            {
                "id": "mini",
                "name": "mini",
                "layout": "linked",
                "mode": "brownfield",
                "control": str(control),
                "repos": [
                    {
                        "id": "main",
                        "path": ".",
                        "role": "application",
                    },
                    {
                        "id": "e2e",
                        "path": "../acceptance",
                        "role": "acceptance",
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    if version is not None:
        (acceptance / "environment.yaml").write_text(
            "image: python:3.12-slim\n"
            "repo: e2e\n"
            "setup:\n  - "
            + json.dumps(f"python -m pip install forgel=={version}")
            + "\n"
            "e2e:\n  - " + json.dumps(ACCEPTANCE_COMMAND) + "\n"
            "e2e_scenarios:\n"
            "  - " + json.dumps(ACCEPTANCE_COMMAND + " :: first,second") + "\n",
            encoding="utf-8",
        )
        (acceptance / "e2e").mkdir()
        (acceptance / "e2e" / "check.py").write_text(
            ACCEPTANCE_SCRIPT, encoding="utf-8"
        )
    return main, acceptance


def run_acceptance_e2e(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    home = tmp / "home"
    home.mkdir()
    fixture = tmp / "fixture"
    make_acceptance_fixture(fixture)
    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        peak_policy="off_peak",
        peak_hours="0-24",
        task_qa=True,
        task_review=True,
    )
    ledger = Ledger(settings.db_path)
    checks: list[tuple[str, bool, str]] = []
    try:
        adopted = adopt_repository(
            settings, ledger, str(fixture), brief="A fixture.", name="probe"
        )
        project = ledger.get_project(adopted.project_id)
        assert project is not None
        add_acceptance_material(fixture)
        control = tmp / "probe-program"
        with patch(
            "forgel.adopt._maybe_create_remote", return_value=None
        ):
            extract_control(
                settings, ledger, project, str(control)
            )
        project = ledger.get_project(adopted.project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        acceptance = next(
            (
                item
                for item in entries(layout)
                if item["id"] == "e2e"
            ),
            None,
        )
        acceptance_path = (
            Path(str(acceptance["path"])) if acceptance is not None else None
        )
        checks.append(
            (
                "the separated project has an acceptance repository",
                acceptance_path is not None
                and acceptance_path.is_dir(),
                str(acceptance_path),
            )
        )
        checks.append(
            (
                "the scenario material lives in the acceptance repository",
                acceptance_path is not None
                and (acceptance_path / "e2e" / "check.py").is_file()
                and not (fixture / "e2e").exists(),
                "",
            )
        )
        checks.append(
            (
                "the working repository holds no engine sources",
                not (fixture / "src" / "forgel").exists()
                and not (fixture / "forgel").exists(),
                "",
            )
        )
        target = engine_version.engine_version()
        declaration = load_e2e_environment(layout)
        working_contract = load_environment(layout)
        checks.append(
            (
                "the acceptance repository declaration is read, not the "
                "working repository's",
                declaration is not None
                and declaration.repo == "e2e"
                and list(declaration.e2e) == [ACCEPTANCE_COMMAND]
                and declaration.scenarios(ACCEPTANCE_COMMAND)
                == ("first", "second")
                and working_contract is not None
                and not working_contract.e2e
                and not working_contract.e2e_scenarios,
                "",
            )
        )
        checks.append(
            (
                "the declaration names the installed engine version",
                declaration is not None
                and any(
                    f"forgel=={target}" in item
                    for item in declaration.setup
                )
                and "PYTHONPATH" not in declaration.env_map,
                str(declaration.setup if declaration else ""),
            )
        )
        declaration_path = (
            acceptance_path / "environment.yaml"
            if acceptance_path is not None
            else None
        )
        declared_before = (
            declaration_path.read_bytes()
            if declaration_path is not None
            else b""
        )
        task = create_task(
            layout,
            "Exercise the acceptance scenarios",
            ["Run the declared end-to-end scenarios."],
            ["The scenarios run from the acceptance repository."],
            repo_id="main",
            test_command=["python", "-c", "print('unit ok')"],
            e2e=[{"command": ACCEPTANCE_COMMAND, "scenarios": ["second"]}],
        )
        update_task(
            layout,
            task["id"],
            status="done",
            result={"files_changed": ["main.py"], "summary": "kept"},
        )
        with installed_engine(target):
            qa = run_task_qa(
                settings, ledger, project, task, log=lambda _m: None
            )
            e2e_checks = [
                item for item in qa.checks if item.get("scope") == "e2e"
            ]
            checks.append(
                (
                    "the task e2e check runs the declared scenario from the "
                    "acceptance repository",
                    qa.status == "pass"
                    and bool(e2e_checks)
                    and acceptance_path is not None
                    and e2e_checks[0]["repo"] == "e2e"
                    and Path(
                        str(e2e_checks[0].get("workdir") or "")
                    ).resolve()
                    == acceptance_path.resolve()
                    and "FORGEL_E2E_SCENARIOS=second"
                    in str(e2e_checks[0]["command"])
                    and "ACCEPTANCE_E2E second" in qa.output
                    and "unit ok" in qa.output,
                    f"status={qa.status} checks={e2e_checks} "
                    f"output={qa.output[-300:]!r}",
                )
            )
            e2e_text, failures = _run_program_e2e(
                layout, ScriptedModelClient([]), lambda _m: None
            )
        checks.append(
            (
                "the release-level e2e run exercises the acceptance "
                "repository declaration",
                not failures
                and "exit 0" in e2e_text
                and "ACCEPTANCE_E2E" in e2e_text
                and acceptance_path is not None
                and str(acceptance_path.resolve()) in e2e_text,
                e2e_text[-300:],
            )
        )
        checks.append(
            (
                "the launch declaration is unchanged by the verification",
                declaration_path is not None
                and declaration_path.read_bytes() == declared_before,
                "",
            )
        )
        matching_main, _matching = make_minimal_acceptance_project(
            tmp / "matching", version=target
        )
        with installed_engine(target):
            matching_text, matching_failures = _run_program_e2e(
                ProjectLayout.detect(matching_main),
                ScriptedModelClient([]),
                lambda _m: None,
            )
        checks.append(
            (
                "the declared version succeeds when that installed engine "
                "version is installed",
                not matching_failures
                and "exit 0" in matching_text
                and "ACCEPTANCE_E2E" in matching_text,
                matching_text[-300:],
            )
        )
        unavailable_main, _unavailable = make_minimal_acceptance_project(
            tmp / "unavailable", version="0.0.0-unavailable"
        )
        unavailable_text, unavailable_failures = _run_program_e2e(
            ProjectLayout.detect(unavailable_main),
            ScriptedModelClient([]),
            lambda _m: None,
        )
        checks.append(
            (
                "an unavailable declared engine version fails instead of "
                "using working-repository sources",
                bool(unavailable_failures)
                and "0.0.0-unavailable" in unavailable_text
                and "unavailable" in unavailable_text,
                unavailable_text[-300:],
            )
        )
        wrong_main, _wrong = make_minimal_acceptance_project(
            tmp / "wrong-engine", version=target
        )
        with installed_engine("9.9.9"):
            wrong_text, wrong_failures = _run_program_e2e(
                ProjectLayout.detect(wrong_main),
                ScriptedModelClient([]),
                lambda _m: None,
            )
        checks.append(
            (
                "a different installed engine version fails the declared run",
                bool(wrong_failures)
                and "9.9.9" in wrong_text
                and "unavailable" in wrong_text
                and "ACCEPTANCE_E2E" not in wrong_text,
                wrong_text[-300:],
            )
        )
        missing_main, _missing = make_minimal_acceptance_project(
            tmp / "missing", version=None
        )
        missing_text, missing_failures = _run_program_e2e(
            ProjectLayout.detect(missing_main),
            ScriptedModelClient([]),
            lambda _m: None,
        )
        checks.append(
            (
                "a missing acceptance declaration fails and states what "
                "must be provided",
                bool(missing_failures)
                and "no readable e2e launch declaration" in missing_text
                and "environment.yaml" in missing_text,
                missing_text[-300:],
            )
        )
    except Exception:
        checks.append(
            ("the driver did not crash", False, traceback.format_exc(limit=5))
        )
    finally:
        ledger.close()
    return checks


def _long_output_project(
    base: Path,
    name: str,
    *,
    test_commands: Sequence[str] = (),
) -> tuple[Settings, Ledger, dict[str, Any], ProjectLayout, Path, str]:
    """A fresh project whose one real command produces the long failure."""

    base.mkdir(parents=True)
    home = base / "home"
    home.mkdir()
    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        peak_policy="off_peak",
        peak_hours="0-24",
        task_qa=True,
        task_review=True,
    )
    ledger = Ledger(settings.db_path)
    project_id = create_project(
        settings,
        ledger,
        name,
        "A project whose check output is long.",
        mode="brownfield",
    )
    project = ledger.get_project(project_id)
    assert project is not None
    layout = ProjectLayout.detect(project["workspace"])
    write_text(
        layout.control / "forgel.toml",
        render_project_config(
            name,
            qa_runtime="local",
            model_context_window=LONG_OUTPUT_WINDOW,
            model_peak_policy="off_peak",
        ),
    )
    bare = home / "main.git"
    git(home, "init", "--bare", "-q", str(bare))
    git(bare, "symbolic-ref", "HEAD", "refs/heads/main")
    set_entries(
        layout,
        [
            {
                "id": "main",
                "role": "application",
                "provider": "local",
                "url": str(bare),
                "depends_on": [],
                "test": list(test_commands),
            }
        ],
    )
    write_program(layout, name, "")
    repo = layout.repo_path("main")
    git(home, "clone", "-q", str(bare), str(repo))
    (repo / "README.md").write_text("# Long output\n", encoding="utf-8")
    (repo / ".gitignore").write_text(".forgel/\n", encoding="utf-8")
    (repo / "long_failure.py").write_text(LONG_OUTPUT_SCRIPT, encoding="utf-8")
    git(repo, "add", "-A")
    git(
        repo,
        "-c",
        "user.name=Fix",
        "-c",
        "user.email=f@example.com",
        "commit",
        "-q",
        "-m",
        "initial",
    )
    git(repo, "push", "-q", "origin", "main")
    sha = git(repo, "rev-parse", "HEAD").stdout.strip()
    return settings, ledger, project, layout, repo, sha


def _long_output_review_case(
    base: Path, name: str
) -> tuple[
    Settings,
    Ledger,
    dict[str, Any],
    ProjectLayout,
    dict[str, Any],
    Path,
]:
    settings, ledger, project, layout, _repo, sha = _long_output_project(
        base, name
    )
    counter = base / "command-runs.txt"
    criterion = (
        "The long check keeps its failure summary at the end of its output."
    )
    task = create_task(
        layout,
        "Run a long failing check",
        ["The project runs a check whose output is longer than one page."],
        [criterion],
        repo_id="main",
        test_command=["python3", "long_failure.py", str(counter)],
    )
    update_task(
        layout,
        task["id"],
        result={
            "summary": "A task whose check fails with a long output.",
            "files_changed": ["long_failure.py"],
            "git": {"base": sha, "head": sha},
        },
    )
    qa = run_task_qa(settings, ledger, project, task, log=lambda _m: None)
    if qa.status != "fail":
        raise AssertionError(
            f"the long check did not fail as expected: {qa.status}"
        )
    stored = get_task(layout, task["id"]) or task
    return settings, ledger, project, layout, stored, counter


def _long_output_review_proof(
    base: Path,
) -> list[tuple[str, bool, str]]:
    """The real review path with a real long failed check and its tail."""

    checks: list[tuple[str, bool, str]] = []
    criterion = (
        "The long check keeps its failure summary at the end of its output."
    )
    (
        settings,
        ledger,
        project,
        _layout,
        stored,
        counter,
    ) = _long_output_review_case(base / "review", "long-review")
    try:
        failing = next(
            item
            for item in stored["result"]["qa"]["checks"]
            if item["verdict"] == "fail"
        )
        output = str(failing["output"])
        total = command_output.page_count(output)
        first = command_output.page(output, 1)
        tail = command_output.page(output, total)
        runs = (
            len(counter.read_text(encoding="utf-8").splitlines())
            if counter.is_file()
            else 0
        )
        page_request = json.dumps(
            {
                "action": "context_page",
                "key": "check-output:1",
                "page": total,
            }
        )
        fail_reply = json.dumps(
            {
                "verdict": "fail",
                "summary": (
                    "The long failing check ends with its failure summary."
                ),
                "requirements": [
                    {
                        "requirement": criterion,
                        "verdict": "fail",
                        "note": "the check failed",
                    }
                ],
                "blocking": [
                    "The long check still fails: " + LONG_OUTPUT_TAIL
                ],
            }
        )
        gate_reply = json.dumps(
            {
                "decision": "agree",
                "reason": (
                    "The recorded failing check supports the finding."
                ),
                "findings": [
                    {
                        "index": 1,
                        "supported": True,
                        "reason": (
                            "The recorded failing check supports it."
                        ),
                        "evidence": LONG_OUTPUT_TAIL,
                    }
                ],
                "errors": [],
            }
        )
        client = ScriptedModelClient(
            [page_request, fail_reply, gate_reply]
        )
        result = run_task_review(
            settings,
            ledger,
            project,
            stored,
            client,
            log=lambda _m: None,
        )
        prompt = (
            str(client.requests[0][1].content)
            if client.requests
            else ""
        )
        page_reply = (
            str(client.requests[1][-1].content)
            if len(client.requests) > 1
            else ""
        )
        failed_section = (
            prompt.split("Failed check output:", 1)[1].split(
                "Test removals detected", 1
            )[0]
            if "Failed check output:" in prompt
            else ""
        )
        material_ok = bool(
            total > 1
            and first in failed_section
            and tail in failed_section
            and f"{len(output)} chars" in failed_section
            and f"{total} page(s)" in failed_section
            and '"key": "check-output:1"' in failed_section
            and "context_page" in failed_section
            and LONG_OUTPUT_BEGIN in failed_section
            and LONG_OUTPUT_TAIL in failed_section
            and LONG_OUTPUT_MIDDLE not in failed_section
            and output not in failed_section
        )
        checks.append(
            (
                "the reviewer material carries a long failed check's first "
                "page, tail page and manifest",
                material_ok,
                (
                    f"first page {len(first)} chars, tail page {len(tail)} "
                    f"chars, full size {len(output)} chars, {total} page(s), "
                    "tail named, middle outside the material"
                    if material_ok
                    else "missing tail or an undivided long output in the "
                    f"reviewer material: total={total}, "
                    f"first={first in failed_section}, "
                    f"tail={tail in failed_section}, "
                    f"size={f'{len(output)} chars' in failed_section}, "
                    f"pages={f'{total} page(s)' in failed_section}, "
                    f"undivided={output in failed_section}, "
                    f"middle={LONG_OUTPUT_MIDDLE in failed_section}"
                ),
            )
        )
        page_ok = bool(
            result.status == "fail"
            and total > 1
            and f"(page {total}/{total})" in page_reply
            and tail in page_reply
            and LONG_OUTPUT_TAIL in page_reply
            and "context_page" in failed_section
            and runs == 1
        )
        checks.append(
            (
                "the reviewer reads the stored tail page without running "
                "the check again",
                page_ok,
                (
                    f"requested page {total} of {total}; exact tail received="
                    f"{tail in page_reply}; end line="
                    f"{LONG_OUTPUT_TAIL in page_reply}; status="
                    f"{result.status}; command executions={runs}"
                ),
            )
        )
    finally:
        ledger.close()
    (
        settings2,
        ledger2,
        project2,
        layout2,
        stored2,
        counter2,
    ) = _long_output_review_case(base / "review-withheld", "long-review-withheld")
    try:
        runs2 = (
            len(counter2.read_text(encoding="utf-8").splitlines())
            if counter2.is_file()
            else 0
        )
        client2 = ScriptedModelClient([])
        with patch(
            "forgel.task_review._review_material_text",
            return_value="(withheld)",
        ):
            withheld = run_task_review(
                settings2,
                ledger2,
                project2,
                stored2,
                client2,
                log=lambda _m: None,
            )
        final = get_task(layout2, stored2["id"]) or stored2
        review = dict((final.get("result") or {}).get("review") or {})
        withheld_ok = bool(
            withheld.status == "fail"
            and "missing tail" in withheld.summary
            and any("missing tail" in item for item in withheld.blocking)
            and "missing tail" in str(review.get("summary") or "")
            and not client2.requests
            and runs2 == 1
            and final.get("status") != "done"
        )
        checks.append(
            (
                "a withheld reviewer tail is reported as failed naming the "
                "missing tail",
                withheld_ok,
                (
                    f"status={withheld.status}, missing tail named="
                    f"{'missing tail' in withheld.summary}, "
                    f"model calls={len(client2.requests)}, command "
                    f"executions={runs2}, summary={withheld.summary!r}"
                ),
            )
        )
    finally:
        ledger2.close()
    return checks


def _long_output_audit_proof(
    base: Path,
) -> list[tuple[str, bool, str]]:
    """The real release audit path with a real long failed unit command."""

    checks: list[tuple[str, bool, str]] = []
    counter = base / "audit-runs.txt"
    (
        settings,
        ledger,
        project,
        layout,
        _repo,
        sha,
    ) = _long_output_project(
        base / "audit",
        "long-audit",
        test_commands=[f"python3 long_failure.py {counter}"],
    )
    try:
        release_id = "20990101000000_long-output-audit"
        criterion = (
            "The long check keeps its failure summary at the end of its "
            "output."
        )
        task = create_task(
            layout,
            "Run a long failing check",
            ["The project runs a check whose output is longer than one page."],
            [criterion],
            repo_id="main",
            release_id=release_id,
        )
        update_task(
            layout,
            task["id"],
            status="done",
            result={
                "summary": "A task whose check fails with a long output.",
                "files_changed": ["long_failure.py"],
                "git": {"base": sha, "head": sha},
                "qa": {"status": "pass"},
                "review": {"status": "pass"},
            },
        )
        stored_task = get_task(layout, task["id"]) or task
        release = {
            "id": release_id,
            "project": "long-audit",
            "title": "Long output audit",
            "request": "Deliver a long failing check.",
            "status": "running",
            "release_class": "minor",
            "plan_id": "",
            "created_at": "2026-12-24T00:00:00+00:00",
            "repos": {
                "main": {
                    "base_sha": sha,
                    "base_version": "0.1.0",
                    "version": "0.1.0",
                    "status": "pending",
                }
            },
            "tasks": [stored_task["id"]],
            "scope": {},
        }
        save_release(layout, release)
        loaded = load_release(layout, release_id) or release
        client = LongOutputAuditClient()
        passed = audit_release(
            settings,
            layout,
            project,
            loaded,
            [stored_task],
            client,
            log=lambda _m: None,
            ledger=ledger,
        )
        runs = (
            len(counter.read_text(encoding="utf-8").splitlines())
            if counter.is_file()
            else 0
        )
        material = client.material
        total = client.page
        material_ok = bool(
            passed
            and total > 1
            and LONG_OUTPUT_BEGIN in material
            and LONG_OUTPUT_TAIL in material
            and LONG_OUTPUT_MIDDLE not in material
            and f'"tail_page": {total}' in material
            and f'"output_pages": {total}' in material
            and '"output_key": "output:unit:1"' in material
            and "chars" in material
            and "context_page" in material
        )
        checks.append(
            (
                "the audit material carries a long failed command's first "
                "page, tail page, full size, page count and tail page record",
                material_ok,
                (
                    f"parsed output {client.key or '(none)'} tail page "
                    f"{total}; first and tail present="
                    f"{LONG_OUTPUT_BEGIN in material and LONG_OUTPUT_TAIL in material}; "
                    f"record tail_page={f'\"tail_page\": {total}' in material}; "
                    f"middle outside the material="
                    f"{LONG_OUTPUT_MIDDLE not in material}; "
                    f"command executions={runs}"
                    if material_ok
                    else f"missing tail or undivided output in the audit "
                    f"material (missing tail named by tail_page={total}): "
                    f"passed={passed}, key={client.key!r}, total={total}, "
                    f"begin={LONG_OUTPUT_BEGIN in material}, "
                    f"tail={LONG_OUTPUT_TAIL in material}, "
                    f"middle={LONG_OUTPUT_MIDDLE in material}, "
                    f"record_tail={f'\"tail_page\": {total}' in material}, "
                    f"page_response_has_tail={LONG_OUTPUT_TAIL in client.page_response}"
                ),
            )
        )
        page_ok = bool(
            passed
            and total > 1
            and f"(page {total}/{total})" in client.page_response
            and LONG_OUTPUT_TAIL in client.page_response
            and runs == 1
        )
        checks.append(
            (
                "the auditor reads the stored tail page without running the "
                "command again",
                page_ok,
                (
                    f"requested {client.key} page {total} of {total}; exact "
                    f"end line received={LONG_OUTPUT_TAIL in client.page_response}; "
                    f"command executions={runs}"
                ),
            )
        )
        loaded2 = load_release(layout, release_id) or loaded
        client2 = ScriptedModelClient([])
        with patch(
            "forgel.release_train._audit_material",
            side_effect=lambda window: window.render(),
        ):
            withheld = audit_release(
                settings,
                layout,
                project,
                loaded2,
                [stored_task],
                client2,
                log=lambda _m: None,
                ledger=ledger,
            )
        final = load_release(layout, release_id) or {}
        audit = dict(final.get("audit") or {})
        report_path = layout.artifact(
            f"docs/program/releases/{release_id}/audit.md"
        )
        report = (
            report_path.read_text(encoding="utf-8")
            if report_path.is_file()
            else ""
        )
        runs_after = (
            len(counter.read_text(encoding="utf-8").splitlines())
            if counter.is_file()
            else 0
        )
        withheld_ok = bool(
            not withheld
            and audit.get("verdict") == "fail"
            and "missing tail" in str(audit.get("summary") or "")
            and f"tail page {total} of {total}" in str(audit.get("summary") or "")
            and "missing tail" in report
            and not client2.requests
            and runs_after == runs
            and final.get("status") not in {"ready", "tagged", "released"}
        )
        checks.append(
            (
                "a withheld release audit tail is reported as failed naming "
                "the missing tail",
                withheld_ok,
                (
                    f"verdict={audit.get('verdict')}, missing tail named="
                    f"{'missing tail' in str(audit.get('summary') or '')}, "
                    f"report names it={'missing tail' in report}, model "
                    f"calls={len(client2.requests)}, command executions="
                    f"{runs_after}, summary={audit.get('summary')!r}"
                ),
            )
        )
    finally:
        ledger.close()
    return checks


def run_long_output_reading_roles(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    """A single step's output larger than the context window reaches the model.

    The scenario starts from its own fresh home, project and repository. The
    project gives the model a small context window, and one real command run
    for the task produces output larger than that whole window, ending with a
    distinctive failure summary. The product's own coding agent runs the
    command, pages the observation into the prompt, serves the page requests
    and the read-back by character range, and hands the bounded state to the
    next session. The recorded prompts show what the model actually received.
    """

    home = tmp / "home"
    home.mkdir()
    settings = Settings(
        home=home,
        registry_path=ROOT / "registry" / "recipes.json",
        templates_path=ROOT / "src" / "forgel" / "templates",
        jurisdiction_path=ROOT / "jurisdiction",
        qa_runtime="local",
        sandbox="local",
        peak_policy="off_peak",
        peak_hours="0-24",
        task_qa=True,
        task_review=True,
    )
    ledger = Ledger(settings.db_path)
    checks: list[tuple[str, bool, str]] = []
    try:
        project_id = create_project(
            settings,
            ledger,
            "long-output",
            "A project whose check output is long.",
            mode="brownfield",
        )
        project = ledger.get_project(project_id)
        assert project is not None
        layout = ProjectLayout.detect(project["workspace"])
        write_text(
            layout.control / "forgel.toml",
            render_project_config(
                "long-output",
                qa_runtime="local",
                model_context_window=LONG_OUTPUT_WINDOW,
                model_peak_policy="off_peak",
            ),
        )
        bare = home / "main.git"
        git(home, "init", "--bare", "-q", str(bare))
        git(bare, "symbolic-ref", "HEAD", "refs/heads/main")
        set_entries(
            layout,
            [
                {
                    "id": "main",
                    "role": "application",
                    "provider": "local",
                    "url": str(bare),
                    "depends_on": [],
                    "test": [],
                }
            ],
        )
        write_program(layout, "long-output", "")
        repo = layout.repo_path("main")
        git(home, "clone", "-q", str(bare), str(repo))
        (repo / "README.md").write_text("# Long output\n", encoding="utf-8")
        (repo / ".gitignore").write_text(".forgel/\n", encoding="utf-8")
        (repo / "long_failure.py").write_text(
            LONG_OUTPUT_SCRIPT, encoding="utf-8"
        )
        git(repo, "add", "-A")
        git(
            repo,
            "-c",
            "user.name=Fix",
            "-c",
            "user.email=f@example.com",
            "commit",
            "-q",
            "-m",
            "initial",
        )
        git(repo, "push", "-q", "origin", "main")
        task = create_task(
            layout,
            "Run a long failing check",
            ["The project runs a check whose output is longer than the context window."],
            ["The long check keeps its failure summary at the end of its output."],
            repo_id="main",
            test_command=[],
            summary="A task whose check fails with an oversized output.",
        )
        counter = tmp / "command-runs.txt"
        expected_observation = "exit code 1\n" + _long_output_text()
        client = LongOutputModelClient(counter)
        result = CodingAgent(settings, ledger, client).run(
            project, task, log=lambda _message: None
        )
        stored = get_task(layout, str(task["id"])) or {}
        transcript_observation = ""
        transcript_path = transcripts.transcript_path(
            layout, task['id']
        )
        if transcript_path.is_file():
            for line in transcript_path.read_text(
                encoding="utf-8"
            ).splitlines():
                if not line.strip():
                    continue
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if (
                    entry.get("step") == 1
                    and entry.get("action") == "run"
                ):
                    transcript_observation = str(
                        entry.get("observation") or ""
                    )
                    break
        command_runs = (
            len(counter.read_text(encoding="utf-8").splitlines())
            if counter.is_file()
            else 0
        )
        observed = {
            "model": project_model_name(layout.control),
            "window": LONG_OUTPUT_WINDOW,
            "requests": [list(request) for request in client.requests],
            "actions": list(client.actions),
            "status": result.status,
            "context_stats": dict(
                ((stored.get("result") or {}).get("context") or {})
            ),
            "transcript_observation": transcript_observation,
            "expected_observation": expected_observation,
            "command_runs": command_runs,
        }
        checks.extend(judge_long_output_scenario(observed))
        checks.extend(_long_output_review_proof(tmp / "review-proof"))
        checks.extend(_long_output_audit_proof(tmp / "audit-proof"))
    except Exception:
        checks.append(
            (
                "the driver did not crash",
                False,
                traceback.format_exc(limit=5),
            )
        )
    finally:
        ledger.close()
    return checks


SCENARIO_RUNNERS = {
    CONTROL_SCENARIO: run_control_extraction,
    ACCEPTANCE_SCENARIO: run_acceptance_e2e,
    LONG_OUTPUT_SCENARIO: run_long_output_reading_roles,
}


def main() -> int:
    checks: list[tuple[str, bool, str]] = []
    try:
        selected = scenario_selection(
            os.environ.get("FORGEL_E2E_SCENARIOS", "")
        )
    except Exception:
        checks.append(
            (
                "the requested scenarios are declared",
                False,
                traceback.format_exc(limit=3),
            )
        )
        return report(checks)
    for name in selected:
        test = f"{Path(__file__).name}::{name}"
        scenario_progress.start(test)
        tmp = Path(
            tempfile.mkdtemp(prefix=f"forgel-control-e2e-{name}-")
        )
        reported = len(checks)
        try:
            checks.extend(SCENARIO_RUNNERS[name](tmp))
        except Exception:
            checks.append(
                (
                    "the driver did not crash",
                    False,
                    traceback.format_exc(limit=5),
                )
            )
        passed = bool(checks[reported:]) and all(
            ok for _n, ok, _d in checks[reported:]
        )
        scenario_progress.finish(test, passed)
        print(f"TMP {tmp}")
    return report(checks)


if __name__ == "__main__":
    raise SystemExit(main())
