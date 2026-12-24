"""Investigate the external dependencies of a task before it is queued.

An external service, tool or format is deterministic from the outside, so the
client cannot guess its interface. This scout reads the repository (docs,
environment contract, vendored source) and records one of three modes:

- ``direct``: the dependency can be exercised through a local or test
  interface; the evidence names it;
- ``stub``: no usable interface is available; the scout supplies a stub and
  the documentation/source evidence it is based on;
- ``unavailable``: no reliable documentation or source exists. Guessing is
  forbidden, so this blocks planning.
"""

from __future__ import annotations

from typing import Any, Callable, Mapping, Sequence

from .instructions import instruction_context
from . import activity
from .context_window import ContextWindow, read_page
from .layout import ProjectLayout
from .model import ModelClient, ModelError, ModelMessage, project_model_name
from .model_output import json_objects
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    context_page_action,
    run_decision,
)
from .program_manifest import entries as manifest_entries
from .repo_tools import RepoActionError, execute_repo_action

MODES = {"direct", "stub", "unavailable"}
DEPENDENCY_DECISION = "report_dependencies"


class DependencyError(RuntimeError):
    """An external dependency cannot be used deterministically."""


class DependencyBlocked(DependencyError):
    """A dependency has no reliable documentation/source; planning stops."""


DEPENDENCY_PROMPT = """You are Forgel's dependency scout. The specification
lists external dependencies; decide how each one can be used deterministically
by the code and its tests.

Inspect the repository first (environment contract, docs, vendored source,
tests) and cite what you find. Do not run commands and do not invent an
interface. You may inspect any repository of this project by passing its
``repo_id`` in an action.

A dependency that is another repository in this same project, a locally
installed executable, or a local/test service declared by the project's
environment contract is "direct": cite the repository/source/contract in
evidence. Check those before calling a dependency unavailable.

For every dependency choose one mode:
- "direct": it is available through a local or test interface in this
  environment; put the concrete command, service, package or fixture in
  evidence and interface.
- "stub": it is not available; provide a deterministic stub implementation and
  base it on documentation or source present in the repository. Put the exact
  source (path, URL or excerpt) in evidence and the complete stub code in
  "stub". A stub without evidence is invalid.
- "unavailable": no reliable documentation or source exists. Never guess the
  interface; this blocks the task.

Every listed dependency must appear in the answer. Return exactly one JSON
object:
{"dependencies": [
  {"name": "...", "mode": "direct" | "stub" | "unavailable",
   "interface": "how it is used", "docs": "source",
   "evidence": "what document/source proves the contract",
   "stub": "complete stub code or empty"}
]}
"""

DEPENDENCY_NATIVE_PROMPT = """You are Forgel's dependency scout. The
specification lists external dependencies; decide how each one can be used
deterministically by the code and its tests.

Inspect the repository first (environment contract, docs, vendored source,
tests) and cite what you find. Do not run commands and do not invent an
interface. You may inspect any repository of this project by passing its
``repo_id`` in an action.

A dependency that is another repository in this same project, a locally
installed executable, or a local/test service declared by the project's
environment contract is "direct": cite the repository/source/contract in
evidence. Check those before calling a dependency unavailable.

For every dependency choose one mode:
- "direct": it is available through a local or test interface in this
  environment; put the concrete command, service, package or fixture in
  evidence and interface.
- "stub": it is not available; provide a deterministic stub implementation and
  base it on documentation or source present in the repository. Put the exact
  source (path, URL or excerpt) in evidence and the complete stub code in
  "stub". A stub without evidence is invalid.
- "unavailable": no reliable documentation or source exists. Never guess the
  interface; this blocks the task.

Every listed dependency must appear in the answer. The allowed actions are
declared natively: inspect the repository through the declared inspection
actions, then report every dependency through the declared dependency action
with its name, mode, interface, docs, evidence and stub. Never write an action
or the dependency report as text and never emit tool-call markup.
"""


def _text_schema(description: str) -> dict[str, Any]:
    return {"type": "string", "description": description}


def dependency_declaration() -> ActionDeclaration:
    """The actions the dependency scout may take in its stage.

    Inspecting the project repositories and reporting every external
    dependency's mode, evidence and stub; no action of another role's stage
    is offered.
    """

    return ActionDeclaration(
        [
            Action(
                "list_files",
                "List the files of a project repository or of one directory "
                "in it; read-only.",
                {
                    "repo_id": _text_schema(
                        "The repository identifier; main when omitted."
                    ),
                    "path": _text_schema(
                        "The directory to list, relative to the repository "
                        "root; the repository root when omitted."
                    ),
                },
            ),
            Action(
                "read_file",
                "Read the numbered text of one file in a project repository; "
                "read-only.",
                {
                    "repo_id": _text_schema(
                        "The repository identifier; main when omitted."
                    ),
                    "path": _text_schema(
                        "The file to read, relative to the repository root."
                    ),
                    "offset": {
                        "type": "integer",
                        "description": "The first line to read, starting at 1.",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "How many lines to read.",
                    },
                    "page": {
                        "type": "integer",
                        "description": (
                            "The page of the read range to return, "
                            "starting at 1."
                        ),
                    },
                },
                ["path"],
            ),
            context_page_action(),
            Action(
                DEPENDENCY_DECISION,
                "Report the resolved mode, interface, docs, evidence and stub "
                "for every external dependency.",
                {
                    "dependencies": {
                        "type": "array",
                        "description": (
                            "One report per external dependency listed in the "
                            "specification."
                        ),
                        "items": {
                            "type": "object",
                            "properties": {
                                "name": _text_schema(
                                    "The dependency name from the "
                                    "specification."
                                ),
                                "mode": _text_schema(
                                    "direct, stub or unavailable."
                                ),
                                "interface": _text_schema(
                                    "How the dependency is used."
                                ),
                                "docs": _text_schema(
                                    "Source of the contract."
                                ),
                                "evidence": _text_schema(
                                    "What document or source proves the "
                                    "contract."
                                ),
                                "stub": _text_schema(
                                    "Complete stub code, or empty."
                                ),
                            },
                            "required": ["name", "mode"],
                        },
                    },
                },
                ["dependencies"],
                decision=True,
            ),
        ]
    )


def _listing(
    dependencies: Sequence[Mapping[str, Any]],
    repo_id: str,
    repos: Sequence[Mapping[str, Any]],
) -> str:
    lines = [f"Repository: {repo_id or '(sole)'}", "", "Project repositories:"]
    lines.extend(
        f"- {item.get('id')}: {item.get('role') or 'application'}"
        for item in repos
    )
    lines.extend(["", "Dependencies:"])
    for item in dependencies:
        lines.append(
            f"- {item.get('name')}: interface: "
            f"{item.get('interface') or '—'}; docs: "
            f"{item.get('docs') or '—'}"
        )
    return "\n".join(lines)


def _dependency_items(raw: str) -> list[dict[str, Any]] | None:
    objects = json_objects(raw)
    items: list[dict[str, Any]] = []
    for obj in objects:
        if isinstance(obj.get("dependencies"), list):
            items = [
                item for item in obj["dependencies"] if isinstance(item, dict)
            ]
            break
    if not items:
        # Some models return the dependency objects without the wrapper.
        items = [
            item
            for item in objects
            if str(item.get("name") or "").strip()
            and str(item.get("mode") or "").strip()
        ]
    return items or None


def _validate_items(
    items: Sequence[Mapping[str, Any]],
    dependencies: Sequence[Mapping[str, Any]],
) -> list[dict[str, str]]:
    reported = {
        str(item.get("name") or "").strip(): item for item in items
    }
    result: list[dict[str, str]] = []
    unavailable: list[str] = []
    for dependency in dependencies:
        name = str(dependency.get("name") or "").strip()
        item = reported.get(name)
        if item is None:
            raise DependencyError(
                f"the dependency scout did not report {name!r}"
            )
        mode = str(item.get("mode") or "").strip().lower()
        if mode not in MODES:
            raise DependencyError(
                f"the dependency scout gave {name!r} an unknown mode "
                f"{mode!r}"
            )
        evidence = str(item.get("evidence") or "").strip()
        stub = str(item.get("stub") or "").strip()
        if mode in {"direct", "stub"} and not evidence:
            raise DependencyError(
                f"the dependency scout gave no evidence for {name!r}; "
                "an external contract cannot be guessed"
            )
        if mode == "stub" and not stub:
            raise DependencyError(
                f"the dependency scout gave no stub for {name!r}"
            )
        if mode == "unavailable":
            unavailable.append(name)
        result.append(
            {
                "name": name,
                "interface": str(
                    item.get("interface")
                    or dependency.get("interface")
                    or ""
                ).strip(),
                "docs": str(
                    item.get("docs") or dependency.get("docs") or ""
                ).strip(),
                "mode": mode,
                "evidence": evidence,
                "stub": stub,
            }
        )
    if unavailable:
        raise DependencyBlocked(
            "external dependencies have no reliable documentation or "
            "source and cannot be stubbed: " + ", ".join(unavailable)
        )
    return result


def _parse(
    raw: str,
    dependencies: Sequence[Mapping[str, Any]],
) -> list[dict[str, str]]:
    items = _dependency_items(raw)
    if items is None:
        raise DependencyError(
            "the dependency scout did not return a dependency list; "
            f"output: {raw[:600]}"
        )
    return _validate_items(items, dependencies)


def _native_supported(client: Any) -> bool:
    return bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )


class _ActivityClient:
    """Wrap a model client to record each scout call as live activity."""

    def __init__(
        self, inner: Any, layout: ProjectLayout, target: str
    ) -> None:
        self.inner = inner
        self.layout = layout
        self.target = target
        self.supports_tools = _native_supported(inner)

    def _activity(self) -> Any:
        return activity.action(
            self.layout,
            actor="dependency scout",
            stage="planning",
            action="decide the external dependencies",
            target=self.target,
        )

    def complete(
        self, messages: Sequence[ModelMessage], model: str | None = None
    ) -> str:
        with self._activity():
            return self.inner.complete(messages, model=model)

    def complete_with_tools(
        self,
        messages: Sequence[ModelMessage],
        tools: Sequence[Mapping[str, Any]],
        model: str | None = None,
    ) -> Any:
        with self._activity():
            return self.inner.complete_with_tools(
                messages, tools, model=model
            )


def _missing_required(
    declaration: ActionDeclaration,
    name: str,
    arguments: Mapping[str, Any],
) -> str:
    action = next(
        (item for item in declaration.actions if item.name == name), None
    )
    if action is None:
        return (
            f"unknown action {name!r}; available actions: "
            + ", ".join(declaration.names)
        )
    for required in action.required:
        if required not in arguments or arguments[required] is None:
            return f"missing required input {required!r} for {name!r}"
    return ""


def _action_arguments(arguments: Mapping[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    nested = arguments.get("action_args")
    if isinstance(nested, Mapping):
        merged.update(nested)
    for key, value in arguments.items():
        if key != "action_args" and key not in merged:
            merged[key] = value
    return merged


def investigate(
    layout: ProjectLayout,
    intent: Mapping[str, Any],
    spec: Mapping[str, Any],
    client: ModelClient,
    log: Callable[[str], None] = print,
) -> list[dict[str, str]]:
    """Read the repository and resolve each external dependency's mode."""

    dependencies = [
        item
        for item in (spec.get("external_dependencies") or [])
        if isinstance(item, dict)
        and str(item.get("name") or "").strip()
    ]
    if not dependencies:
        return []
    repo_id = str(spec.get("repo_id") or intent.get("repo_id") or "")
    repos = manifest_entries(layout)
    instructions = instruction_context(
        layout, [repo_id] if repo_id else None
    )
    native = _native_supported(client)
    declaration = dependency_declaration()
    observations = ContextWindow([])
    target = str(intent.get("title") or spec.get("title") or "")
    messages = [
        ModelMessage(
            "system",
            DEPENDENCY_NATIVE_PROMPT if native else DEPENDENCY_PROMPT,
        ),
        ModelMessage(
            "user",
            "Task: "
            f"{intent.get('title') or spec.get('title') or '—'}\n\n"
            f"Summary: {intent.get('summary') or '—'}\n\n"
            + (
                f"Project and repository instructions:\n{instructions}\n\n"
                if instructions
                else ""
            )
            + _listing(dependencies, repo_id, repos)
            + "\n\n"
            + (
                "Inspect the repository, then report the dependencies with "
                "the declared action."
                if native
                else "Inspect the repository, then return the dependency JSON."
            ),
        ),
    ]

    def from_call(
        name: str, arguments: Mapping[str, Any]
    ) -> tuple[list[dict[str, str]] | None, str]:
        if name != DEPENDENCY_DECISION:
            return None, f"unknown action {name!r}"
        items = arguments.get("dependencies")
        if not isinstance(items, list):
            return None, (
                "the dependency report needs a dependencies list"
            )
        try:
            return _validate_items(
                [item for item in items if isinstance(item, Mapping)],
                dependencies,
            ), ""
        except DependencyBlocked:
            raise
        except DependencyError as exc:
            return None, str(exc)

    def from_text(raw: str) -> tuple[list[dict[str, str]] | None, str]:
        items = _dependency_items(raw)
        if items is None:
            return None, (
                "the dependency scout did not return a dependency list; "
                f"output: {raw[:600]}"
            )
        try:
            return _validate_items(items, dependencies), ""
        except DependencyBlocked:
            raise
        except DependencyError as exc:
            return None, str(exc)

    def dispatch(name: str, arguments: Mapping[str, Any]) -> str:
        args = _action_arguments(arguments)
        missing = _missing_required(declaration, name, args)
        if missing:
            return f"call failed: {missing}"
        if name == "context_page":
            return read_page(
                observations,
                args.get("key"),
                args.get("page"),
                label="observation",
            )
        try:
            observation = execute_repo_action(
                layout,
                repos,
                {"action": name, **args},
                actor="dependency scout",
                stage="planning",
                title=target,
            )
        except RepoActionError as exc:
            return f"error: {exc}"
        if name in {"list_files", "search_files"}:
            return observations.store(f"{name} observation", observation)
        return observation

    try:
        result = run_decision(
            _ActivityClient(client, layout, target),
            messages,
            declaration,
            DecisionRule(from_call=from_call, from_text=from_text),
            dispatch,
            model=project_model_name(layout.control),
        )
    except ModelError as exc:
        raise DependencyError(
            f"the dependency scout failed: {exc}"
        ) from exc
    log(
        f"[deps] {repo_id or 'main'}: "
        f"{len(dependencies)} dependency(ies) checked"
    )
    return result
