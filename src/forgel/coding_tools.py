"""Native tool definitions for the coding agent.

The model calls these tools directly through the provider's tool-calling
interface. The same action names are understood by the JSON fallback, so a
provider without tool support behaves exactly as before.
"""

from __future__ import annotations

from typing import Any

REASON: dict[str, Any] = {
    "type": "string",
    "description": (
        "One short sentence on why this action follows from the task."
    ),
}


def _function(
    name: str,
    description: str,
    properties: dict[str, Any] | None = None,
    required: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": properties or {},
                "required": required or [],
            },
        },
    }


TOOL_SPECS: list[dict[str, Any]] = [
    _function(
        "list_files",
        "List the files of the repository, or of one directory.",
        {"path": {"type": "string"}, "reason": REASON},
    ),
    _function(
        "read_file",
        (
            "Read a text file. Returns line-numbered text and the file's "
            "sha256 prefix; pass that prefix to edit_file or write_file. "
            "A read returns at most one page of content and no line is cut; "
            "when more exists the result names the next page and offset, "
            "limit and page continue from it."
        ),
        {
            "path": {"type": "string"},
            "offset": {"type": "integer"},
            "limit": {"type": "integer"},
            "page": {"type": "integer"},
            "reason": REASON,
        },
        ["path"],
    ),
    _function(
        "read_files",
        (
            "Read several files in one call. Each item is a path or an "
            "object with path, offset, limit and page."
        ),
        {
            "files": {
                "type": "array",
                "items": {
                    "anyOf": [
                        {"type": "string"},
                        {
                            "type": "object",
                            "properties": {
                                "path": {"type": "string"},
                                "offset": {"type": "integer"},
                                "limit": {"type": "integer"},
                                "page": {"type": "integer"},
                            },
                            "required": ["path"],
                        },
                    ]
                },
            },
            "reason": REASON,
        },
        ["files"],
    ),
    _function(
        "search_files",
        (
            "Search text or a POSIX extended regex in the repository. "
            "Returns matching lines with context; use it before reading."
        ),
        {
            "pattern": {"type": "string"},
            "path": {"type": "string"},
            "glob": {"type": "string"},
            "literal": {"type": "boolean"},
            "context": {"type": "integer"},
            "reason": REASON,
        },
        ["pattern"],
    ),
    _function(
        "recall",
        (
            "Read earlier transcript entries when the recent context is not "
            "enough. A long observation is returned as its first page, its "
            "tail page and a manifest; request any character range of the "
            "recalled text with start and end (1-based, inclusive)."
        ),
        {
            "from": {"type": "integer"},
            "count": {"type": "integer"},
            "start": {"type": "integer"},
            "end": {"type": "integer"},
            "reason": REASON,
        },
    ),
    _function(
        "context_page",
        (
            "Read one page of a long observation of an earlier step. The "
            "manifest of a paged observation names its key and page count; "
            "reading a page does not repeat the action that produced it."
        ),
        {
            "key": {"type": "string"},
            "page": {"type": "integer"},
            "reason": REASON,
        },
        ["key", "page"],
    ),
    _function(
        "edit_file",
        (
            "Replace exact current text in a file. `old` must match the "
            "current file exactly, without line-number prefixes. Pass the "
            "expected_sha256 from read_file. The result returns the new sha."
        ),
        {
            "path": {"type": "string"},
            "old": {"type": "string"},
            "new": {"type": "string"},
            "expected_sha256": {"type": "string"},
            "reason": REASON,
        },
        ["path", "old", "new"],
    ),
    _function(
        "write_file",
        (
            "Create a file, or replace an existing one when expected_sha256 "
            "matches the sha from read_file. The result returns the new sha."
        ),
        {
            "path": {"type": "string"},
            "content": {"type": "string"},
            "expected_sha256": {"type": "string"},
            "reason": REASON,
        },
        ["path", "content"],
    ),
    _function(
        "delete_file",
        "Delete a file from the repository.",
        {"path": {"type": "string"}, "reason": REASON},
        ["path"],
    ),
    _function(
        "run",
        (
            "Run one argv command in the repository (tests, builds). There "
            "is no shell: no pipes, redirection or compound commands."
        ),
        {
            "command": {
                "type": "array",
                "items": {"type": "string"},
            },
            "timeout": {"type": "number"},
            "reason": REASON,
        },
        ["command"],
    ),
    _function(
        "bash",
        (
            "Run a shell command inside the project sandbox. Use it for "
            "pipes, redirection and command chains, for example a test "
            "suite with a tail. It may not write git history: the runtime "
            "owns the commit."
        ),
        {
            "command": {"type": "string"},
            "timeout": {"type": "number"},
            "reason": REASON,
        },
        ["command"],
    ),
    _function(
        "done",
        (
            "Finish the task. List every file this task changed or created. "
            "Do not commit: the runtime selects and commits the change set. "
            "Record removed tests and specification issues here."
        ),
        {
            "summary": {"type": "string"},
            "files": {
                "type": "array",
                "items": {"type": "string"},
            },
            "assumptions": {
                "type": "array",
                "items": {"type": "string"},
            },
            "test_command": {
                "type": "array",
                "items": {"type": "string"},
            },
            "test_removals": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "test": {"type": "string"},
                        "reason": {"type": "string"},
                        "replacement": {"type": "string"},
                    },
                    "required": ["test", "reason"],
                },
            },
            "spec_issues": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "requirement": {"type": "string"},
                        "problem": {"type": "string"},
                        "proposal": {"type": "string"},
                    },
                    "required": ["requirement", "problem"],
                },
            },
            "reason": REASON,
        },
        ["summary"],
    ),
    _function(
        "fail",
        "Report that the task cannot be completed and why.",
        {"reason": {"type": "string"}},
        ["reason"],
    ),
]

TOOL_NAMES = {
    str(tool["function"]["name"]) for tool in TOOL_SPECS
}
