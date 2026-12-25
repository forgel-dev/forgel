"""Shared hosting-service isolation for the unit suite.

Every test that adopts or extracts a local repository calls ``isolate_github``
so the suite gives the same result with or without hosting credentials on the
host and no check reaches a host outside the machine. Tests that describe an
explicit hosting outcome patch the adoption client with ``ConfiguredAuth`` and
``FakeGithubService`` instead of opening a connection.
"""

from __future__ import annotations

import os
from contextlib import ExitStack, contextmanager
from typing import Any
from unittest.mock import patch

from forgel.providers.github_auth import AuthToken, DEFAULT_API_BASE

GITHUB_CREDENTIAL_ENV = (
    "FORGEL_GITHUB_TOKEN",
    "GITHUB_TOKEN",
    "GH_TOKEN",
    "FORGEL_GITHUB_APP_ID",
    "GITHUB_APP_ID",
    "FORGEL_GITHUB_APP_PRIVATE_KEY",
    "FORGEL_GITHUB_APP_PRIVATE_KEY_PATH",
    "FORGEL_GITHUB_INSTALLATION_ID",
    "FORGEL_GITHUB_API_BASE",
    "FORGEL_GITHUB_ORG",
)


def _unexpected_github_request(*_args: Any, **_kwargs: Any) -> Any:
    raise AssertionError(
        "the test reached the GitHub API without a configured service"
    )


@contextmanager
def no_hosting_service():
    """Run with no host credentials and refuse every outgoing request."""

    from forgel.providers.github_auth import GithubAuth

    with ExitStack() as stack:
        stack.enter_context(
            patch.dict(
                os.environ,
                {key: "" for key in GITHUB_CREDENTIAL_ENV},
            )
        )
        stack.enter_context(
            patch.object(GithubAuth, "pat", return_value="")
        )
        stack.enter_context(
            patch.object(GithubAuth, "app_ready", return_value=False)
        )
        stack.enter_context(
            patch.object(GithubAuth, "session_token", return_value="")
        )
        stack.enter_context(
            patch(
                "urllib.request.urlopen",
                side_effect=_unexpected_github_request,
            )
        )
        yield


def isolate_github(case: Any) -> None:
    """Make one unit test independent of the host's GitHub setup."""

    guard = no_hosting_service()
    guard.__enter__()
    case.addCleanup(guard.__exit__, None, None, None)


class ConfiguredAuth:
    """Resolved hosting credentials without using the host environment."""

    api_base = DEFAULT_API_BASE

    def __init__(self, _home: Any) -> None:
        pass

    def resolve(self, prefer: str = "auto") -> AuthToken:
        return AuthToken(token="test-token", kind="pat")


class FakeGithubService:
    """A deterministic in-process stand-in for the GitHub API client."""

    def __init__(
        self,
        *,
        login: str = "octocat",
        user_error: Exception | None = None,
        create_error: Exception | None = None,
        clone_url: str = "",
    ) -> None:
        self.login = login
        self.user_error = user_error
        self.create_error = create_error
        self.clone_url = clone_url
        self.created: list[dict[str, Any]] = []

    def user(self) -> dict[str, Any]:
        if self.user_error is not None:
            raise self.user_error
        return {"login": self.login}

    def create_repo(
        self,
        owner: str,
        name: str,
        private: bool = True,
        description: str = "",
    ) -> dict[str, Any]:
        if self.create_error is not None:
            raise self.create_error
        self.created.append(
            {
                "owner": owner,
                "name": name,
                "private": private,
                "description": description,
            }
        )
        url = self.clone_url or f"https://github.com/{owner}/{name}.git"
        return {
            "full_name": f"{owner}/{name}",
            "clone_url": url,
        }
