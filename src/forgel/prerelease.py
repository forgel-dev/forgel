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

from . import git_ops
from .model import ModelClient, ModelMessage, project_model_name
from .model_output import json_objects
from .presets import PresetError, load_presets, write_version
from .program_manifest import entries as manifest_entries

ALPHA = re.compile(
    r"^(?P<base>\d+\.\d+\.\d+)-alpha(?P<number>\d+)$"
)
PEP_ALPHA = re.compile(
    r"^(?P<base>\d+\.\d+\.\d+)a(?P<number>\d+)$"
)
FINAL = re.compile(r"^\d+\.\d+\.\d+$")
ALPHA_IN_TEXT = re.compile(
    r"(?<![\w.])(\d+\.\d+\.\d+)-alpha(\d+)(?![\w.])"
)
PEP_ALPHA_IN_TEXT = re.compile(
    r"(?<![\w.])(\d+\.\d+\.\d+)a(\d+)(?![\w.])"
)
TEXT_SUFFIXES = {
    ".py",
    ".toml",
    ".cfg",
    ".ini",
    ".json",
    ".md",
    ".txt",
    ".yaml",
    ".yml",
    ".sh",
    ".js",
    ".ts",
    ".mjs",
    ".rb",
    ".lock",
    ".in",
}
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
    return f"{final}-alpha{int(number)}"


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
    final = str(data.get("planned_version") or data.get("version") or "")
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


FINALIZER_PROMPT = """You are Forgel's release finalizer. The release audit
passed and the release is about to be published. The repositories currently
carry internal pre-release versions of the form ``X.Y.Z-alphaN`` (or the
equivalent ``X.Y.ZaN``), and a dependency may name the internal version of
another repository.

Name the replacement for every internal pre-release version in the code: the
final release version it belongs to. Version strings and dependency minimum
versions only; nothing else. Do not add, remove or reword any other content.
Return the replacements; the runtime applies them and owns the commit, tag
and publication.

Return exactly one JSON object:
{"replacements": [{"from": "X.Y.Z-alphaN", "to": "X.Y.Z"}]}

Every internal version present in the repositories must appear exactly once.
"""


def _text_files(repo: Path) -> list[Path]:
    files: list[Path] = []
    for path in repo.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(repo)
        if ".git" in relative.parts:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            if path.stat().st_size > MAX_FILE_BYTES:
                continue
        except OSError:
            continue
        files.append(path)
    return files


def scan_alpha_tokens(
    layout: Any, repos: Mapping[str, Any]
) -> dict[str, str]:
    """Every internal version string in the release repositories."""

    found: dict[str, str] = {}
    for repo_id in repos:
        repo = layout.repo_path(str(repo_id))
        for path in _text_files(repo):
            try:
                text = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            for match in ALPHA_IN_TEXT.finditer(text):
                found[f"{match.group(1)}-alpha{match.group(2)}"] = (
                    match.group(1)
                )
            for match in PEP_ALPHA_IN_TEXT.finditer(text):
                found[f"{match.group(1)}a{match.group(2)}"] = match.group(1)
    return found


def _replace_in_repo(
    repo: Path, replacements: Mapping[str, str]
) -> list[str]:
    changed: list[str] = []
    for path in _text_files(repo):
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
            changed.append(path.relative_to(repo).as_posix())
        except OSError:
            continue
    return sorted(set(changed))


def version_context(layout: Any, release: Mapping[str, Any]) -> str:
    """The development versions a task may depend on, as prompt context."""

    lines: list[str] = []
    for entry in manifest_entries(layout):
        repo_id = str(entry.get("id") or "")
        data = dict((release.get("repos") or {}).get(repo_id) or {})
        final = str(data.get("planned_version") or data.get("version") or "")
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

    repos = dict(release.get("repos") or {})
    replacements: dict[str, str] = {}
    for repo_id, data in repos.items():
        final = str(data.get("planned_version") or data.get("version") or "")
        if not is_final(final):
            continue
        repo = layout.repo_path(str(repo_id))
        for number in alpha_tags(repo, final):
            replacements[f"{final}-alpha{number}"] = final
    # The code may carry the PEP 440 spelling of the same alpha; only a form
    # that actually appears has to be replaced.
    for token, base in scan_alpha_tokens(layout, repos).items():
        replacements.setdefault(token, base)
    if not replacements:
        log("[finalize] no internal pre-release versions")
        return
    if client is None:
        raise RuntimeError("no model is configured for the release finalizer")
    context = (
        "Project: "
        f"{project.get('name')} ({project.get('id')})\n\n"
        "Repositories and versions:\n"
        + (
            version_context(layout, release)
            or "- none"
        )
        + "\n\nInternal versions that must be replaced:\n"
        + "\n".join(f"- {old} -> {new}" for old, new in sorted(replacements.items()))
    )
    raw = client.complete(
        [
            ModelMessage("system", FINALIZER_PROMPT),
            ModelMessage(
                "user",
                context + "\n\nReturn the replacement JSON now.",
            ),
        ],
        model=project_model_name(layout.control),
    )
    objects = json_objects(raw)
    data = objects[-1] if objects else None
    items = data.get("replacements") if isinstance(data, dict) else None
    if not isinstance(items, list) or not items:
        raise RuntimeError("the release finalizer returned no replacements")
    confirmed: dict[str, str] = {}
    for item in items:
        if not isinstance(item, dict):
            continue
        old = str(item.get("from") or "").strip()
        new = str(item.get("to") or "").strip()
        if replacements.get(old) == new:
            confirmed[old] = new
    missing = sorted(set(replacements) - set(confirmed))
    if missing:
        raise RuntimeError(
            "the release finalizer did not replace: " + ", ".join(missing)
        )
    for repo_id in repos:
        repo = layout.repo_path(str(repo_id))
        changed = _replace_in_repo(repo, confirmed)
        if changed:
            git_ops.commit_paths(
                repo, changed, f"Finalize release {release.get('id')}"
            )
            log(
                f"[finalize] {repo_id}: replaced "
                f"{len(confirmed)} internal version(s)"
            )
    remaining = scan_alpha_tokens(layout, repos)
    if remaining:
        raise RuntimeError(
            "internal pre-release versions remain: "
            + ", ".join(sorted(remaining))
        )
