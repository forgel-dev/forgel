"""Whether a project needs a real program e2e and whether the contract has one.

The program e2e tests the whole construction and the real user experience, not
one repository. It is required when repositories interact (a ``depends_on``
edge), when the project has a UI repository — frontend, mobile, desktop or an
acceptance/e2e surface — or when the environment mounts sibling repositories.
These are hard requirements: the planner and QA never defer them.

A mobile product needs a real emulator, simulator or device, just as a web
product needs a real browser and an interactive console product needs a real
session. A missing capability fails the task and names what to provide; it is
never recorded as a skipped pass. Only an explicit owner decision to change
the product scope can remove the requirement.

A database, cache, broker or other service used in the production version is
part of the local end-to-end stack, not an external dependency. Only a
genuinely external call may be stubbed.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from .environment import Environment
from .layout import ProjectLayout
from .program_manifest import entries
from .project_config import e2e_enabled

UI_ROLES = {
    "frontend",
    "acceptance",
    "e2e",
    "mobile",
    "ios",
    "android",
    "desktop",
    "ui",
}
MOBILE_ROLES = {"mobile", "ios", "android"}


def _repo_reasons(
    repos: Sequence[Mapping[str, Any]],
) -> tuple[list[str], list[str]]:
    hard: list[str] = []
    edges = [
        (str(repo.get("id")), str(parent))
        for repo in repos
        for parent in (repo.get("depends_on") or [])
    ]
    if edges:
        hard.append(
            "repositories interact: "
            + ", ".join(f"{child}->{parent}" for child, parent in edges)
        )
    roles = {str(repo.get("role") or "") for repo in repos}
    special = sorted(roles & UI_ROLES)
    if special:
        hard.append(
            "the project has a " + "/".join(special) + " UI repository"
        )
    mobile = sorted(roles & MOBILE_ROLES)
    if mobile:
        hard.append(
            "the " + "/".join(mobile) + " product needs a real emulator, "
            "simulator or device"
        )
    return hard, []


def integration_reasons(
    layout: ProjectLayout,
    environment: Environment | None,
    extra_repos: Sequence[Mapping[str, Any]] = (),
) -> tuple[list[str], list[str]]:
    """Hard and deferred reasons a program e2e is expected."""

    if not e2e_enabled(layout.control):
        return [], []
    repos = [*entries(layout), *extra_repos]
    hard, deferred = _repo_reasons(repos)
    if environment is not None and environment.mounts:
        hard.append("the environment mounts sibling repositories")
    return hard, deferred


def integration_required(
    layout: ProjectLayout,
    environment: Environment | None,
    extra_repos: Sequence[Mapping[str, Any]] = (),
) -> tuple[bool, str]:
    """Whether a program e2e is expected at all, and why."""

    hard, deferred = integration_reasons(
        layout, environment, extra_repos
    )
    reasons = [*hard, *deferred]
    return bool(reasons), "; ".join(reasons)


def integration_problem(
    layout: ProjectLayout,
    environment: Environment | None,
    extra_repos: Sequence[Mapping[str, Any]] = (),
) -> str:
    """A hard reason the project lacks a required program e2e, or ``""``."""

    hard, _deferred = integration_reasons(
        layout, environment, extra_repos
    )
    if not hard:
        return ""
    if environment is not None and environment.e2e:
        return ""
    return (
        f"the project needs a real program e2e ({'; '.join(hard)}); declare "
        "e2e commands in environment.yaml and provide the image, services, "
        "real UI (browser, emulator, simulator, device or interactive "
        "session) and tools they need. The runtime never defers this check "
        "or records it as a skipped pass"
    )


def integration_warning(
    layout: ProjectLayout,
    environment: Environment | None,
    extra_repos: Sequence[Mapping[str, Any]] = (),
) -> str:
    """No deferral is allowed; kept for callers that expect the hook."""

    return ""
