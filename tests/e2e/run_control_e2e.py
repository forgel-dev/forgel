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
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from forgel import engine_version  # noqa: E402
from forgel.adopt import adopt_repository, extract_control  # noqa: E402
from forgel.config import Settings  # noqa: E402
from forgel.daemon import run_once  # noqa: E402
from forgel.e2e_layout import ensure_e2e_location  # noqa: E402
from forgel.environment import (  # noqa: E402
    load_e2e_environment,
    load_environment,
)
from forgel.layout import ProjectLayout  # noqa: E402
from forgel.ledger import Ledger  # noqa: E402
from forgel.model import ScriptedModelClient  # noqa: E402
from forgel.planner import plan_project  # noqa: E402
from forgel.program_manifest import (  # noqa: E402
    entries,
    set_entries,
    write_program,
)
from forgel.projects import create_project  # noqa: E402
from forgel.release_train import (  # noqa: E402
    AUDIT_PROMPT,
    AUDIT_VERDICT_GATE_PROMPT,
    _run_program_e2e,
    audit_release,
    list_releases,
    plan_release,
)
from forgel.task_qa import run_task_qa  # noqa: E402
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

# The largest per-command character limit the engine used to apply to command
# output. The scenario writes far more than that, so output cut at any former
# limit loses the tail summary.
FORMER_LOCAL_OUTPUT_LIMIT = 262_144
LONG_OUTPUT_RELEASE_ID = "20261223000000_long_output"
LONG_OUTPUT_BEGIN = "LONG-OUTPUT-BEGIN-MARKER"
LONG_OUTPUT_TAIL = (
    "LONG-OUTPUT-FAILURE-SUMMARY: the failing check reports its cause at "
    "the end of the output"
)
LONG_OUTPUT_FILLER = "X" * 1000
LONG_OUTPUT_FILLER_LINES = 300
LONG_OUTPUT_COMMAND = ["python3", "long_failure.py"]
LONG_OUTPUT_SCRIPT = (
    "import sys\n"
    f"sys.stdout.write({LONG_OUTPUT_BEGIN!r} + '\\n')\n"
    f"line = {LONG_OUTPUT_FILLER!r} + '\\n'\n"
    f"for _ in range({LONG_OUTPUT_FILLER_LINES}):\n"
    "    sys.stdout.write(line)\n"
    f"sys.stdout.write({LONG_OUTPUT_TAIL!r} + '\\n')\n"
    "sys.exit(1)\n"
)
LONG_OUTPUT_AUDIT = {
    "verdict": "fail",
    "summary": "The recorded long unit check fails with its summary at the tail.",
    "findings": [
        {
            "severity": "minor",
            "repo_id": "main",
            "issue": "The recorded repository check fails with long output.",
            "suggestion": "Keep the failure summary at the tail available.",
        }
    ],
}
_UNIT_MANIFEST = re.compile(
    r"- units \(the unit suite results\): (?P<chars>\d+) chars, "
    r"(?P<pages>\d+) page\(s\)"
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
    """The external model service for the long-output scenario.

    Every stage under test stays real; only the external model service is
    answered here. The release auditor's first turn asks for the last page of
    the recorded unit output, so the scenario observes the tail the role
    actually received through the pages it can request.
    """

    def __init__(self) -> None:
        super().__init__([])
        self.audit_turns = 0
        self.audit_messages: list[list[object]] = []
        self.requested_key = ""
        self.requested_page = 0
        self.manifest_chars = 0
        self.manifest_pages = 0

    def complete(self, messages, model=None):  # noqa: ANN001
        self.requests.append(list(messages))
        system = str(messages[0].content) if messages else ""
        if system == AUDIT_PROMPT:
            self.audit_turns += 1
            self.audit_messages.append(list(messages))
            if self.audit_turns == 1:
                prompt = str(messages[-1].content)
                match = _UNIT_MANIFEST.search(prompt)
                if match is None:
                    raise ValueError(
                        "the release audit context names no paged unit output"
                    )
                self.manifest_chars = int(match.group("chars"))
                self.manifest_pages = int(match.group("pages"))
                self.requested_key = "units"
                self.requested_page = self.manifest_pages
                return json.dumps(
                    {
                        "action": "context_page",
                        "key": self.requested_key,
                        "page": self.requested_page,
                    }
                )
            return json.dumps(LONG_OUTPUT_AUDIT)
        if system == AUDIT_VERDICT_GATE_PROMPT:
            return json.dumps(GATE_AGREE)
        raise AssertionError(
            "the long-output scenario saw an unexpected model request: "
            + system[:80]
        )


def _line_with_marker(text: str, marker: str) -> str:
    """The exact line of ``text`` that carries ``marker``, or ``""``."""

    for line in text.splitlines():
        if marker in line:
            return line
    return ""


def _tail_index(text: str) -> int:
    return text.find(LONG_OUTPUT_TAIL)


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


def run_long_output_reading_roles(
    tmp: Path,
) -> list[tuple[str, bool, str]]:
    """A long failing command reaches the quality check and release audit.

    The scenario starts from its own fresh home, project and repository. A
    real command run for the task produces output far longer than any former
    character limit and ends with a distinctive failure summary. The task's
    quality check and the release audit run through the product's own paths,
    and the observations state the exact tail summary each role received.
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
                    "test": [" ".join(LONG_OUTPUT_COMMAND)],
                }
            ],
        )
        write_program(layout, "long-output", "")
        repo = layout.repo_path("main")
        git(home, "clone", "-q", str(bare), str(repo))
        (repo / "README.md").write_text("# Long output\n", encoding="utf-8")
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
            ["The project runs a check whose output is long."],
            ["The long check keeps its failure summary at the tail."],
            repo_id="main",
            test_command=list(LONG_OUTPUT_COMMAND),
            release_id=LONG_OUTPUT_RELEASE_ID,
            release_class="minor",
            summary="A task whose check fails with a long output.",
        )
        qa = run_task_qa(
            settings, ledger, project, task, log=lambda _message: None
        )
        qa_text = qa.output
        qa_tail_line = _line_with_marker(qa_text, LONG_OUTPUT_TAIL)
        tail_at = _tail_index(qa_text)
        checks.append(
            (
                "the task check failed with output far longer than any "
                "former character limit",
                qa.status == "fail"
                and LONG_OUTPUT_BEGIN in qa_text
                and qa_text.count(LONG_OUTPUT_FILLER)
                >= LONG_OUTPUT_FILLER_LINES
                and tail_at > FORMER_LOCAL_OUTPUT_LIMIT,
                f"status={qa.status}, output chars={len(qa_text)}, "
                f"tail at char {tail_at} (former limit "
                f"{FORMER_LOCAL_OUTPUT_LIMIT})",
            )
        )
        qa_ok = (
            qa.status == "fail"
            and qa_tail_line == LONG_OUTPUT_TAIL
            and qa_text.count(LONG_OUTPUT_FILLER)
            >= LONG_OUTPUT_FILLER_LINES
        )
        checks.append(
            (
                "the quality-check role received the distinctive tail "
                "failure summary",
                qa_ok,
                (
                    "quality-check received tail: " + qa_tail_line
                    if qa_ok
                    else f"quality-check did not receive "
                    f"{LONG_OUTPUT_TAIL!r}; received tail "
                    f"{qa_tail_line!r}"
                ),
            )
        )
        stored = get_task(layout, str(task["id"]))
        assert stored is not None
        release = plan_release(
            layout,
            project,
            LONG_OUTPUT_RELEASE_ID,
            title="Long output reaches the reading roles",
            request="The release holds a task whose check output is long.",
            release_class="minor",
            task_items=[stored],
            ledger=ledger,
            settings=settings,
        )
        client = LongOutputAuditClient()
        audit_passed = audit_release(
            settings,
            layout,
            project,
            release,
            [stored],
            client,
            log=lambda _message: None,
            ledger=ledger,
        )
        audit_page = ""
        if client.audit_messages:
            audit_page = "\n".join(
                str(message.content)
                for message in client.audit_messages[-1][2:]
                if str(getattr(message, "role", "")) == "user"
            )
        audit_tail_line = _line_with_marker(audit_page, LONG_OUTPUT_TAIL)
        audit_ok = (
            audit_passed
            and client.requested_key == "units"
            and client.requested_page == client.manifest_pages
            and client.manifest_pages > 1
            and client.manifest_chars > FORMER_LOCAL_OUTPUT_LIMIT
            and audit_tail_line == LONG_OUTPUT_TAIL
        )
        checks.append(
            (
                "the release audit role received the distinctive tail "
                "failure summary in the page it requested",
                audit_ok,
                (
                    "release audit received tail: " + audit_tail_line
                    if audit_ok
                    else f"release audit passed={audit_passed}, requested "
                    f"{client.requested_key!r} page {client.requested_page} "
                    f"of {client.manifest_pages} pages for "
                    f"{client.manifest_chars} chars; received tail "
                    f"{audit_tail_line!r}, missing {LONG_OUTPUT_TAIL!r}"
                ),
            )
        )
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
