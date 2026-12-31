"""The versioned daemon API contract for client operations.

Every client operation is sent to the daemon as one structured request and
answered with one structured result. This module owns the contract: the
compatibility version, the operations and their parameters, the validation of
an incoming request, the structured result and error frames and the mapping
between a structured request and the engine's client command invocation.

The contract is documented in ``docs/daemon-api.md``. The daemon's own
life-cycle operations — start, stop and status — control the daemon and never
pass through this contract.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping, Sequence

# The compatibility version of the contract this engine speaks.
API_VERSION = 1
SUPPORTED_VERSIONS = (API_VERSION,)

# Stable error codes of a failed daemon outcome.
VERSION_MISMATCH = "version_mismatch"
MALFORMED_REQUEST = "malformed_request"
UNSUPPORTED_OPERATION = "unsupported_operation"
INVALID_PARAMS = "invalid_params"
OPERATION_FAILED = "operation_failed"
INTERNAL_ERROR = "internal_error"
# The request is valid but not allowed from where it arrived.
FORBIDDEN = "forbidden"
# The request ended because a client interrupted it; its own result carries the
# interrupted outcome and the part of the answer already delivered.
INTERRUPTED = "interrupted"

# The runtime settings operations of the contract.
SETTINGS_OPERATIONS = frozenset(
    {
        "settings-list",
        "settings-get",
        "settings-set",
        "settings-unset",
        "settings-state",
    }
)

# The base client operations the contract serves.
CLIENT_OPERATIONS = (
    frozenset(
        {
            "say",
            "projects",
            "session",
            "use",
            "history",
            "tasks",
            "active",
            "project-for",
            "questions",
            "answer",
            "interrupt",
            "status",
            "task",
            "plan",
            "pause",
            "resume",
        }
    )
    | SETTINGS_OPERATIONS
)

# The engine command passthrough the command surface uses for operations that
# are not base client operations.
COMMAND_OPERATION = "command"

# The operation that opens the live work-event stream.
STREAM_OPERATION = "subscribe"

OPERATIONS = CLIENT_OPERATIONS | {COMMAND_OPERATION, STREAM_OPERATION}

# Every parameter of every operation and its JSON type.
_PARAMS: dict[str, dict[str, str]] = {
    "say": {
        "text": "str",
        "project": "str",
        "session": "str",
        "actor": "str",
    },
    "projects": {"session": "str"},
    "session": {"project": "str", "session": "str", "release": "bool"},
    "use": {"project": "str", "session": "str"},
    "history": {"session": "str", "limit": "int"},
    "tasks": {"project": "str", "session": "str"},
    "active": {"session": "str"},
    "project-for": {"folder": "str", "session": "str"},
    "questions": {"project": "str", "session": "str"},
    "answer": {
        "project": "str",
        "session": "str",
        "question_id": "str",
        "options": "str_list",
        "text": "str",
        "decline": "bool",
        "actor": "str",
    },
    "interrupt": {
        "request_id": "str",
        "project": "str",
        "session": "str",
    },
    "status": {"project": "str", "session": "str"},
    "task": {
        "project": "str",
        "session": "str",
        "action": "str",
        "task_id": "str",
        "actor": "str",
        "notes": "str",
        "title": "str",
        "requirements": "str_list",
        "acceptance": "str_list",
        "constraints": "str_list",
        "repo": "str",
        "test_command": "str",
    },
    "plan": {
        "project": "str",
        "session": "str",
        "goal": "str",
        "status": "bool",
        "max_tasks": "int",
        "release_class": "str",
        "dry_run": "bool",
    },
    "pause": {"session": "str"},
    "resume": {"project": "str", "session": "str"},
    "settings-list": {"project": "str", "session": "str"},
    "settings-get": {
        "key": "str",
        "project": "str",
        "session": "str",
    },
    "settings-set": {
        "key": "str",
        "value": "str",
        "project": "str",
        "session": "str",
    },
    "settings-unset": {
        "key": "str",
        "project": "str",
        "session": "str",
    },
    "settings-state": {"project": "str", "session": "str"},
    COMMAND_OPERATION: {"argv": "str_list"},
    STREAM_OPERATION: {"project": "str"},
}

_KIND_NAMES = {
    "str": "a string",
    "bool": "a boolean",
    "int": "an integer",
    "str_list": "a list of strings",
}

_CONTEXT_KEYS = frozenset({"cwd", "env", "surface", "stdin"})
_STDIN_KEYS = frozenset({"present", "isatty", "answerable"})


class ApiError(Exception):
    """A request the daemon rejects with a structured error outcome."""

    def __init__(self, code: str, message: str, **details: Any) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details


def _version_mismatch_message(version: Any) -> str:
    supported = ", ".join(str(item) for item in SUPPORTED_VERSIONS)
    if version is None:
        return (
            "daemon API version mismatch: the request names no daemon API "
            f"version; this daemon supports version(s) {supported}"
        )
    return (
        "daemon API version mismatch: the request names daemon API version "
        f"{version!r} but this daemon supports version(s) {supported}"
    )


def _check_params(operation: str, params: Mapping[str, Any]) -> None:
    schema = _PARAMS[operation]
    for name, value in params.items():
        kind = schema.get(name)
        if kind is None:
            raise ApiError(
                INVALID_PARAMS,
                f"operation '{operation}' has no parameter '{name}'",
            )
        if kind == "str":
            valid = isinstance(value, str)
        elif kind == "bool":
            valid = isinstance(value, bool)
        elif kind == "int":
            valid = isinstance(value, int) and not isinstance(value, bool)
        else:
            valid = isinstance(value, list) and all(
                isinstance(item, str) for item in value
            )
        if not valid:
            raise ApiError(
                INVALID_PARAMS,
                f"parameter '{name}' of operation '{operation}' must be "
                f"{_KIND_NAMES[kind]}",
            )


def _check_context(context: Any) -> dict[str, Any]:
    if context is None:
        context = {}
    if not isinstance(context, dict):
        raise ApiError(INVALID_PARAMS, "context must be an object")
    for key in context:
        if key not in _CONTEXT_KEYS:
            raise ApiError(INVALID_PARAMS, f"unknown context field '{key}'")
    cwd = context.get("cwd", "")
    if not isinstance(cwd, str):
        raise ApiError(INVALID_PARAMS, "context.cwd must be a string")
    environment = context.get("env")
    if environment is not None:
        if not isinstance(environment, dict) or not all(
            isinstance(name, str) and isinstance(value, str)
            for name, value in environment.items()
        ):
            raise ApiError(
                INVALID_PARAMS,
                "context.env must map names to strings",
            )
    surface = context.get("surface", "json")
    if surface not in {"json", "text"}:
        raise ApiError(
            INVALID_PARAMS,
            "context.surface must be 'json' or 'text'",
        )
    stdin = context.get("stdin")
    if stdin is None:
        stdin = {}
    if not isinstance(stdin, dict):
        raise ApiError(INVALID_PARAMS, "context.stdin must be an object")
    for key in stdin:
        if key not in _STDIN_KEYS:
            raise ApiError(
                INVALID_PARAMS,
                f"unknown context.stdin field '{key}'",
            )
    for key in _STDIN_KEYS:
        if key in stdin and not isinstance(stdin[key], bool):
            raise ApiError(
                INVALID_PARAMS,
                f"context.stdin.{key} must be a boolean",
            )
    return {
        "cwd": cwd,
        "env": dict(environment) if environment is not None else None,
        "surface": surface,
        "stdin": {
            "present": bool(stdin.get("present", False)),
            "isatty": bool(stdin.get("isatty", False)),
            "answerable": bool(stdin.get("answerable", True)),
        },
    }


def _is_supported_version(version: Any) -> bool:
    return (
        isinstance(version, int)
        and not isinstance(version, bool)
        and version in SUPPORTED_VERSIONS
    )


def validate_version(version: Any) -> None:
    """Reject a contract version this daemon does not support."""

    if not _is_supported_version(version):
        raise ApiError(
            VERSION_MISMATCH,
            _version_mismatch_message(version),
            client_version=version,
            supported_versions=list(SUPPORTED_VERSIONS),
        )


def validate_request(raw: Any) -> dict[str, Any]:
    """Return the normalized request, or raise :class:`ApiError`."""

    if not isinstance(raw, dict):
        raise ApiError(MALFORMED_REQUEST, "a request must be one JSON object")
    version = raw.get("api_version")
    validate_version(version)
    if raw.get("type") != "request":
        raise ApiError(MALFORMED_REQUEST, "the frame type must be 'request'")
    operation = raw.get("operation")
    if not isinstance(operation, str) or not operation:
        raise ApiError(MALFORMED_REQUEST, "the request names no operation")
    if operation not in OPERATIONS:
        raise ApiError(
            UNSUPPORTED_OPERATION,
            f"the daemon does not support the operation '{operation}'",
            supported_operations=sorted(OPERATIONS),
        )
    params = raw.get("params")
    if params is None:
        params = {}
    if not isinstance(params, dict):
        raise ApiError(MALFORMED_REQUEST, "params must be an object")
    _check_params(operation, params)
    request_id = raw.get("request_id")
    if request_id is None:
        request_id = ""
    elif not isinstance(request_id, str) or not request_id.strip():
        raise ApiError(
            INVALID_PARAMS, "request_id must be a non-empty string"
        )
    else:
        request_id = request_id.strip()
    context = _check_context(raw.get("context"))
    return {
        "api_version": API_VERSION,
        "type": "request",
        "operation": operation,
        "params": dict(params),
        "request_id": request_id,
        "context": context,
    }


def result_frame(
    operation: str,
    *,
    ok: bool,
    exit_code: int,
    result: Mapping[str, Any] | None = None,
    error: Mapping[str, Any] | None = None,
    request_id: str = "",
) -> dict[str, Any]:
    """Build the terminal frame of one operation."""

    frame: dict[str, Any] = {
        "api_version": API_VERSION,
        "type": "result",
        "operation": operation,
        "ok": bool(ok),
        "exit_code": int(exit_code),
    }
    if request_id:
        frame["request_id"] = str(request_id)
    if result is not None:
        frame["result"] = dict(result)
    if error is not None:
        frame["error"] = dict(error)
    return frame


def subscribed_frame(operation: str, project: str = "") -> dict[str, Any]:
    """Build the acknowledgement frame that opens one event stream."""

    return {
        "api_version": API_VERSION,
        "type": "subscribed",
        "operation": operation,
        "ok": True,
        "project": str(project),
    }


def event_frame(kind: str, **fields: Any) -> dict[str, Any]:
    """Build one event frame of the live work-event stream."""

    frame = {
        "api_version": API_VERSION,
        "type": "event",
        "event": str(kind),
        "project": str(fields.pop("project", "")),
        "release": str(fields.pop("release", "")),
        "task": str(fields.pop("task", "")),
        "stage": str(fields.pop("stage", "")),
    }
    frame.update(fields)
    return frame


def error_frame(
    error: ApiError, operation: str = "", request_id: str = ""
) -> dict[str, Any]:
    """Build the terminal frame of a rejected request."""

    details: dict[str, Any] = {
        "code": error.code,
        "message": error.message,
    }
    details.update(error.details)
    return result_frame(
        operation, ok=False, exit_code=1, error=details, request_id=request_id
    )


def terminal_frame(
    operation: str,
    *,
    result: Mapping[str, Any] | None,
    code: int,
    failure: str = "",
    reason: str = "",
    system_exit: bool = False,
    client_operation: bool = True,
    request_id: str = "",
) -> dict[str, Any]:
    """Build the terminal frame from what the operation produced."""

    if client_operation:
        if result is not None:
            ok = bool(result.get("ok"))
            error = None
            if not ok:
                interrupted = str(result.get("kind") or "") == INTERRUPTED
                error = {
                    "code": INTERRUPTED if interrupted else OPERATION_FAILED,
                    "message": str(result.get("error") or ""),
                }
        elif system_exit:
            ok = False
            error = {
                "code": OPERATION_FAILED,
                "message": failure or "the operation did not complete",
            }
        elif failure:
            ok = False
            error = {"code": INTERNAL_ERROR, "message": failure}
        elif code != 0:
            ok = False
            error = {
                "code": OPERATION_FAILED,
                "message": "the operation did not complete",
            }
        else:
            ok = True
            error = None
        return result_frame(
            operation,
            ok=ok,
            exit_code=code,
            result=result,
            error=error,
            request_id=request_id,
        )
    ok = code == 0 and not failure
    error = None
    if not ok:
        if failure:
            error = {"code": INTERNAL_ERROR, "message": failure}
        else:
            error = {
                "code": OPERATION_FAILED,
                "message": reason or f"the command exited with status {code}",
            }
    return result_frame(
        operation,
        ok=ok,
        exit_code=code,
        result={"kind": "command", "exit_code": code},
        error=error,
        request_id=request_id,
    )


def daemon_version_mismatch(frame: Mapping[str, Any]) -> str:
    """The clear mismatch report for an incompatible daemon reply, or ''."""

    version = frame.get("api_version")
    if _is_supported_version(version):
        return ""
    supported = ", ".join(str(item) for item in SUPPORTED_VERSIONS)
    if version is None:
        return (
            "daemon API version mismatch: the daemon did not name its daemon "
            f"API version; this client speaks version(s) {supported}"
        )
    return (
        "daemon API version mismatch: the daemon speaks daemon API version "
        f"{version!r}; this client speaks version(s) {supported}"
    )


def request_context(
    *,
    cwd: str,
    env: Mapping[str, str],
    surface: str,
    stdin: Mapping[str, bool],
) -> dict[str, Any]:
    """Build the execution context of one client request."""

    return {
        "cwd": str(cwd),
        "env": {str(name): str(value) for name, value in dict(env).items()},
        "surface": str(surface),
        "stdin": {
            "present": bool(stdin.get("present", False)),
            "isatty": bool(stdin.get("isatty", False)),
            "answerable": bool(stdin.get("answerable", True)),
        },
    }


def _text(value: Any) -> str:
    return str(value or "")


def _params_from_arguments(operation: str, args: Any) -> dict[str, Any]:
    """The structured parameters of one parsed client command line."""

    def project() -> str:
        return _text(
            getattr(args, "project_flag", "")
            or getattr(args, "project_id", "")
        )

    params: dict[str, Any] = {}
    session = _text(getattr(args, "session", ""))
    if session:
        params["session"] = session
    if operation == "say":
        text = _text(getattr(args, "text", ""))
        if not text.strip():
            text = " ".join(
                str(item) for item in (getattr(args, "words", None) or [])
            )
        params["text"] = text
        value = project()
        if value:
            params["project"] = value
        params["actor"] = _text(getattr(args, "actor", "") or "local")
    elif operation == "projects":
        pass
    elif operation == "use":
        value = project()
        if value:
            params["project"] = value
    elif operation == "session":
        value = project()
        if value:
            params["project"] = value
        if bool(getattr(args, "release", False)):
            params["release"] = True
    elif operation == "active":
        pass
    elif operation == "project-for":
        params["folder"] = _text(getattr(args, "folder", ""))
    elif operation == "history":
        params["limit"] = int(getattr(args, "limit", 20) or 20)
    elif operation in {"tasks", "questions", "status"}:
        value = project()
        if value:
            params["project"] = value
    elif operation == "answer":
        value = project()
        if value:
            params["project"] = value
        params["question_id"] = _text(getattr(args, "question_id", ""))
        options = [
            str(item) for item in (getattr(args, "option", None) or [])
        ]
        if options:
            params["options"] = options
        text = _text(getattr(args, "text", ""))
        if text:
            params["text"] = text
        if bool(getattr(args, "decline", False)):
            params["decline"] = True
        params["actor"] = _text(getattr(args, "actor", "") or "owner")
    elif operation == "task":
        value = project()
        if value:
            params["project"] = value
        params["action"] = _text(getattr(args, "action", ""))
        for name, attribute in (
            ("task_id", "task_id"),
            ("notes", "notes"),
            ("title", "title"),
            ("repo", "repo"),
            ("test_command", "test_command"),
        ):
            item = _text(getattr(args, attribute, ""))
            if item:
                params[name] = item
        params["actor"] = _text(getattr(args, "actor", "") or "owner")
        for name, attribute in (
            ("requirements", "require"),
            ("acceptance", "accept"),
            ("constraints", "constraint"),
        ):
            items = [
                str(item) for item in (getattr(args, attribute, None) or [])
            ]
            if items:
                params[name] = items
    elif operation == "plan":
        value = project()
        if value:
            params["project"] = value
        if bool(getattr(args, "status", False)):
            params["status"] = True
        goal = _text(getattr(args, "goal", ""))
        if goal:
            params["goal"] = goal
        params["max_tasks"] = int(getattr(args, "max_tasks", 8))
        params["release_class"] = _text(
            getattr(args, "release_class", "") or "minor"
        )
        if bool(getattr(args, "dry_run", False)):
            params["dry_run"] = True
    elif operation == "pause":
        pass
    elif operation == "resume":
        value = project()
        if value:
            params["project"] = value
    return params


def client_operation(argv: Sequence[str]) -> str:
    """The base client operation a command line invokes, or ''."""

    if not argv:
        return ""
    from . import client

    name = str(argv[0])
    if name in client.CLIENT_COMMANDS:
        return name
    if name in client.JSON_COMMANDS and "--json" in argv:
        return name
    return ""


def request_from_argv(
    argv: Sequence[str],
    *,
    cwd: str,
    env: Mapping[str, str],
    surface: str,
    stdin: Mapping[str, bool],
    request_id: str = "",
) -> dict[str, Any]:
    """Build the structured contract request for one command line."""

    arguments = [str(item) for item in argv]
    operation = client_operation(arguments)
    if operation:
        from . import client

        args = client.build_parser().parse_args(arguments)
        params = _params_from_arguments(operation, args)
    else:
        operation = COMMAND_OPERATION
        params = {"argv": arguments}
    frame: dict[str, Any] = {
        "api_version": API_VERSION,
        "type": "request",
        "operation": operation,
        "params": params,
        "context": request_context(
            cwd=cwd, env=env, surface=surface, stdin=stdin
        ),
    }
    if request_id:
        frame["request_id"] = str(request_id)
    return frame


def _forwarded_command_argv(
    argv: list[str], surface: str, home: Path | str
) -> list[str]:
    """Run a forwarded engine command in a form the client can read.

    A command the engine serves in a machine-readable form runs in that form
    when the caller reads JSON, on the daemon's engine home, so the command's
    structured answer envelope reaches the client as its answer; any other
    command line runs unchanged.
    """

    if not argv:
        return argv
    from . import client

    name = argv[0]
    machine_readable = name in client.CLIENT_COMMANDS or (
        name in client.JSON_COMMANDS and name != "daemon"
    )
    if not machine_readable:
        return argv
    result = list(argv)
    if surface == "json" and "--json" not in result:
        result.append("--json")
    if home and "--home" not in result:
        result.extend(["--home", str(home)])
    return result


def argv_for_operation(
    operation: str,
    params: Mapping[str, Any],
    context: Mapping[str, Any],
    home: Path | str,
) -> list[str]:
    """The engine command line that carries out one structured operation."""

    if operation == COMMAND_OPERATION:
        raw = params.get("argv") or []
        return _forwarded_command_argv(
            [str(item) for item in raw],
            str(context.get("surface") or "json"),
            home,
        )

    def flag(name: str, value: Any) -> None:
        argv.extend([name, str(value)])

    argv: list[str] = [operation]
    project = params.get("project")

    if operation == "say":
        flag("--text", params.get("text", ""))
        if project:
            flag("--project", project)
        flag("--actor", params.get("actor", "local"))
    elif operation in {"use"}:
        if project:
            flag("--project", project)
    elif operation == "session":
        if params.get("release"):
            argv.append("--release")
        elif project:
            flag("--project", project)
    elif operation == "project-for":
        argv.append(str(params.get("folder", "")))
    elif operation == "history":
        flag("--limit", int(params.get("limit", 20)))
    elif operation in {"tasks", "questions", "status"}:
        if project:
            flag("--project", project)
    elif operation == "answer":
        if project:
            flag("--project", project)
        flag("--question", params.get("question_id", ""))
        for option in params.get("options") or []:
            flag("--option", option)
        if params.get("text"):
            flag("--text", params["text"])
        if params.get("decline"):
            argv.append("--decline")
        flag("--actor", params.get("actor", "owner"))
    elif operation == "task":
        if project:
            flag("--project", project)
        argv.append(str(params.get("action", "")))
        for name, option_name in (
            ("task_id", "--task"),
            ("actor", "--actor"),
            ("notes", "--notes"),
            ("title", "--title"),
            ("repo", "--repo"),
            ("test_command", "--test-command"),
        ):
            if params.get(name):
                flag(option_name, params[name])
        for name, option_name in (
            ("requirements", "--require"),
            ("acceptance", "--accept"),
            ("constraints", "--constraint"),
        ):
            for item in params.get(name) or []:
                flag(option_name, item)
    elif operation == "plan":
        if project:
            flag("--project", project)
        if params.get("status"):
            argv.append("--status")
        if params.get("goal"):
            flag("--goal", params["goal"])
        flag("--max-tasks", int(params.get("max_tasks", 8)))
        flag("--release-class", params.get("release_class", "minor"))
        if params.get("dry_run"):
            argv.append("--dry-run")
    elif operation == "resume":
        if project:
            flag("--project", project)
    session = params.get("session")
    if session:
        flag("--session", session)
    if context.get("surface", "json") == "json":
        argv.append("--json")
    if home:
        flag("--home", home)
    return argv
