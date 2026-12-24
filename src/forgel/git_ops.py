"""Git operations for the pull-request flow.

No force-push, no direct push to the base branch. Authentication is passed to
git through environment-scoped configuration, so a token never appears in the
URL, argv or ``.git/config``.
"""

from __future__ import annotations

import base64
import os
import shutil
import subprocess
from pathlib import Path

SECRET_SUFFIXES = (".pem", ".key", ".p12", ".pfx")
SECRET_NAMES = {".env", "secrets.toml", "id_rsa", "id_ed25519"}


class GitOperationError(RuntimeError):
    """A git command failed or the operation is unsafe."""


def _run(
    repo: Path,
    *args: str,
    env: dict[str, str] | None = None,
    timeout: float = 3_600.0,
) -> subprocess.CompletedProcess[str]:
    merged = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    if env:
        merged.update(env)
    try:
        return subprocess.run(
            ["git", *args],
            cwd=str(repo),
            capture_output=True,
            text=True,
            errors="replace",
            env=merged,
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise GitOperationError(f"git {' '.join(args)} failed: {exc}") from exc


def _ok(
    repo: Path,
    *args: str,
    env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    result = _run(repo, *args, env=env)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(f"git {' '.join(args)} failed: {detail}")
    return result


def auth_env(token: str | None) -> dict[str, str] | None:
    if not token:
        return None
    encoded = base64.b64encode(
        f"x-access-token:{token}".encode("utf-8")
    ).decode("ascii")
    return {
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "http.extraheader",
        "GIT_CONFIG_VALUE_0": f"AUTHORIZATION: basic {encoded}",
    }


def is_https(url: str) -> bool:
    return url.startswith(("https://", "http://"))


def ssh_url(url: str) -> str:
    """The SSH form of an HTTPS remote, when the host supports it."""

    if not is_https(url):
        return ""
    rest = url.split("://", 1)[1]
    host, _, path = rest.partition("/")
    if not host or not path:
        return ""
    return f"git@{host}:{path}"


def current_branch(repo: Path) -> str:
    result = _ok(repo, "rev-parse", "--abbrev-ref", "HEAD")
    branch = result.stdout.strip()
    if not branch or branch == "HEAD":
        raise GitOperationError("HEAD is detached; check out a branch first")
    return branch


def is_dirty(repo: Path) -> bool:
    return bool(_ok(repo, "status", "--porcelain").stdout.strip())


def head_sha(repo: Path) -> str:
    return _ok(repo, "rev-parse", "HEAD").stdout.strip()


def remote_branch_sha(
    repo: Path, branch: str, token: str | None = None
) -> str:
    """The commit a repository's origin publishes for one branch."""

    origin = origin_url(repo)
    env = auth_env(token) if is_https(origin) else None
    result = _run(
        repo,
        "ls-remote",
        "--heads",
        "origin",
        branch,
        env=env,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(f"git ls-remote failed: {detail}")
    ref = f"refs/heads/{branch}"
    for line in result.stdout.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1] == ref:
            return parts[0]
    return ""


def status_paths(repo: Path) -> list[str]:
    result = _run(repo, "status", "--porcelain", "--untracked-files=all")
    paths: list[str] = []
    for line in result.stdout.splitlines():
        if len(line) <= 3:
            continue
        value = line[3:].strip().strip('"')
        if " -> " in value:
            value = value.split(" -> ", 1)[1].strip('"')
        paths.append(value)
    return paths


def tracked_files(repo: Path) -> list[str]:
    """Repository-relative paths tracked by git; ignored files are excluded."""

    result = _run(repo, "ls-files", "-z")
    if result.returncode != 0:
        return []
    return [
        item for item in result.stdout.split("\0") if item
    ]


def tags(repo: Path) -> list[str]:
    """All tag names, oldest to newest is not guaranteed; callers sort."""

    result = _run(repo, "tag", "--list")
    return [
        line.strip()
        for line in result.stdout.splitlines()
        if line.strip()
    ]


def diff(
    repo: Path,
    base: str,
    head: str = "HEAD",
    stat: bool = False,
    exclude: str = "",
) -> str:
    """A diff between two revisions, optionally the shortstat form."""

    args = ["diff"]
    if stat:
        args.append("--stat")
    args.append(f"{base}..{head}")
    if exclude:
        args.extend(["--", ".", f":(exclude){exclude}"])
    result = _run(repo, *args)
    return result.stdout if result.returncode == 0 else ""


def working_diff(repo: Path, stat: bool = False) -> str:
    """The uncommitted change against HEAD, including unstaged edits."""

    args = ["diff", "HEAD"]
    if stat:
        args.append("--stat")
    result = _run(repo, *args)
    return result.stdout if result.returncode == 0 else ""


def tag_baseline(repo: Path) -> None:
    _ok(repo, "tag", "-f", "forgel-baseline")


def tag_sha(repo: Path, tag: str) -> str:
    result = _run(repo, "rev-list", "-n", "1", f"refs/tags/{tag}")
    return result.stdout.strip() if result.returncode == 0 else ""


def delete_tag(repo: Path, tag: str) -> bool:
    """Delete one local tag; returns whether it existed."""

    if not tag_sha(repo, tag):
        return False
    _ok(repo, "tag", "-d", tag)
    return True


def create_tag(
    repo: Path,
    tag: str,
    message: str,
    sha: str = "",
) -> None:
    existing = tag_sha(repo, tag)
    if existing:
        raise GitOperationError(
            f"tag {tag!r} already exists at {existing}"
        )
    args = ["tag", "-a", tag, "-m", message]
    if sha:
        args.append(sha)
    _ok(repo, *args)


def create_lightweight_tag(repo: Path, tag: str) -> None:
    """Create a local lightweight tag for an internal pre-release."""

    existing = tag_sha(repo, tag)
    if existing:
        raise GitOperationError(
            f"tag {tag!r} already exists at {existing}"
        )
    _ok(repo, "tag", tag)


def push_tag(
    repo: Path,
    tag: str,
    token: str | None = None,
    force: bool = False,
) -> None:
    ref = f"refs/tags/{tag}"
    args = ["push", *(["--force"] if force else []), "origin", ref]
    if token and is_https(origin_url(repo)):
        result = _run(repo, *args, env=auth_env(token))
        if result.returncode == 0:
            return
        result = _run(repo, *args)
        if result.returncode == 0:
            return
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(f"tag push failed: {detail}")
    result = _run(repo, *args)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(f"tag push failed: {detail}")


def origin_url(repo: Path) -> str:
    result = _run(repo, "remote", "get-url", "origin")
    return result.stdout.strip() if result.returncode == 0 else ""


def _normalize_remote(url: str) -> str:
    return url.rstrip("/").removesuffix(".git")


def ensure_remote(repo: Path, url: str) -> None:
    existing = origin_url(repo)
    if not existing:
        _ok(repo, "remote", "add", "origin", url)
        return
    if _normalize_remote(existing) != _normalize_remote(url):
        raise GitOperationError(
            f"origin is {existing!r}, expected {url!r}; refusing to push to "
            "a different repository"
        )


def fetch(repo: Path, token: str | None = None) -> None:
    origin = origin_url(repo)
    if token and is_https(origin):
        result = _run(
            repo, "fetch", "--prune", "origin", env=auth_env(token)
        )
        if result.returncode == 0:
            return
        # The token may be expired or lack access while the host's own
        # session or SSH key still works; fall back before failing.
        result = _run(repo, "fetch", "--prune", "origin")
        if result.returncode == 0:
            return
    elif is_https(origin):
        result = _run(repo, "fetch", "--prune", "origin")
        if result.returncode == 0:
            return
    alternate = ssh_url(origin)
    if alternate:
        result = _run(repo, "fetch", "--prune", alternate)
        if result.returncode == 0:
            return
    _ok(repo, "fetch", "--prune", "origin")


def branch_exists(repo: Path, name: str) -> bool:
    result = _run(repo, "show-ref", "--verify", f"refs/heads/{name}")
    return result.returncode == 0


def ref_exists(repo: Path, ref: str) -> bool:
    result = _run(repo, "rev-parse", "--verify", "--quiet", ref)
    return result.returncode == 0


def create_branch(repo: Path, name: str) -> None:
    if branch_exists(repo, name):
        raise GitOperationError(
            f"branch {name!r} already exists; check it out instead"
        )
    _ok(repo, "checkout", "-b", name)


def checkout(repo: Path, name: str) -> None:
    if not branch_exists(repo, name):
        raise GitOperationError(f"branch {name!r} does not exist")
    _ok(repo, "checkout", name)


def is_ancestor(repo: Path, ancestor: str, descendant: str) -> bool:
    result = _run(repo, "merge-base", "--is-ancestor", ancestor, descendant)
    if result.returncode not in {0, 1}:
        raise GitOperationError(
            f"cannot compare {ancestor} and {descendant}: "
            f"{result.stderr.strip()}"
        )
    return result.returncode == 0


def rebase(repo: Path, upstream: str, token: str | None = None) -> None:
    env = auth_env(token) if is_https(origin_url(repo)) else None
    result = _run(repo, "rebase", upstream, env=env)
    if result.returncode != 0:
        _run(repo, "rebase", "--abort")
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(
            "upstream moved and the rebase has conflicts; resolve it "
            f"manually and publish again. {detail}"
        )


def staged_files(repo: Path) -> list[str]:
    result = _run(repo, "diff", "--cached", "--name-only")
    return [
        line.strip()
        for line in result.stdout.splitlines()
        if line.strip()
    ]


def secret_like(paths: list[str]) -> list[str]:
    suspicious: list[str] = []
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        if name.startswith(".env.") and name.endswith(".example"):
            continue
        if (
            name in SECRET_NAMES
            or name.startswith((".env.", "id_rsa", "id_ed25519"))
            or name.endswith(SECRET_SUFFIXES)
        ):
            suspicious.append(path)
    return suspicious


def commit_all(repo: Path, message: str) -> str:
    _ok(repo, "add", "-A")
    staged = staged_files(repo)
    if not staged:
        return head_sha(repo)
    suspicious = secret_like(staged)
    if suspicious:
        raise GitOperationError(
            "refusing to commit files that look like secrets: "
            + ", ".join(suspicious)
        )
    _ok(
        repo,
        "-c",
        "user.name=Forgel",
        "-c",
        "user.email=forgel@localhost",
        "commit",
        "-s",
        "-q",
        "-m",
        message,
    )
    return head_sha(repo)


def _known_path(repo: Path, path: str) -> bool:
    """True when a path can be staged: it exists or git tracks it."""

    if (repo / path).exists():
        return True
    result = _run(repo, "ls-files", "--error-unmatch", "--", path)
    return result.returncode == 0


def is_tracked(repo: Path, path: str) -> bool:
    """True when git tracks the path, even if it was deleted."""

    result = _run(repo, "ls-files", "--error-unmatch", "--", path)
    return result.returncode == 0


def revert_paths(repo: Path, paths: list[str]) -> list[str]:
    """Restore tracked files and delete untracked ones.

    Used when the completion step decides a dirty path is temporary work that
    must not survive: the file is restored to its committed state or removed.
    """

    handled: list[str] = []
    for path in paths:
        if is_tracked(repo, path):
            _ok(repo, "checkout", "--", path)
        else:
            target = repo / path
            try:
                if target.is_dir():
                    shutil.rmtree(target)
                elif target.exists():
                    target.unlink()
            except OSError as exc:
                raise GitOperationError(
                    f"cannot remove {path}: {exc}"
                ) from exc
        handled.append(path)
    return handled


def add_ignores(repo: Path, paths: list[str]) -> list[str]:
    """Add exact repository-relative paths to ``.gitignore``.

    Returns the paths that needed a new entry. The file itself stays on disk;
    only the ignore rule is a repository change.
    """

    file = repo / ".gitignore"
    lines = (
        file.read_text(encoding="utf-8").splitlines()
        if file.is_file()
        else []
    )
    added: list[str] = []
    for path in paths:
        ignored = _run(repo, "check-ignore", "-q", "--", path)
        if ignored.returncode == 0:
            continue
        entry = "/" + path.lstrip("/")
        if entry in lines:
            continue
        lines.append(entry)
        added.append(path)
    if added:
        file.write_text(
            "\n".join(lines).rstrip() + "\n", encoding="utf-8"
        )
    return added


def commit_paths(repo: Path, paths: list[str], message: str) -> str:
    """Commit only the given paths, leaving other worktree changes alone."""

    existing = [
        item for item in paths if item and _known_path(repo, item)
    ]
    if not existing:
        return head_sha(repo)
    suspicious = secret_like(existing)
    if suspicious:
        raise GitOperationError(
            "refusing to commit files that look like secrets: "
            + ", ".join(suspicious)
        )
    _ok(repo, "add", "--", *existing)
    if not staged_files(repo):
        # Nothing new to record: the work is already in HEAD (a previous
        # attempt committed it). This is a success, not a commit failure,
        # and it does not depend on the git message locale.
        return head_sha(repo)
    result = _run(
        repo,
        "-c",
        "user.name=Forgel",
        "-c",
        "user.email=forgel@localhost",
        "commit",
        "-s",
        "-q",
        "-m",
        message,
        "--",
        *existing,
    )
    if result.returncode != 0:
        detail = (result.stdout + result.stderr).lower()
        if "nothing to commit" not in detail and "no changes added" not in detail:
            raise GitOperationError(
                "commit failed: " + (result.stderr or result.stdout).strip()
            )
    return head_sha(repo)


def push(repo: Path, branch: str, token: str | None = None) -> None:
    origin = origin_url(repo)
    if is_https(origin):
        if token:
            result = _run(
                repo,
                "push",
                "--set-upstream",
                "origin",
                branch,
                env=auth_env(token),
            )
            if result.returncode == 0:
                return
        # Fall back to the host's own HTTPS session, then to SSH.
        result = _run(
            repo, "push", "--set-upstream", "origin", branch
        )
        if result.returncode == 0:
            return
        alternate = ssh_url(origin)
        if alternate:
            result = _run(repo, "push", alternate, branch)
            if result.returncode == 0:
                return
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(
            f"push failed (no force-push is attempted): {detail}"
        )
    result = _run(repo, "push", "--set-upstream", "origin", branch)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise GitOperationError(
            f"push failed (no force-push is attempted): {detail}"
        )


def last_commit_subject(repo: Path) -> str:
    result = _run(repo, "log", "-1", "--format=%s")
    return result.stdout.strip() if result.returncode == 0 else ""


def commits_since(repo: Path, ref: str) -> int:
    result = _run(repo, "rev-list", "--count", f"{ref}..HEAD")
    try:
        return int(result.stdout.strip()) if result.returncode == 0 else 0
    except ValueError:
        return 0
