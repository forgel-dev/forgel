"""Internal pre-release versions used while a release is being built.

A task whose independent review passed is a committed feature. The runtime
marks it with an internal alpha version ``X.Y.Z-alphaN``: the repository's
declared version becomes that alpha, a lightweight tag carries it, and the
tag is pushed with the branch. Dependencies on another repository name the
alpha they need, never a final version that does not exist yet.

After the release audit passes, a separate model — the release finalizer —
replaces every internal alpha in the code with the release version. Only then
does the runtime create the final tag and publish the release.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Callable, Mapping

from . import activity, git_ops
from .context_window import read_stored_page
from .model import ModelClient, ModelMessage, project_model_name
from .model_output import json_objects
from .native_tools import (
    Action,
    ActionDeclaration,
    DecisionRule,
    context_page_action,
    run_decision,
)
from .presets import PresetError, load_presets, write_version
from .program_manifest import entries as manifest_entries

ALPHA = re.compile(
    r"^(?P<base>\d+\.\d+\.\d+)-alpha\.?(?P<number>\d+)$"
)
PEP_ALPHA = re.compile(
    r"^(?P<base>\d+\.\d+\.\d+)a(?P<number>\d+)$"
)
FINAL = re.compile(r"^\d+\.\d+\.\d+$")
ALPHA_IN_TEXT = re.compile(
    r"(?<![\w.])(\d+\.\d+\.\d+)-alpha\.?(\d+)(?![\w.])"
)
PEP_ALPHA_IN_TEXT = re.compile(
    r"(?<![\w.])(\d+\.\d+\.\d+)a(\d+)(?![\w.])"
)
# The finalizer changes version declarations and dependency minimums, never
# arbitrary text. Only tracked files with these names are inspected; tests,
# documentation, control artifacts and ignored files are never touched.
VERSION_FILE_NAMES = {
    "pyproject.toml",
    "setup.cfg",
    "setup.py",
    "VERSION",
    "package.json",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "Gemfile",
    "Gemfile.lock",
    "Pipfile",
    "Pipfile.lock",
    "poetry.lock",
    "Cargo.toml",
    "Cargo.lock",
    "go.mod",
    "go.sum",
    "composer.json",
    "composer.lock",
    "pom.xml",
    "build.gradle",
    "gradle.properties",
    "__init__.py",
}
TEST_PARTS = {"tests", "test", "spec", "specs", "__tests__"}
MAX_FILE_BYTES = 2_000_000


def _bare(value: Any) -> str:
    text = str(value or "").strip()
    if text[:1] in ("v", "V"):
        text = text[1:]
    return text


def is_final(value: Any) -> bool:
    return bool(FINAL.match(_bare(value)))


def is_alpha(value: Any) -> bool:
    text = _bare(value)
    return bool(ALPHA.match(text) or PEP_ALPHA.match(text))


def final_version(value: Any) -> str:
    """The final version an alpha belongs to, or the final itself."""

    text = _bare(value)
    if is_final(text):
        return text
    match = ALPHA.match(text) or PEP_ALPHA.match(text)
    return match.group("base") if match else ""


def alpha_version(final: str, number: int) -> str:
    """The semver pre-release form: ``X.Y.Z-alpha.N``."""

    return f"{final}-alpha.{int(number)}"


def alpha_tags(repo: Path, final: str) -> dict[int, str]:
    """Every internal alpha tag of one repository, by number."""

    result: dict[int, str] = {}
    if not (repo / ".git").exists():
        return result
    for tag in git_ops.tags(repo):
        match = ALPHA.match(_bare(tag))
        if match and match.group("base") == final:
            result[int(match.group("number"))] = tag
    return result


def next_alpha_number(repo: Path, final: str) -> int:
    """The first alpha number that has no tag yet."""

    taken = alpha_tags(repo, final)
    number = 1
    while number in taken:
        number += 1
    return number


def _token(settings: Any, repo: Path) -> str | None:
    remote = git_ops.origin_url(repo)
    if not git_ops.is_https(remote):
        return None
    try:
        from .providers.github_auth import GithubAuth, GithubAuthError

        return GithubAuth(settings.home).resolve("auto").token
    except GithubAuthError:
        return None


def _push(repo: Path, tag: str, settings: Any) -> dict[str, str]:
    remote = git_ops.origin_url(repo)
    if not remote:
        return {"status": "skipped", "detail": "no remote"}
    try:
        branch = git_ops.current_branch(repo)
    except git_ops.GitOperationError as exc:
        return {"status": "failed", "detail": f"branch: {exc}"}
    token = _token(settings, repo)
    try:
        git_ops.push(repo, branch, token)
    except git_ops.GitOperationError as exc:
        return {"status": "failed", "detail": f"branch push: {exc}"}
    try:
        git_ops.push_tag(repo, tag, token)
    except git_ops.GitOperationError as exc:
        return {"status": "failed", "detail": f"tag push: {exc}"}
    return {"status": "pushed", "branch": branch, "tag": tag}


def _entry(layout: Any, repo_id: str) -> dict[str, Any]:
    return next(
        (
            dict(item)
            for item in manifest_entries(layout)
            if str(item.get("id") or "") == repo_id
        ),
        {},
    )


def assign(
    settings: Any,
    layout: Any,
    release: Mapping[str, Any],
    task: Mapping[str, Any],
    log: Callable[[str], None] = print,
) -> dict[str, Any]:
    """Give a reviewed feature its internal alpha version and tag.

    Runs after the independent review passed and before acceptance. A failed
    review never reaches this function, so a rework does not get a version.
    """

    repo_id = str(task.get("repo_id") or "")
    if not repo_id or not str(task.get("release_id") or ""):
        return {}
    repo = layout.repo_path(repo_id)
    if not (repo / ".git").exists():
        return {}
    data = dict((release.get("repos") or {}).get(repo_id) or {})
    final = str(data.get("version") or data.get("planned_version") or "")
    if not is_final(final):
        return {}
    number = next_alpha_number(repo, final)
    alpha = alpha_version(final, number)
    tag = f"v{alpha}"
    changed: list[str] = []
    try:
        presets = load_presets(settings.registry_path)
        _preset, changed = write_version(
            presets, repo, _entry(layout, repo_id), alpha
        )
    except PresetError as exc:
        result = {
            "version": alpha,
            "tag": tag,
            "status": "failed",
            "detail": f"preset: {exc}",
        }
        log(f"[prerelease] {repo_id}: {result['detail']}")
        return result
    if changed:
        try:
            git_ops.commit_paths(
                repo, changed, f"Version {alpha}"
            )
        except git_ops.GitOperationError as exc:
            result = {
                "version": alpha,
                "tag": tag,
                "status": "failed",
                "detail": f"commit: {exc}",
            }
            log(f"[prerelease] {repo_id}: {result['detail']}")
            return result
    try:
        git_ops.create_lightweight_tag(repo, tag)
    except git_ops.GitOperationError as exc:
        result = {
            "version": alpha,
            "tag": tag,
            "status": "failed",
            "detail": f"tag: {exc}",
        }
        log(f"[prerelease] {repo_id}: {result['detail']}")
        return result
    push = _push(repo, tag, settings)
    result = {
        "version": alpha,
        "tag": tag,
        "files": changed,
        "push": push,
        "status": push.get("status", ""),
    }
    log(
        f"[prerelease] {repo_id}: {alpha} ({push.get('status') or 'local'})"
    )
    return result


_FINALIZER_ROLE = """You are Forgel's release finalizer. The release audit
passed and the release is about to be published. The repositories currently
carry internal pre-release versions of semver form ``X.Y.Z-alpha.N`` (or
the PEP 440 equivalent ``X.Y.ZaN``), and a dependency may name the internal
version of another repository.

Name the replacement for every internal pre-release version in the listed
version and dependency files: the final release version it belongs to. Version
strings and dependency minimum versions only; nothing else. Do not add, remove
or reword any other content. Change only the files listed in the request; never
a test, a document, a control artifact or an ignored file. Return the
replacements; the runtime applies them and owns the commit, tag and
publication.
"""

FINALIZER_PROMPT = (
    _FINALIZER_ROLE
    + """
Return exactly one JSON object:
{"replacements": [{"repo": "main", "path": "pyproject.toml",
                   "from": "X.Y.Z-alpha.N", "to": "X.Y.Z"}]}

Every internal version listed in the request must appear exactly once.
"""
)

FINALIZER_NATIVE_PROMPT = (
    _FINALIZER_ROLE
    + """
The replacements are declared natively: call propose_replacements with the
replacements array, one entry per internal version naming repo, path, from
and to. Every internal version listed in the request must appear exactly once.
Never write an action as JSON text or tool-call markup.
"""
)

PRERELEASE_DECISION = "propose_replacements"

PRERELEASE_DECLARATION = ActionDeclaration(
    [
        Action(
            PRERELEASE_DECISION,
            "Propose the final release version that replaces every internal "
            "pre-release version in the listed files.",
            {
                "replacements": {
                    "type": "array",
                    "description": (
                        "One replacement per internal pre-release version."
                    ),
                    "items": {
                        "type": "object",
                        "properties": {
                            "repo": {
                                "type": "string",
                                "description": "The repository identifier.",
                            },
                            "path": {
                                "type": "string",
                                "description": (
                                    "The file path relative to the "
                                    "repository root."
                                ),
                            },
                            "from": {
                                "type": "string",
                                "description": (
                                    "The internal pre-release version."
                                ),
                            },
                            "to": {
                                "type": "string",
                                "description": "The final release version.",
                            },
                        },
                        "required": ["repo", "path", "from", "to"],
                    },
                }
            },
            ["replacements"],
            decision=True,
        ),
        context_page_action(),
    ]
)


def _native_supported(client: Any) -> bool:
    return bool(getattr(client, "supports_tools", False)) and callable(
        getattr(client, "complete_with_tools", None)
    )


def _replacement_items(raw: Any) -> list[Mapping[str, Any]] | None:
    if not isinstance(raw, list):
        return None
    items = [item for item in raw if isinstance(item, Mapping)]
    return items or None


def _native_replacements(
    context: str,
    client: ModelClient,
    model_name: str | None,
) -> list[Mapping[str, Any]]:
    """Ask a tool-capable model for the replacements through its tools."""

    messages = [
        ModelMessage("system", FINALIZER_NATIVE_PROMPT),
        ModelMessage(
            "user",
            context
            + "\n\nCall propose_replacements with the replacements list now.",
        ),
    ]

    def from_call(
        name: str, arguments: Mapping[str, Any]
    ) -> tuple[list[Mapping[str, Any]] | None, str]:
        if name != PRERELEASE_DECISION:
            return None, f"unknown action {name!r}"
        items = _replacement_items(arguments.get("replacements"))
        if items is None:
            return None, (
                "propose_replacements needs a replacements list with at "
                "least one entry"
            )
        return items, ""

    def from_text(
        raw: str,
    ) -> tuple[list[Mapping[str, Any]] | None, str]:
        objects = json_objects(raw)
        data = objects[-1] if objects else None
        items = (
            _replacement_items(data.get("replacements"))
            if isinstance(data, dict)
            else None
        )
        if items is None:
            return None, "the release finalizer returned no replacements"
        return items, ""

    def dispatch(name: str, arguments: Mapping[str, Any]) -> str:
        if name == "context_page":
            return read_stored_page(
                arguments.get("key"), arguments.get("page")
            )
        return f"call failed: unknown action {name!r}"

    return run_decision(
        client,
        messages,
        PRERELEASE_DECLARATION,
        DecisionRule(from_call=from_call, from_text=from_text),
        dispatch,
        model=model_name,
    )


def _is_version_file(relative: Path) -> bool:
    """A tracked file that may declare a version or a dependency minimum."""

    if any(part in TEST_PARTS for part in relative.parts[:-1]):
        return False
    name = relative.name
    if name in VERSION_FILE_NAMES:
        return True
    if name.startswith("requirements") and relative.suffix.lower() in {
        ".txt",
        ".in",
    }:
        return True
    return name.endswith(".gemspec")


def _version_files(repo: Path) -> list[str]:
    """Tracked version/dependency files; ignored and test files are excluded."""

    result: list[str] = []
    for relative in git_ops.tracked_files(repo):
        if not _is_version_file(Path(relative)):
            continue
        path = repo / relative
        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                continue
        except OSError:
            continue
        result.append(relative)
    return result


def scan_alpha_tokens(
    layout: Any, repos: Mapping[str, Any]
) -> dict[tuple[str, str], dict[str, str]]:
    """Internal versions in the release's version and dependency files."""

    found: dict[tuple[str, str], dict[str, str]] = {}
    for repo_id in repos:
        repo = layout.repo_path(str(repo_id))
        for relative in _version_files(repo):
            path = repo / relative
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            tokens: dict[str, str] = {}
            for match in ALPHA_IN_TEXT.finditer(text):
                tokens[match.group(0)] = match.group(1)
            for match in PEP_ALPHA_IN_TEXT.finditer(text):
                tokens[match.group(0)] = match.group(1)
            if tokens:
                found[(str(repo_id), relative)] = tokens
    return found


def _replace_in_files(
    repo: Path, files: Mapping[str, Mapping[str, str]]
) -> list[str]:
    changed: list[str] = []
    for relative, replacements in files.items():
        path = repo / relative
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        updated = text
        for old, new in replacements.items():
            updated = updated.replace(old, new)
        if updated == text:
            continue
        try:
            path.write_text(updated, encoding="utf-8")
            changed.append(relative)
        except OSError:
            continue
    return sorted(set(changed))


def version_context(layout: Any, release: Mapping[str, Any]) -> str:
    """The development versions a task may depend on, as prompt context."""

    lines: list[str] = []
    for entry in manifest_entries(layout):
        repo_id = str(entry.get("id") or "")
        data = dict((release.get("repos") or {}).get(repo_id) or {})
        final = str(data.get("version") or data.get("planned_version") or "")
        if not is_final(final):
            continue
        tags = alpha_tags(layout.repo_path(repo_id), final)
        latest = tags[max(tags)] if tags else ""
        current = (
            (latest[1:] if latest[:1] in ("v", "V") else latest)
            if latest
            else final
        )
        lines.append(
            f"- {repo_id}: release version {final}; current internal "
            f"version {current} (tag {latest or 'none'})"
        )
    return "\n".join(lines)


def finalize_versions(
    settings: Any,
    layout: Any,
    project: Mapping[str, Any],
    release: Mapping[str, Any],
    client: ModelClient | None,
    log: Callable[[str], None] = print,
) -> None:
    """Replace every internal alpha with the release version."""

    target = str(release.get("title") or release.get("id") or "")
    attribution = {
        "actor": "release finalizer",
        "stage": "release",
        "work": "release",
        "work_id": str(release.get("id") or ""),
        "title": str(release.get("title") or ""),
    }

    def conclude(state: str, detail: str) -> None:
        activity.step(
            layout,
            action="conclude the release finalization",
            target=target,
            state=state,
            detail=detail,
            **attribution,
        )

    repos = dict(release.get("repos") or {})
    try:
        with activity.action(
            layout,
            action="inspect the version files",
            target=target,
            **attribution,
        ) as inspect:
            found = scan_alpha_tokens(layout, repos)
            inspect.finish(
                activity.STATE_COMPLETED,
                (
                    f"{len(found)} file(s), "
                    f"{sum(len(tokens) for tokens in found.values())} "
                    "internal version(s)"
                    if found
                    else "no internal pre-release versions"
                ),
            )
        if not found:
            if isinstance(release, dict):
                release["version_replacements"] = []
                release["versions_finalized"] = True
            log(
                "[finalize] no internal pre-release versions in version files"
            )
            conclude(
                activity.STATE_COMPLETED,
                "no internal pre-release versions; no change",
            )
            return
    except Exception as exc:
        conclude(activity.STATE_FAILED, f"error: {exc}")
        raise
    try:
        if client is None:
            raise RuntimeError(
                "no model is configured for the release finalizer"
            )
        lines = [
            f"- {repo_id}:{relative}: {token} -> {base}"
            for (repo_id, relative), tokens in sorted(found.items())
            for token, base in sorted(tokens.items())
        ]
        context = (
            "Project: "
            f"{project.get('name')} ({project.get('id')})\n\n"
            "Repositories and versions:\n"
            + (version_context(layout, release) or "- none")
            + "\n\nInternal versions that must be replaced:\n"
            + "\n".join(lines)
        )
        with activity.action(
            layout,
            actor="release finalizer",
            stage="release",
            action="replace the internal release versions",
            target=target,
            work="release",
            work_id=str(release.get("id") or ""),
            title=str(release.get("title") or ""),
        ):
            model_name = project_model_name(layout.control)
            if _native_supported(client):
                items: Any = _native_replacements(
                    context, client, model_name
                )
            else:
                raw = client.complete(
                    [
                        ModelMessage("system", FINALIZER_PROMPT),
                        ModelMessage(
                            "user",
                            context + "\n\nReturn the replacement JSON now.",
                        ),
                    ],
                    model=model_name,
                )
                objects = json_objects(raw)
                data = objects[-1] if objects else None
                items = (
                    data.get("replacements")
                    if isinstance(data, dict)
                    else None
                )
                if not isinstance(items, list) or not items:
                    raise RuntimeError(
                        "the release finalizer returned no replacements"
                    )
        confirmed: dict[tuple[str, str], dict[str, str]] = {}
        for item in items:
            if not isinstance(item, dict):
                continue
            repo_id = str(
                item.get("repo") or item.get("repo_id") or ""
            ).strip()
            relative = str(item.get("path") or "").strip()
            if relative.startswith("./"):
                relative = relative[2:]
            old = str(item.get("from") or "").strip()
            new = str(item.get("to") or "").strip()
            key = (repo_id, relative)
            if found.get(key, {}).get(old) == new:
                confirmed.setdefault(key, {})[old] = new
        for (repo_id, relative), tokens in sorted(found.items()):
            replacements = confirmed.get((repo_id, relative), {})
            if replacements:
                detail = "; ".join(
                    f"{old} -> {new}"
                    for old, new in sorted(replacements.items())
                )
                state = activity.STATE_COMPLETED
            else:
                detail = "no confirmed replacement"
                state = activity.STATE_FAILED
            activity.step(
                layout,
                action="decide the version replacement",
                target=f"{repo_id}:{relative}",
                state=state,
                detail=detail,
                **attribution,
            )
        missing = [
            f"{repo_id}:{relative}: {token}"
            for (repo_id, relative), tokens in sorted(found.items())
            for token in sorted(tokens)
            if token not in confirmed.get((repo_id, relative), {})
        ]
        if missing:
            raise RuntimeError(
                "the release finalizer did not replace: "
                + ", ".join(missing)
            )
        applied: list[dict[str, str]] = []
        applied_files = 0
        for (repo_id, relative), replacements in sorted(
            confirmed.items()
        ):
            repo = layout.repo_path(str(repo_id))
            changed = _replace_in_files(
                repo, {relative: replacements}
            )
            if changed:
                git_ops.commit_paths(
                    repo,
                    changed,
                    f"Finalize release {release.get('id')}",
                )
                for old, new in sorted(replacements.items()):
                    applied.append(
                        {
                            "repo": str(repo_id),
                            "path": relative,
                            "from": old,
                            "to": new,
                        }
                    )
                applied_files += 1
                log(
                    f"[finalize] {repo_id}: {relative}: replaced "
                    f"{len(replacements)} internal version(s)"
                )
                activity.step(
                    layout,
                    action="apply the final release version",
                    target=f"{repo_id}:{relative}",
                    state=activity.STATE_COMPLETED,
                    detail=(
                        f"replaced {len(replacements)} internal "
                        f"version(s): "
                        + "; ".join(
                            f"{old} -> {new}"
                            for old, new in sorted(replacements.items())
                        )
                    ),
                    **attribution,
                )
            else:
                activity.step(
                    layout,
                    action="apply the final release version",
                    target=f"{repo_id}:{relative}",
                    state=activity.STATE_COMPLETED,
                    detail="no change",
                    **attribution,
                )
        remaining = scan_alpha_tokens(layout, repos)
        if remaining:
            raise RuntimeError(
                "internal pre-release versions remain: "
                + ", ".join(
                    f"{repo_id}:{relative}: {token}"
                    for (repo_id, relative), tokens in sorted(
                        remaining.items()
                    )
                    for token in sorted(tokens)
                )
            )
        if isinstance(release, dict):
            release["version_replacements"] = applied
            release["versions_finalized"] = True
        conclude(
            activity.STATE_COMPLETED,
            (
                f"replaced {len(applied)} internal version(s) in "
                f"{applied_files} file(s)"
                if applied
                else "no change"
            ),
        )
    except Exception as exc:
        conclude(activity.STATE_FAILED, f"error: {exc}")
        raise
