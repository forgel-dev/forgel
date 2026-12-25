"""Named remote access tokens for the daemon API.

The owner creates, lists and revokes named tokens on the machine that runs the
daemon. A token secret is returned only by the creation call and is never
stored: the store keeps a salted digest of the secret plus the token's name,
creation time and last use. A secret therefore cannot be recovered from the
store or from any later operation, while an active token stays usable across
daemon restarts until it is revoked.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import secrets
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import daemon_http

TOKENS_FILE = "daemon.access_tokens.json"
STORE_VERSION = 1

_LOCKS: dict[Path, threading.RLock] = {}
_LOCKS_GUARD = threading.Lock()


class AccessTokenError(RuntimeError):
    """An access token operation was refused."""


def tokens_path(home: Path | str) -> Path:
    """The private access token store of one engine home."""

    return Path(home).expanduser().resolve() / TOKENS_FILE


def _lock_for(home: Path | str) -> threading.RLock:
    resolved = Path(home).expanduser().resolve()
    with _LOCKS_GUARD:
        lock = _LOCKS.get(resolved)
        if lock is None:
            lock = threading.RLock()
            _LOCKS[resolved] = lock
        return lock


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _digest(salt: str, secret: str) -> str:
    return hashlib.sha256(f"{salt}:{secret}".encode("utf-8")).hexdigest()


def _read(path: Path) -> list[dict[str, Any]]:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError as exc:
        raise AccessTokenError(
            f"the access token store at {path} cannot be read: {exc}"
        ) from exc
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise AccessTokenError(
            f"the access token store at {path} is not valid JSON: {exc}"
        ) from exc
    if not isinstance(data, dict):
        raise AccessTokenError(
            f"the access token store at {path} is not a JSON object"
        )
    entries = data.get("tokens", [])
    if not isinstance(entries, list):
        raise AccessTokenError(
            f"the access token store at {path} has no token list"
        )
    tokens: list[dict[str, Any]] = []
    for item in entries:
        if not isinstance(item, dict):
            raise AccessTokenError(
                f"the access token store at {path} holds an invalid entry"
            )
        name = item.get("name")
        salt = item.get("salt")
        digest = item.get("secret_hash")
        created = item.get("created_at")
        if not all(
            isinstance(value, str) and value
            for value in (name, salt, digest, created)
        ):
            raise AccessTokenError(
                f"the access token store at {path} holds an incomplete entry"
            )
        last_used = item.get("last_used_at")
        tokens.append(
            {
                "name": name,
                "salt": salt,
                "secret_hash": digest,
                "created_at": created,
                "last_used_at": (
                    str(last_used)
                    if isinstance(last_used, str) and last_used
                    else None
                ),
            }
        )
    return tokens


def _write(path: Path, tokens: list[dict[str, Any]]) -> None:
    payload = {
        "version": STORE_VERSION,
        "tokens": tokens,
    }
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    try:
        daemon_http.write_private_file(path, text)
    except OSError as exc:
        raise AccessTokenError(
            f"the access token store at {path} could not be written: {exc}"
        ) from exc


def _public(entry: dict[str, Any]) -> dict[str, Any]:
    return {
        "name": str(entry["name"]),
        "created_at": str(entry["created_at"]),
        "last_used_at": entry.get("last_used_at"),
    }


def create_token(home: Path | str, name: str) -> dict[str, Any]:
    """Create one named token and return its secret exactly once."""

    token_name = str(name).strip()
    if not token_name:
        raise AccessTokenError("a token name must not be empty")
    path = tokens_path(home)
    with _lock_for(home):
        tokens = _read(path)
        if any(entry["name"] == token_name for entry in tokens):
            raise AccessTokenError(
                f"an access token named '{token_name}' already exists"
            )
        secret = secrets.token_urlsafe(32)
        salt = secrets.token_hex(16)
        entry = {
            "name": token_name,
            "salt": salt,
            "secret_hash": _digest(salt, secret),
            "created_at": _now(),
            "last_used_at": None,
        }
        tokens.append(entry)
        _write(path, tokens)
    result = _public(entry)
    result["secret"] = secret
    return result


def list_tokens(home: Path | str) -> list[dict[str, Any]]:
    """The active tokens with their name, creation time and last use."""

    path = tokens_path(home)
    with _lock_for(home):
        tokens = _read(path)
    return [_public(entry) for entry in tokens]


def revoke_token(home: Path | str, name: str) -> bool:
    """Remove the named active token; False when no such token is active."""

    token_name = str(name).strip()
    if not token_name:
        return False
    path = tokens_path(home)
    with _lock_for(home):
        tokens = _read(path)
        remaining = [
            entry for entry in tokens if entry["name"] != token_name
        ]
        if len(remaining) == len(tokens):
            return False
        _write(path, remaining)
        return True


def authenticate_token(home: Path | str, secret: str) -> dict[str, Any] | None:
    """Authenticate one offered secret and record its last use, or None."""

    offered = str(secret or "")
    if not offered:
        return None
    path = tokens_path(home)
    with _lock_for(home):
        try:
            tokens = _read(path)
        except AccessTokenError:
            return None
        matched: dict[str, Any] | None = None
        for entry in tokens:
            candidate = _digest(str(entry["salt"]), offered)
            try:
                if hmac.compare_digest(candidate, str(entry["secret_hash"])):
                    matched = entry
            except Exception:  # noqa: BLE001 - a comparison never fails a request
                continue
        if matched is None:
            return None
        matched["last_used_at"] = _now()
        try:
            _write(path, tokens)
        except AccessTokenError:
            # The token still authenticates; a failed last-use write is not a
            # reason to serve nothing while the store is unreadable on disk.
            pass
        return _public(matched)
