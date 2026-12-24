"""Choose safe monorepo paths for control state and e2e tests.

The standard layout keeps program artifacts in ``docs/program`` and e2e tests
in ``e2e``. An adopted repository may already use those folders. When it does,
a model looks at the repository and chooses safe alternatives; every proposal
is checked against the real tree and rejected paths are sent back to the model
for correction.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable, Mapping

from .artifacts import write_text
from .context_window import ContextWindow, read_page
from .layout import (
    DEFAULT_CONTROL_DIR,
    DEFAULT_E2E_DIR,
    PATHS_FILE,
)
from .model import ModelClient, ModelError, ModelMessage
from .model_output import json_objects
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    context_page_action,
    run_decision,
)

Log = Callable[[str], None]

ADOPTION_DECISION = "choose_paths"

LAYOUT_SYSTEM = """You choose where a monorepo keeps its Forgel control state
and its end-to-end tests. You inspect the repository tree and answer with one
JSON object. You do not edit files, create folders or decide product work.

Return exactly:
{"control": "relative/folder", "e2e": "relative/folder"}

Constraints:
- both paths are relative to the repository root, with no absolute path, no
  "..", no backslash and no .git;
- the control folder holds the project's task, release, audit and decision
  records; it must be "docs/program" or a folder under ".forgel/" that is not
  ".forgel" itself;
- the e2e folder holds real end-to-end tests; it must not be inside the
  control folder and must not use ".forgel";
- a chosen folder must not exist with content; an absent folder or an empty
  folder is free;
- prefer "docs/program" and "e2e" whenever they are free;
- the two paths must not contain one another.
"""

LAYOUT_NATIVE_SYSTEM = """You choose where a monorepo keeps its Forgel control
state and its end-to-end tests. You inspect the repository tree and choose the
folders through the declared action. You do not edit files, create folders or
decide product work.

Constraints:
- both paths are relative to the repository root, with no absolute path, no
  "..", no backslash and no .git;
- the control folder holds the project's task, release, audit and decision
  records; it must be "docs/program" or a folder under ".forgel/" that is not
  ".forgel" itself;
- the e2e folder holds real end-to-end tests; it must not be inside the
  control folder and must not use ".forgel";
- a chosen folder must not exist with content; an absent folder or an empty
  folder is free;
- prefer "docs/program" and "e2e" whenever they are free;
- the two paths must not contain one another.

The allowed action is declared natively: call it with both folders. Never
write the choice as text and never emit tool-call markup.
"""


def adoption_declaration() -> ActionDeclaration:
    """The action the adoption role may take in its stage.

    Choosing the repository folders for the Forgel control state and the
    end-to-end tests; no action of another role's stage is offered.
    """

    return ActionDeclaration(
        [
            context_page_action(),
            Action(
                ADOPTION_DECISION,
                "Choose the free repository folders for the Forgel control "
                "state records and the end-to-end tests.",
                {
                    "control": {
                        "type": "string",
                        "description": (
                            "Relative path for the control records: "
                            "docs/program or a folder under .forgel/."
                        ),
                    },
                    "e2e": {
                        "type": "string",
                        "description": (
                            "Relative path for the end-to-end tests, not "
                            "inside the control folder and not using "
                            ".forgel."
                        ),
                    },
                },
                ["control", "e2e"],
                decision=True,
            )
        ]
    )


def _native_supported(client: Any) -> bool:
    return bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )


def _occupied(root: Path, relative: str) -> bool:
    path = root / relative
    if not path.exists():
        return False
    if path.is_dir():
        return any(path.iterdir())
    return True


def _safe(
    value: object,
    root: Path,
    role: str,
    other: str,
) -> tuple[str, str]:
    """Return (path, problem). An empty problem means the path is usable."""

    text = str(value or "").strip().rstrip("/")
    if not text:
        return "", "the path is empty"
    path = Path(text)
    if (
        text.startswith(("/", "~"))
        or "\\" in text
        or path.is_absolute()
        or ".." in path.parts
    ):
        return "", f"{text!r} is not a safe relative path"
    if text == PATHS_FILE or text.startswith(PATHS_FILE + "/"):
        return "", f"{text!r} is the layout record itself"
    if text == ".git" or text.startswith(".git/"):
        return "", f"{text!r} is inside .git"
    if role == "control":
        if text != DEFAULT_CONTROL_DIR and not text.startswith(
            ".forgel/"
        ):
            return "", (
                "the control folder must be docs/program or a folder "
                "under .forgel/"
            )
        if text == ".forgel":
            return "", "the control folder cannot be .forgel itself"
    else:
        if text.startswith(".forgel"):
            return "", "the e2e folder cannot use .forgel"
        if text == DEFAULT_CONTROL_DIR or text.startswith(
            DEFAULT_CONTROL_DIR + "/"
        ):
            return "", "the e2e folder cannot be inside the control folder"
    if other:
        if text.startswith(other + "/") or other.startswith(text + "/"):
            return "", "the control and e2e folders cannot contain each other"
    if _occupied(root, text):
        return "", f"{text!r} is not free"
    return text, ""


def _validated(
    data: Mapping[str, Any] | None,
    root: Path,
) -> tuple[dict[str, str] | None, str]:
    if not isinstance(data, Mapping):
        return None, "the choice needs both control and e2e folders"
    control, control_problem = _safe(
        data.get("control"), root, "control", ""
    )
    e2e, e2e_problem = _safe(data.get("e2e"), root, "e2e", control)
    if not control_problem and not e2e_problem:
        return {"control": control, "e2e": e2e}, ""
    feedback = [item for item in (control_problem, e2e_problem) if item]
    return None, "the proposal is not usable: " + "; ".join(feedback)


def standard_paths_free(root: Path) -> bool:
    return not _occupied(root, DEFAULT_CONTROL_DIR) and not _occupied(
        root, DEFAULT_E2E_DIR
    )


def _tree(root: Path) -> str:
    lines: list[str] = []
    for path in sorted(root.iterdir()):
        if path.name in {".git", ".forgel", "node_modules"}:
            continue
        suffix = "/" if path.is_dir() else ""
        lines.append(path.name + suffix)
        if path.is_dir():
            try:
                children = sorted(path.iterdir())
            except OSError:
                continue
            for child in children:
                lines.append(
                    "  " + child.name + ("/" if child.is_dir() else "")
                )
    return "\n".join(lines) or "(empty)"


def choose_paths(
    root: Path,
    model: str,
    client: ModelClient,
    log: Log = lambda _message: None,
) -> dict[str, str]:
    """Let the model choose free control and e2e folders, with validation."""

    native = _native_supported(client)
    declaration = adoption_declaration()
    observations = ContextWindow([])
    tree = observations.store("repository listing", _tree(root))

    def from_call(
        name: str, arguments: Mapping[str, Any]
    ) -> tuple[dict[str, str] | None, str]:
        if name != ADOPTION_DECISION:
            return None, f"unknown action {name!r}"
        return _validated(arguments, root)

    def from_text(raw: str) -> tuple[dict[str, str] | None, str]:
        data: Mapping[str, Any] | None = None
        for item in reversed(json_objects(raw)):
            if "control" in item or "e2e" in item:
                data = item
                break
        if data is None:
            return None, "Return exactly one JSON object with control and e2e."
        return _validated(data, root)

    messages = [
        ModelMessage(
            "system", LAYOUT_NATIVE_SYSTEM if native else LAYOUT_SYSTEM
        ),
        ModelMessage(
            "user",
            f"Repository root: {root}\n"
            f"Occupied standard folders: "
            + ", ".join(
                path
                for path in (DEFAULT_CONTROL_DIR, DEFAULT_E2E_DIR)
                if _occupied(root, path)
            )
            + "\n\nTop-level entries:\n"
            + tree
            + "\n\n"
            + (
                "Choose the folders now."
                if native
                else "Return the JSON object now."
            ),
        ),
    ]
    def dispatch(name: str, arguments: Mapping[str, Any]) -> str:
        if name == "context_page":
            return read_page(
                observations,
                arguments.get("key"),
                arguments.get("page"),
                label="observation",
            )
        return ""

    try:
        paths = run_decision(
            client,
            messages,
            declaration,
            DecisionRule(from_call=from_call, from_text=from_text),
            dispatch,
            model=model,
        )
    except ModelError as exc:
        raise ValueError(
            f"the adoption layout model is unavailable: {exc}"
        ) from exc
    log(f"[adopt] layout: control {paths['control']}, e2e {paths['e2e']}")
    return {"control": paths["control"], "e2e": paths["e2e"]}


def write_paths(root: Path, paths: Mapping[str, str]) -> Path:
    """Record the chosen paths in the fixed root file."""

    path = root / PATHS_FILE
    write_text(
        path,
        json.dumps(
            {
                "control": str(paths.get("control") or ""),
                "e2e": str(paths.get("e2e") or ""),
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
    )
    return path
