#!/bin/sh
# Forgel engine installer: one action, for the invoking user only.
#
# Modes, inputs and defaults are documented in docs/install.md. Standard output
# carries one plain value and nothing else: the engine version for an install
# and for --resolve, and the outcome line for --uninstall. Progress, advice and
# every failure message go to standard error.

set -eu

MIN_MAJOR=3
MIN_MINOR=11
MARKER='# Installed by the Forgel installer'
MARKER_START='# >>> forgel installer >>>'

MODE=install
ROOT=${FORGEL_INSTALL_ROOT:-${HOME:-}/.local/share/forgel}
BIN=${FORGEL_BIN_DIR:-${HOME:-}/.local/bin}
SOURCE=${FORGEL_SOURCE:-pypi}
REF=${FORGEL_REF:-latest}
PYTHON_INPUT=${FORGEL_PYTHON:-}

STEP=''
STAGE=''
BACKUP=''
PUBLISHED=''
PROFILE=''
SESSION_SHELL=''
SESSION_KIND=''
BLOCK_STATE='absent'
ROOT_CREATED=0
BIN_CREATED=0
PY=''
DAEMON_STOPPED=0
COMMITTED=0
MUTATED=0
LAUNCHER_CHANGED=0
VENV_LINK=''
VENV_SWITCHED=0
PREVIOUS_VENV=''
PREVIOUS_VENV_KIND='absent'

HELPER=$(cat <<'PYTHON'
"""The installer's parsing and probing, kept in one program.

``install.sh`` invokes it with a subcommand and never by a user directly.
Every failure raises :class:`Failure`, which writes a cause and the next action
to standard error and exits non-zero, so standard output stays the only place a
caller reads a value from.
"""

from __future__ import annotations

import email.parser
import hashlib
import json
import os
import pwd
import re
import shlex
import shutil
import signal
import socket
import sqlite3
import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import NoReturn

CHANNEL = "https://pypi.org/pypi/forgel/json"
CHANNELS = {"", "pypi", "channel", "official"}
DISTRIBUTION = "forgel"
VERSION = re.compile(
    r"^v?(\d+\.\d+\.\d+(?:-(?:alpha|beta|rc)\.?\d+|(?:a|b|rc)\d+)?"
    r"(?:\+[0-9A-Za-z.-]+)?)$"
)
PRERELEASE = re.compile(
    r"^(?P<base>\d+\.\d+\.\d+)"
    r"(?:-(?P<kind>alpha|beta|rc)\.?(?P<number>\d+)"
    r"|(?P<pep>a|b|rc)(?P<pep_number>\d+))?$"
)
STAGES = {"alpha": 0, "a": 0, "beta": 1, "b": 1, "rc": 2}
FINAL_STAGE = 3
LATEST = {"", "latest", "latest-stable", "stable"}
START = "# >>> forgel installer >>>"
END = "# <<< forgel installer <<<"
LAUNCHER_MARK = "# Installed by the Forgel installer"

# The shells whose start-up settings this installer knows how to write, and its
# own runner, which is never the shell a user's terminal starts.
SESSION_SHELLS = {"bash", "zsh", "sh", "dash", "ksh", "ash", "mksh"}
SESSION_RUNNERS = {"sh", "dash"}

# How long a newly started terminal session may take to answer the check, and
# how long its remaining output is drained after it is stopped. A session that
# does not answer within the limit fails the check; the limit never passes it.
SESSION_LIMIT = 30
SESSION_DRAIN = 5

# The daemon lock's heartbeat window matches the engine's own stale window.
DAEMON_STALE = 1_200.0
DAEMON_STOP_LIMIT = 10.0
DAEMON_START_LIMIT = 60.0

# The engine's runtime extras: its repository-hosting integration and its
# token and cost accounting. Every installation puts them in its own
# dependency environment.
RUNTIME_EXTRAS = ("github", "tokens")
ENVIRONMENT_TIMEOUT = 600
DEPENDENCY_TIMEOUT = 1800

# The optional-dependency marker carried by published wheel metadata.
EXTRA_CLAUSE = re.compile(
    "extra\\s*==\\s*(?P<quote>[\x27\"])(?P<name>[^\x27\"]+)(?P=quote)"
)

PYTHON_LAUNCHER = '''"""Start the installed engine from its own tree."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for candidate in (os.path.join(HERE, "src"), HERE):
    if os.path.isdir(os.path.join(candidate, "forgel")):
        sys.path.insert(0, candidate)
        break

from forgel.entry import main

raise SystemExit(main(sys.argv[1:]))
'''


class Failure(Exception):
    """A step that cannot be completed, with the action that follows it."""

    def __init__(self, cause: str, next_action: str) -> None:
        super().__init__(cause)
        self.cause = cause
        self.next_action = next_action


def fail(cause: str, next_action: str) -> NoReturn:
    raise Failure(cause, next_action)


def comparable(raw: object) -> str:
    """The version carried by ``raw``, or empty.

    A release may be an internal pre-release (``X.Y.Z-alpha.N`` and the other
    forms); a pre-release sorts below the final version with the same
    components.
    """

    if not isinstance(raw, str):
        return ""
    match = VERSION.match(raw.strip())
    return match.group(1) if match else ""


def ordering(version: str) -> tuple[int, int, int, int, int]:
    text = version.strip()
    if text[:1] in ("v", "V"):
        text = text[1:]
    text = text.split("+", 1)[0]
    match = PRERELEASE.match(text)
    if match is None:
        return (0, 0, 0, FINAL_STAGE, 0)
    major, minor, patch = (
        int(part) for part in match.group("base").split(".")
    )
    kind = match.group("kind") or match.group("pep")
    if kind is None:
        return (major, minor, patch, FINAL_STAGE, 0)
    number = int(match.group("number") or match.group("pep_number"))
    return (major, minor, patch, STAGES[kind], number)


def reported_version(text: str) -> str:
    """The engine version the engine's own report carries, or empty."""

    version = ""
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and data.get("ok"):
            found = comparable(data.get("version"))
            if found:
                version = found
    return version


def resolve(source: str, reference: str) -> str:
    """The version the target source and reference would install."""

    text = source.strip()
    if text.lower() in CHANNELS:
        text = CHANNEL
    tree = Path(text).expanduser()
    if tree.is_dir():
        return resolve_tree(tree, reference)
    if text.startswith(("http://", "https://")):
        return resolve_channel(text, reference)
    fail(
        f"the target source '{source}' is neither a directory nor a channel address",
        "set FORGEL_SOURCE to the engine source tree or to the official channel "
        "(pypi), then run the installer again",
    )


def resolve_tree(root: Path, reference: str) -> str:
    declaration = root / "pyproject.toml"
    if not declaration.is_file():
        fail(
            f"the target source '{root}' carries no version information",
            "point FORGEL_SOURCE at an engine source tree, or leave it unset to "
            "use the official channel",
        )
    if not (root / "src" / "forgel" / "__init__.py").is_file():
        fail(
            f"the target source '{root}' is not an engine source tree",
            "point FORGEL_SOURCE at the engine repository root, or leave it "
            "unset to use the official channel",
        )
    try:
        data = tomllib.loads(declaration.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        fail(
            f"the version declaration in '{declaration}' cannot be read: {exc}",
            "check that the file is readable and is a valid pyproject.toml, then "
            "run the installer again",
        )
    project = data.get("project")
    declared = project.get("version") if isinstance(project, dict) else None
    version = comparable(declared)
    if not version:
        fail(
            f"the target source '{root}' carries no comparable version",
            "declare the engine version in pyproject.toml, or leave FORGEL_SOURCE "
            "unset to use the official channel",
        )
    return choose(version, reference, f"the target source '{root}'")


def choose(available: str, reference: str, what: str) -> str:
    wanted = reference.strip()
    if wanted.lower() in LATEST:
        return available
    version = comparable(wanted)
    if not version:
        fail(
            f"the target reference '{reference}' is not a release version",
            "pass FORGEL_REF=latest or a version such as 0.1.0, then run the "
            "installer again",
        )
    if version != available:
        fail(
            f"{what} provides version {available}, not {version}",
            f"pass FORGEL_REF=latest or FORGEL_REF={available}, then run the "
            "installer again",
        )
    return version


def resolve_channel(url: str, reference: str) -> str:
    data = fetch(url)
    known: list[str] = []
    releases = data.get("releases")
    if isinstance(releases, dict):
        for name in releases:
            version = comparable(name)
            if version:
                known.append(version)
    info = data.get("info")
    latest = comparable(info.get("version")) if isinstance(info, dict) else ""
    if latest and latest not in known:
        known.append(latest)
    if not known:
        fail(
            f"the target source '{url}' carries no release version",
            "check FORGEL_SOURCE and FORGEL_REF, or leave FORGEL_SOURCE unset to "
            "use the official channel",
        )
    ordered = sorted(set(known), key=ordering)
    wanted = reference.strip()
    if wanted.lower() in LATEST:
        return ordered[-1]
    version = comparable(wanted)
    if not version:
        fail(
            f"the target reference '{reference}' is not a release version",
            "pass FORGEL_REF=latest or a version such as 0.1.0, then run the "
            "installer again",
        )
    if version not in ordered:
        fail(
            f"the target source '{url}' has no release {version}",
            f"pass FORGEL_REF=latest or one of {', '.join(ordered[-3:])}, then "
            "run the installer again",
        )
    return version


def fetch(url: str) -> dict[str, object]:
    """The channel's release document, as the channel itself serves it."""

    request = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": "forgel-installer"}
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = response.read()
    except (urllib.error.URLError, OSError, ValueError) as exc:
        fail(
            f"the target source '{url}' cannot be reached: {exc}",
            "check the network connection and the source address, then run the "
            "installer again",
        )
    try:
        data = json.loads(payload)
    except json.JSONDecodeError as exc:
        fail(
            f"the target source '{url}' did not answer with release information: {exc}",
            "check the source address, then run the installer again",
        )
    if not isinstance(data, dict):
        fail(
            f"the target source '{url}' did not answer with release information",
            "check the source address, then run the installer again",
        )
    return data


def stage(source: str, version: str, destination: str) -> None:
    """Prepare the engine tree in ``destination`` without touching a live one."""

    text = source.strip()
    if text.lower() in CHANNELS:
        text = CHANNEL
    target = Path(destination)
    target.mkdir(parents=True, exist_ok=True)
    tree = Path(text).expanduser()
    if tree.is_dir():
        copy_tree(tree, target)
    elif text.startswith(("http://", "https://")):
        unpack_wheel(text, version, target)
    else:
        fail(
            f"the target source '{source}' is neither a directory nor a channel address",
            "set FORGEL_SOURCE to the engine source tree or to the official "
            "channel (pypi), then run the installer again",
        )
    (target / "forgel-launcher.py").write_text(PYTHON_LAUNCHER, encoding="utf-8")


def copy_tree(root: Path, target: Path) -> None:
    for name in ("src", "registry", "jurisdiction"):
        source = root / name
        if source.is_dir():
            try:
                shutil.copytree(source, target / name, dirs_exist_ok=True)
            except OSError as exc:
                fail(
                    f"the target source '{root}' cannot be copied: {exc}",
                    "check that you can read the source tree and write to "
                    "FORGEL_INSTALL_ROOT, then run the installer again",
                )
    try:
        shutil.copy2(root / "pyproject.toml", target / "pyproject.toml")
    except OSError as exc:
        fail(
            f"the version declaration of '{root}' cannot be copied: {exc}",
            "check that the source tree is readable, then run the installer again",
        )


def unpack_wheel(url: str, version: str, target: Path) -> None:
    data = fetch(url)
    entries: object = None
    releases = data.get("releases")
    if isinstance(releases, dict):
        entries = releases.get(version)
    if not entries:
        info = data.get("info")
        if isinstance(info, dict) and comparable(info.get("version")) == version:
            entries = data.get("urls")
    wheels = [
        entry
        for entry in (entries if isinstance(entries, list) else [])
        if isinstance(entry, dict)
        and str(entry.get("filename", "")).startswith(f"{DISTRIBUTION}-{version}-")
        and str(entry.get("filename", "")).endswith(".whl")
    ]
    if not wheels:
        fail(
            f"the target source provides no installable wheel for version {version}",
            "publish a wheel for that release, or install from an engine source "
            "tree with FORGEL_SOURCE",
        )
    wheel = wheels[0]
    filename = str(wheel.get("filename"))
    package = target.parent / f".{filename}"
    digests = wheel.get("digests")
    expected = digests.get("sha256") if isinstance(digests, dict) else None
    request = urllib.request.Request(
        str(wheel.get("url")), headers={"User-Agent": "forgel-installer"}
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            package.write_bytes(response.read())
    except (urllib.error.URLError, OSError, ValueError) as exc:
        package.unlink(missing_ok=True)
        fail(
            f"the wheel for version {version} cannot be downloaded: {exc}",
            "check the network connection, then run the installer again",
        )
    if isinstance(expected, str) and expected:
        actual = hashlib.sha256(package.read_bytes()).hexdigest()
        if actual != expected:
            package.unlink(missing_ok=True)
            fail(
                f"the wheel for version {version} does not match its published checksum",
                "run the installer again; if it repeats, report the target",
            )
    try:
        with zipfile.ZipFile(package) as archive:
            for member in archive.infolist():
                path = Path(member.filename)
                if path.is_absolute() or ".." in path.parts:
                    fail(
                        f"the wheel for version {version} contains an unsafe path",
                        "report the target release",
                    )
                archive.extract(member, target)
    except zipfile.BadZipFile as exc:
        fail(
            f"the wheel for version {version} cannot be read: {exc}",
            "run the installer again; if it repeats, report the target",
        )
    finally:
        package.unlink(missing_ok=True)
    if not (target / "forgel" / "__init__.py").is_file():
        fail(
            f"the wheel for version {version} does not carry the engine",
            "report the target release",
        )


def last_line(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[-1] if lines else ""


def normalize_extra(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name.strip().lower())


def select_requirements(requirements: list[str], extras: set[str]) -> list[str]:
    """The requirements usable without an extra, plus those of ``extras``."""

    chosen: list[str] = []
    for raw in requirements:
        text = raw.strip()
        if not text:
            continue
        requirement, separator, marker = text.partition(";")
        if not separator:
            chosen.append(text)
            continue
        clauses = list(EXTRA_CLAUSE.finditer(marker))
        if not clauses:
            chosen.append(text)
            continue
        names = {normalize_extra(match.group("name")) for match in clauses}
        if names.isdisjoint(extras):
            continue
        cleaned = marker
        for match in reversed(clauses):
            cleaned = cleaned[: match.start()] + cleaned[match.end() :]
        for _ in range(3):
            cleaned = re.sub(r"\(\s*\)", "", cleaned)
            cleaned = re.sub(r"\(\s*(?:and|or)\s+", "(", cleaned)
            cleaned = re.sub(r"\s+(?:and|or)\s*\)", ")", cleaned)
            cleaned = re.sub(r"\s+(?:and|or)\s+(?=(?:and|or)\b)", " ", cleaned)
            cleaned = re.sub(r"^\s*(?:and|or)\s+", "", cleaned)
            cleaned = re.sub(r"\s+(?:and|or)\s*$", "", cleaned)
        cleaned = cleaned.strip().strip("()").strip()
        if cleaned:
            chosen.append(f"{requirement.strip()}; {cleaned}")
        else:
            chosen.append(requirement.strip())
    return chosen


def runtime_requirements(tree: Path) -> list[str]:
    """The engine's runtime dependency list, as its own declaration carries it."""

    declaration = tree / "pyproject.toml"
    if declaration.is_file():
        try:
            data = tomllib.loads(declaration.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            fail(
                f"the runtime dependencies of the prepared engine cannot be read: {exc}",
                "check the target source, then run the installer again",
            )
        project = data.get("project")
        if not isinstance(project, dict):
            return []
        requirements: list[str] = []
        direct = project.get("dependencies")
        if isinstance(direct, list):
            requirements.extend(str(item) for item in direct)
        optional = project.get("optional-dependencies")
        if isinstance(optional, dict):
            for extra in RUNTIME_EXTRAS:
                values = optional.get(extra)
                if isinstance(values, list):
                    requirements.extend(str(item) for item in values)
        return requirements
    metadata = sorted(tree.glob("*.dist-info/METADATA"))
    if not metadata:
        return []
    try:
        message = email.parser.Parser().parsestr(
            metadata[0].read_text(encoding="utf-8"),
            headersonly=True,
        )
    except (OSError, UnicodeDecodeError) as exc:
        fail(
            f"the runtime dependencies of the prepared engine cannot be read: {exc}",
            "check the target release, then run the installer again",
        )
    declared = {
        normalize_extra(str(value))
        for value in (message.get_all("Provides-Extra") or [])
    }
    extras = {normalize_extra(name) for name in RUNTIME_EXTRAS}
    if declared:
        extras &= declared
    requires = [
        str(value) for value in (message.get_all("Requires-Dist") or [])
    ]
    return select_requirements(requires, extras)


def environment(tree: str, python: str) -> None:
    """Create the installation's own dependency environment inside ``tree``."""

    target = Path(tree) / "venv"
    try:
        completed = subprocess.run(
            [python, "-m", "venv", "--copies", str(target)],
            capture_output=True,
            text=True,
            timeout=ENVIRONMENT_TIMEOUT,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        fail(
            "the dependency environment for this installation could not be "
            f"prepared: {exc}",
            "check that the runtime interpreter works and that "
            "FORGEL_INSTALL_ROOT is writable, then run the installer again",
        )
    if completed.returncode != 0 or not (target / "bin" / "python").is_file():
        detail = (
            last_line(completed.stderr or completed.stdout)
            or "the environment was not created"
        )
        fail(
            "the dependency environment for this installation could not be "
            f"prepared: {detail}",
            "check that the chosen interpreter can create a virtual "
            "environment, then run the installer again",
        )
    requirements = runtime_requirements(Path(tree))
    if not requirements:
        return
    interpreter = str(target / "bin" / "python")
    try:
        installed = subprocess.run(
            [
                interpreter,
                "-m",
                "pip",
                "install",
                "--disable-pip-version-check",
                "--no-input",
                "--no-cache-dir",
                "--quiet",
                *requirements,
            ],
            capture_output=True,
            text=True,
            timeout=DEPENDENCY_TIMEOUT,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        fail(
            "the runtime dependencies could not be installed into the "
            f"dependency environment: {exc}",
            "check the network connection and the configured package index, "
            "then run the installer again",
        )
    if installed.returncode != 0:
        detail = (
            last_line(installed.stderr or installed.stdout)
            or "the package index did not provide them"
        )
        fail(
            "the runtime dependencies could not be installed into the "
            f"dependency environment: {detail}",
            "check the network connection and the configured package index, "
            "then run the installer again",
        )


def env_link(root: str, target: str) -> None:
    """Point the installation's dependency environment at ``target``."""

    root_path = Path(root)
    link = root_path / "venv"
    temporary = root_path / f".venv.link.{os.getpid()}"
    try:
        temporary.unlink(missing_ok=True)
        temporary.symlink_to(target)
        os.replace(temporary, link)
    except OSError as exc:
        temporary.unlink(missing_ok=True)
        fail(
            f"the dependency environment cannot be made active at '{link}': {exc}",
            "check that you own the install location, then run the installer again",
        )


def sh_launcher(path: str, python: str, engine: str) -> None:
    text = (
        "#!/bin/sh\n"
        f"{LAUNCHER_MARK}. Removed by: sh install.sh --uninstall\n"
        f'exec "{python}" "{engine}" "$@"\n'
    )
    target = Path(path)
    target.write_text(text, encoding="utf-8")
    target.chmod(0o755)


def check(tree: str, python: str, version: str) -> None:
    engine = Path(tree) / "forgel-launcher.py"
    expected_prefix = Path(tree) / "venv"
    try:
        probe = subprocess.run(
            [python, "-c", "import sys; print(sys.prefix)"],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        fail(
            f"the prepared dependency environment cannot be started: {exc}",
            "check that the runtime interpreter works, then run the installer again",
        )
    try:
        prefix = Path(probe.stdout.strip()).resolve()
    except OSError:
        prefix = Path(probe.stdout.strip())
    if (
        probe.returncode != 0
        or not probe.stdout.strip()
        or prefix != expected_prefix.resolve()
    ):
        fail(
            "the prepared engine does not start from the dependency "
            "environment created for this installation: it reported "
            f"'{probe.stdout.strip() or last_line(probe.stderr) or 'no runtime'}'"
            f" instead of '{expected_prefix}'",
            "run the installer again; if it repeats, report the runtime "
            "interpreter chosen for the installation",
        )
    try:
        completed = subprocess.run(
            [python, str(engine), "version", "--json"],
            capture_output=True,
            text=True,
            timeout=180,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        fail(
            f"the prepared engine cannot be started: {exc}",
            "check that the runtime interpreter works, then run the installer again",
        )
    reported = reported_version(completed.stdout)
    if completed.returncode != 0 or reported != version:
        detail = (completed.stderr or completed.stdout).strip().splitlines()
        hint = detail[-1] if detail else "no output"
        fail(
            f"the prepared engine reports {reported or 'no version'} instead of "
            f"{version}: {hint}",
            "run the installer again; if it repeats, report the target and the "
            "output of the engine's version command",
        )


def block_for(bin_dir: str, profile_path: str) -> str:
    return (
        f"{START}\n"
        "# Added by the Forgel installer; removed by: sh install.sh --uninstall\n"
        'case ":$PATH:" in\n'
        f'  *":{bin_dir}:"*) ;;\n'
        f'  *) PATH="{bin_dir}:$PATH" ;;\n'
        "esac\n"
        "export PATH\n"
        f"forgel_installer_startup={shlex.quote(profile_path)}\n"
        f"{END}\n"
    )


def strip_blocks(text: str, target: Path) -> str:
    kept: list[str] = []
    inside = False
    stray = False
    found = False
    for line in text.splitlines(keepends=True):
        marker = line.strip()
        if marker == START:
            if inside:
                stray = True
            inside = True
            found = True
            continue
        if marker == END:
            if inside:
                inside = False
            else:
                stray = True
            continue
        if not inside:
            kept.append(line)
    if inside or stray:
        fail(
            f"the installer's block in '{target}' is incomplete or out of order",
            f"open '{target}' and delete the lines from '{START}' to '{END}' by "
            "hand, then run the installer again",
        )
    return "".join(kept)


def profile(path: str, bin_dir: str, mode: str) -> None:
    """Add, replace or take back the installer's start-up contribution."""

    target = Path(path)
    text = ""
    if target.is_dir():
        fail(
            f"the start-up file '{target}' is a directory, so the installer cannot edit it",
            "move that directory aside and create the file, or add the PATH line "
            "by hand and stop using the installer's start-up contribution",
        )
    if target.exists():
        try:
            text = target.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            fail(
                f"the start-up file '{target}' cannot be read: {exc}",
                f"check that you own '{target}', then run the installer again",
            )
    had_block = any(line.strip() == START for line in text.splitlines())
    cleaned = strip_blocks(text, target)
    if mode == "remove":
        if cleaned == text:
            print("absent")
            return
        write_profile(target, cleaned)
        print("removed")
        return
    updated = block_for(bin_dir, str(target)) + cleaned
    if updated == text:
        print("unchanged")
        return
    write_profile(target, updated)
    print("kept" if had_block else "added")


def write_profile(target: Path, text: str) -> None:
    try:
        if not text.strip() and target.exists():
            target.unlink()
            return
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError as exc:
        fail(
            f"the start-up file '{target}' cannot be written: {exc}",
            f"check that you own '{target}' and that its directory is writable, "
            "then run the installer again",
        )


def shell_name(value: str) -> str:
    return Path(value.strip()).name.lstrip("-")


def process_field(pid: str, field: str) -> str:
    """One ``ps`` field of a process, and nothing when it cannot be read."""

    try:
        completed = subprocess.run(
            ["ps", "-o", f"{field}=", "-p", pid],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    lines = completed.stdout.strip().splitlines()
    return lines[0].strip() if lines else ""


def invoking_shell() -> str:
    """The shell that started this install, read from the process tree."""

    pid = str(os.getppid())
    for _ in range(16):
        command = process_field(pid, "comm")
        name = shell_name(command)
        if name in SESSION_SHELLS and name not in SESSION_RUNNERS:
            resolved = command if "/" in command else shutil.which(command)
            if resolved:
                return resolved
        parent = process_field(pid, "ppid")
        if not parent or parent == pid or parent == "0":
            return ""
        pid = parent
    return ""


def session_shell() -> str:
    """The shell a new terminal session of this user runs.

    A setting that may be unset cannot decide it: when the environment names no
    shell this installer knows, the invoking process tree and then the account's
    own login shell are asked. A shell whose start-up settings are unknown is
    never guessed at, because a session of it would decide nothing.
    """

    configured = os.environ.get("SHELL", "").strip()
    if configured:
        if shell_name(configured) in SESSION_SHELLS:
            return configured
        fail(
            "the installer cannot tell which start-up setting a new terminal "
            f"session reads: SHELL names '{configured}', a shell whose settings "
            "it does not know, so it will not judge whether the engine is "
            "reachable",
            "start the installer from the terminal whose sessions should run "
            "'forgel', or set SHELL to that shell, then run the installer again",
        )
    found = invoking_shell()
    if shell_name(found) in SESSION_SHELLS:
        return found
    try:
        account = pwd.getpwuid(os.getuid()).pw_shell
    except (KeyError, OSError):
        account = ""
    if shell_name(account) in SESSION_SHELLS:
        return account
    fail(
        "the installer cannot tell which terminal shell a new session starts, "
        "so it will not judge whether the engine is reachable",
        "start the installer from the terminal whose sessions should run "
        "'forgel', or set SHELL to that shell, then run the installer again",
    )


def session_layout(shell: str, home: Path) -> tuple[str, Path]:
    """The kind of session the shell starts and the setting that kind reads.

    The pair is chosen together, so the session the check starts always reads
    the start-up setting the installation wrote.
    """

    name = shell_name(shell)
    login = "login" if sys.platform.startswith("darwin") else "plain"
    if name == "zsh":
        return login, home / ".zshrc"
    if name == "bash":
        if login == "login":
            for candidate in (".bash_profile", ".bash_login", ".profile"):
                path = home / candidate
                if path.is_file():
                    return login, path
            return login, home / ".bash_profile"
        return login, home / ".bashrc"
    return "login", home / ".profile"


def startup(home: str) -> None:
    """Report the shell, the session kind and the start-up setting they use."""

    shell = session_shell()
    if not shell.strip().startswith("/"):
        resolved = shutil.which(shell)
        if not resolved:
            fail(
                f"the terminal shell '{shell}' cannot be found on PATH, so the "
                "installer cannot start a session of it and will not judge "
                "whether the engine is reachable",
                "start the installer from the terminal whose sessions should run "
                "'forgel', then run the installer again",
            )
        shell = resolved
    login, profile_path = session_layout(shell, Path(home))
    print(shell)
    print(login)
    print(profile_path)


def session_context(expected: str, profile_path: str) -> str:
    """What the installer changed, so a failed check can account for itself."""

    block = block_for(str(Path(expected).parent), profile_path)
    return (
        f"the installer placed the engine at '{expected}' and added this block "
        f"to the start-up setting '{profile_path}':\n{block}"
    )


def stop_session(process: subprocess.Popen[str]) -> None:
    """Stop a checked session and everything it started, then close its pipes."""

    try:
        os.killpg(os.getpgid(process.pid), signal.SIGKILL)
    except OSError:
        try:
            process.kill()
        except OSError:
            pass
    try:
        process.communicate(timeout=SESSION_DRAIN)
    except (subprocess.SubprocessError, ValueError):
        pass


def session(
    shell: str, expected: str, version: str, home: str, profile_path: str, login: str
) -> None:
    """Run a newly started terminal session and check what it reaches by name."""

    probe = (
        'printf "FORGEL-PATH=%s\\n" "$(command -v forgel 2>/dev/null)"\n'
        'printf "FORGEL-STARTUP=%s\\n" "${forgel_installer_startup-}"\n'
        "forgel version --json 2>/dev/null || true\n"
    )
    command = [shell, "-i"]
    if login == "login":
        command.append("-l")
    command += ["-c", probe]
    environment = {
        "HOME": home,
        "SHELL": shell,
        "PATH": "/usr/bin:/bin:/usr/sbin:/sbin",
        "TERM": "dumb",
        "LC_ALL": "C",
    }
    context = session_context(expected, profile_path)
    try:
        process = subprocess.Popen(
            command,
            env=environment,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
    except (OSError, ValueError) as exc:
        fail(
            f"a newly started terminal session cannot be started: {exc}; it "
            "resolved nothing for 'forgel'",
            f"{context}; start a new terminal session and run 'forgel version', "
            "then run the installer again",
        )
    try:
        # The session gets a generous bound and is otherwise waited for; the
        # answer it gives, not the passage of time, decides the check.
        output, _ = process.communicate(timeout=SESSION_LIMIT)
    except subprocess.TimeoutExpired:
        stop_session(process)
        fail(
            f"a newly started terminal session did not answer within "
            f"{SESSION_LIMIT} seconds: it resolved nothing for 'forgel'",
            f"{context}; start a new terminal session and run 'command -v "
            "forgel' to see what it resolves, then run the installer again",
        )
    answered = False
    found = ""
    read_startup = ""
    for line in output.splitlines():
        if line.startswith("FORGEL-PATH="):
            answered = True
            found = line[len("FORGEL-PATH=") :].strip()
        elif line.startswith("FORGEL-STARTUP="):
            read_startup = line[len("FORGEL-STARTUP=") :].strip()
    if not answered:
        fail(
            "a newly started terminal session ended without answering what it "
            "resolves for 'forgel', so it resolved nothing",
            f"{context}; start a new terminal session and run 'command -v "
            "forgel' to see what it resolves, then run the installer again",
        )
    if read_startup != profile_path:
        # The session never read what the installation wrote, so it cannot say
        # whether the installation works: it decides no verdict either way.
        fail(
            f"a newly started terminal session did not report the installer's "
            f"block from '{profile_path}', so it cannot judge whether 'forgel' "
            f"is reachable; the session resolved {found or 'nothing'}",
            f"{context}; start a new terminal session and run 'command -v "
            "forgel' to see whether it reads that start-up setting, then run "
            "the installer again",
        )
    if not found:
        fail(
            "a newly started terminal session does not resolve 'forgel': it "
            "reported that the name was not found",
            f"{context}; check that '{shell}' reads '{profile_path}' in a new "
            "terminal session and run the installer again",
        )
    if Path(found) != Path(expected):
        if found.startswith("/"):
            next_step = (
                f"{context}; remove '{found}' or put '{Path(expected).parent}' "
                "ahead of it in PATH, then run the installer again"
            )
        else:
            next_step = (
                f"{context}; remove that shell function or alias from your "
                "start-up settings, then run the installer again"
            )
        fail(
            f"a newly started terminal session resolves 'forgel' to '{found}', "
            f"not to the installed '{expected}'",
            next_step,
        )
    reported = reported_version(output)
    if reported != version:
        fail(
            f"the engine a newly started terminal session runs reports "
            f"{reported or 'no version'} instead of {version}, although it "
            f"resolves 'forgel' to '{found}'",
            f"{context}; run the installer again; if it repeats, report the "
            "output of 'forgel version'",
        )
    print(
        f"a newly started terminal session resolves 'forgel' at '{found}'",
        file=sys.stderr,
    )


def daemon_stale_seconds() -> float:
    raw = os.environ.get("FORGEL_DAEMON_STALE", "")
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return DAEMON_STALE
    return value if value > 0 else DAEMON_STALE


def process_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return True
    state = process_field(str(pid), "stat")
    return not state.startswith("Z")


def process_args(pid: int) -> str:
    for field in ("args", "command"):
        value = process_field(str(pid), field)
        if value:
            return value
    return ""


def process_tokens(pid: int) -> list[str]:
    args = process_args(pid)
    if not args:
        return []
    try:
        return shlex.split(args)
    except ValueError:
        return args.split()


def same_path(left: str, right: str) -> bool:
    first = os.path.abspath(os.path.expanduser(left))
    second = os.path.abspath(os.path.expanduser(right))
    if first == second:
        return True
    try:
        return os.path.realpath(first) == os.path.realpath(second)
    except OSError:
        return False


def engine_launchers(root: str) -> set[str]:
    """The engine launchers this installation has published."""

    launchers: set[str] = set()
    versions = Path(root) / "versions"
    if not versions.is_dir():
        return launchers
    for path in versions.glob("*/forgel-launcher.py"):
        launchers.add(str(path))
        try:
            launchers.add(str(path.resolve()))
        except OSError:
            continue
    return launchers


def is_engine_daemon(pid: int, root: str, home: str) -> bool:
    """Whether ``pid`` is the Forgel daemon this installation published.

    The command line must name an engine launcher this installation placed and
    the daemon step; when it names an engine home, that home must be this one.
    A process that only holds a lock record without being that daemon is never
    signalled and the record is treated as stale.
    """

    tokens = process_tokens(pid)
    if not tokens or "daemon" not in tokens:
        return False
    launchers = engine_launchers(root)
    if not any(token in launchers for token in tokens):
        return False
    explicit = ""
    for index, token in enumerate(tokens):
        if token == "--home" and index + 1 < len(tokens):
            explicit = tokens[index + 1]
        elif token.startswith("--home="):
            explicit = token.split("=", 1)[1]
    if explicit and not same_path(explicit, home):
        return False
    return True


def daemon_owner(home: str, root: str) -> dict[str, object] | None:
    """The live daemon holding the lock in this engine home, or None."""

    path = Path(home).expanduser() / "ledger.sqlite3"
    if not path.is_file():
        return None
    uri = path.resolve().as_uri() + "?mode=ro"
    try:
        conn = sqlite3.connect(uri, uri=True, timeout=5)
        conn.row_factory = sqlite3.Row
        try:
            row = conn.execute(
                "SELECT pid, host, started_at, heartbeat_at "
                "FROM daemon_lock WHERE id = 1"
            ).fetchone()
        finally:
            conn.close()
    except sqlite3.Error:
        return None
    if row is None:
        return None
    record = dict(row)
    try:
        beat = datetime.fromisoformat(str(record["heartbeat_at"]))
    except (TypeError, ValueError):
        return None
    if beat.tzinfo is None:
        beat = beat.replace(tzinfo=timezone.utc)
    age = (datetime.now(timezone.utc) - beat).total_seconds()
    if age > daemon_stale_seconds():
        return None
    try:
        pid = int(record["pid"])
    except (TypeError, ValueError):
        return None
    if str(record["host"]) == socket.gethostname():
        if not process_alive(pid):
            return None
        if not is_engine_daemon(pid, root, home):
            return None
    record["pid"] = pid
    return record


def daemon_check(home: str, root: str) -> None:
    owner = daemon_owner(home, root)
    if owner is None:
        print("none")
        return
    pid = int(owner["pid"])
    host = str(owner["host"])
    if host != socket.gethostname():
        fail(
            f"the running daemon (pid {pid} on {host}) cannot be replaced "
            "from this machine",
            f"run the installer on '{host}' or stop that daemon there, then "
            "run the installer again",
        )
    print(pid)


def stop_daemon_pid(pid: int, limit: float) -> bool:
    try:
        os.kill(pid, signal.SIGTERM)
    except ProcessLookupError:
        return True
    except OSError:
        return not process_alive(pid)
    deadline = time.monotonic() + limit
    while time.monotonic() < deadline:
        if not process_alive(pid):
            return True
        time.sleep(0.1)
    return not process_alive(pid)


def daemon_stop(home: str, root: str, pid_text: str) -> None:
    try:
        int(pid_text)
    except ValueError:
        fail(
            f"the installer cannot identify the running daemon '{pid_text}'",
            "run the installer again; if it repeats, report the daemon process",
        )
    owner = daemon_owner(home, root)
    if owner is None:
        return
    pid = int(owner["pid"])
    host = str(owner["host"])
    if host != socket.gethostname():
        fail(
            f"the running daemon (pid {pid} on {host}) cannot be replaced "
            "from this machine",
            f"run the installer on '{host}' or stop that daemon there, then "
            "run the installer again",
        )
    if stop_daemon_pid(pid, DAEMON_STOP_LIMIT):
        return
    details = process_args(pid)
    shown = f" ({details})" if details else ""
    fail(
        f"the running daemon (pid {pid} on {host}) did not stop when asked "
        f"to restart on the newly installed engine{shown}",
        f"stop that daemon (pid {pid}) and run the installer again",
    )


def daemon_restart(
    home: str,
    root: str,
    command: str,
    published: str,
    version: str,
    previous_pid: str,
) -> None:
    launcher = Path(published) / "forgel-launcher.py"
    engines = {str(launcher), str(launcher.resolve())}
    engine = str(launcher.resolve())
    try:
        completed = subprocess.run(
            [command, "daemon", "--home", home, "--ensure"],
            capture_output=True,
            text=True,
            timeout=DAEMON_START_LIMIT,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        fail(
            f"the running daemon (pid {previous_pid}) could not be restarted on "
            f"Forgel {version}: {exc}",
            "start a new terminal session, run 'forgel daemon --ensure', then "
            "run the installer again",
        )
    if completed.returncode != 0:
        lines = (completed.stderr or completed.stdout).strip().splitlines()
        hint = lines[-1] if lines else "the installed engine did not start a daemon"
        fail(
            f"the running daemon (pid {previous_pid}) could not be restarted on "
            f"Forgel {version}: {hint}",
            f"start a new terminal session, run '{command} daemon --ensure', "
            "then run the installer again",
        )
    owner = daemon_owner(home, root)
    if owner is None:
        fail(
            f"the running daemon (pid {previous_pid}) was stopped but no daemon "
            f"started on Forgel {version}",
            "start a new terminal session, run 'forgel daemon --ensure', then "
            "run the installer again",
        )
    new_pid = int(owner["pid"])
    host = str(owner["host"])
    args = process_args(new_pid)
    if not process_alive(new_pid) or not any(
        candidate in args for candidate in engines
    ):
        if (
            host == socket.gethostname()
            and process_alive(new_pid)
            and is_engine_daemon(new_pid, root, home)
        ):
            stop_daemon_pid(new_pid, DAEMON_STOP_LIMIT)
        fail(
            f"the running daemon (pid {previous_pid}) could not be replaced: "
            f"pid {new_pid} on {host} is not serving the newly installed Forgel "
            f"{version} at '{engine}'",
            "start a new terminal session, run 'forgel daemon --ensure', then "
            "run the installer again",
        )
    print(new_pid)


def main(argv: list[str]) -> int:
    if not argv:
        fail("the installer helper was called without a step", "run install.sh")
    step, arguments = argv[0], argv[1:]
    try:
        if step == "resolve":
            print(resolve(arguments[0], arguments[1]))
        elif step == "stage":
            stage(arguments[0], arguments[1], arguments[2])
        elif step == "environment":
            environment(arguments[0], arguments[1])
        elif step == "env-link":
            env_link(arguments[0], arguments[1])
        elif step == "check":
            check(arguments[0], arguments[1], arguments[2])
        elif step == "sh-launcher":
            sh_launcher(arguments[0], arguments[1], arguments[2])
        elif step == "profile":
            profile(arguments[0], arguments[1], arguments[2])
        elif step == "startup":
            startup(arguments[0])
        elif step == "session":
            session(
                arguments[0],
                arguments[1],
                arguments[2],
                arguments[3],
                arguments[4],
                arguments[5],
            )
        elif step == "daemon-check":
            daemon_check(arguments[0], arguments[1])
        elif step == "daemon-stop":
            daemon_stop(arguments[0], arguments[1], arguments[2])
        elif step == "daemon-restart":
            daemon_restart(
                arguments[0],
                arguments[1],
                arguments[2],
                arguments[3],
                arguments[4],
                arguments[5],
            )
        else:
            fail(f"unknown installer step '{step}'", "run install.sh")
    except Failure as failure:
        print(f"error: {failure.cause}", file=sys.stderr)
        print(f"next: {failure.next_action}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
PYTHON
)

info() {
    printf '%s\n' "$*" >&2
}

die() {
    printf 'error: %s\nnext: %s\n' "$1" "$2" >&2
    exit 1
}

cleanup() {
    if [ "$MUTATED" -eq 1 ] && [ "$COMMITTED" -ne 1 ]; then
        rollback
    fi
    if [ -n "$STAGE" ]; then
        rm -rf "$STAGE"
    fi
    if [ -n "$BACKUP" ]; then
        rm -f "$BACKUP"
    fi
}

trap cleanup EXIT

trap 'exit 1' INT TERM HUP

usage() {
    cat <<'USAGE'
Install Forgel for the current user. No administrator rights are needed.

Usage: sh install.sh [--resolve|--uninstall|--help]

  (no argument)   install or upgrade Forgel for this user
  --resolve       print the version the chosen target would install, change nothing
  --uninstall     remove what the installer added and keep engine data

Inputs (environment): FORGEL_SOURCE, FORGEL_REF, FORGEL_PYTHON,
FORGEL_INSTALL_ROOT, FORGEL_BIN_DIR. Defaults are in docs/install.md.
USAGE
}

platform_supported() {
    case $(uname -s 2>/dev/null || printf unknown) in
        Linux | Darwin) return 0 ;;
        *) return 1 ;;
    esac
}

check_platform() {
    if ! platform_supported; then
        die "this platform is not supported by the installer; it installs Forgel for a user on Linux and macOS" \
            "on another platform install with 'pip install forgel' and put the 'forgel' command on PATH yourself"
    fi
}

python_ok() {
    "$1" -c "import sys; raise SystemExit(0 if sys.version_info[:2] >= ($MIN_MAJOR, $MIN_MINOR) else 1)" >/dev/null 2>&1
}

interpreter() {
    if [ -n "$PYTHON_INPUT" ]; then
        resolved=$PYTHON_INPUT
        if [ -z "$(printf '%s' "$PYTHON_INPUT" | grep / 2>/dev/null)" ]; then
            resolved=$(command -v "$PYTHON_INPUT" 2>/dev/null || printf '%s' "$PYTHON_INPUT")
        fi
        if [ ! -x "$resolved" ]; then
            die "the supplied runtime interpreter '$PYTHON_INPUT' is missing or not executable, and the engine needs Python $MIN_MAJOR.$MIN_MINOR or newer" \
                "install Python $MIN_MAJOR.$MIN_MINOR or newer, then run the installer again with FORGEL_PYTHON set to it, or unset FORGEL_PYTHON to use the interpreter already on PATH"
        fi
        if ! python_ok "$resolved"; then
            die "the supplied runtime interpreter '$PYTHON_INPUT' is older than Python $MIN_MAJOR.$MIN_MINOR, the engine's minimum supported version" \
                "install Python $MIN_MAJOR.$MIN_MINOR or newer, then run the installer again with FORGEL_PYTHON set to it"
        fi
        printf '%s' "$resolved"
        return 0
    fi
    for name in python3 python3.14 python3.13 python3.12 python3.11 python; do
        candidate=$(command -v "$name" 2>/dev/null || true)
        if [ -z "$candidate" ]; then
            continue
        fi
        if python_ok "$candidate"; then
            printf '%s' "$candidate"
            return 0
        fi
    done
    die "no supported runtime interpreter was found, and the engine needs Python $MIN_MAJOR.$MIN_MINOR or newer" \
        "obtain Python $MIN_MAJOR.$MIN_MINOR or newer from python.org or your operating system, then run the installer again"
}

startup_session() {
    # The shell a new terminal session runs, the kind of that session and the
    # start-up setting such a session reads, chosen together so the check can
    # never judge from a session that ignores what the installer wrote.
    "$PY" -c "$HELPER" startup "$HOME"
}

restore_venv() {
    if [ "$VENV_SWITCHED" -ne 1 ]; then
        return 0
    fi
    case $PREVIOUS_VENV_KIND in
        link)
            "$PY" -c "$HELPER" env-link "$ROOT" "$PREVIOUS_VENV" >/dev/null 2>&1 || true
            ;;
        other)
            rm -f "$VENV_LINK" 2>/dev/null || true
            if [ -n "$PREVIOUS_VENV" ] && [ -e "$PREVIOUS_VENV" ]; then
                mv "$PREVIOUS_VENV" "$VENV_LINK" 2>/dev/null || true
            fi
            PREVIOUS_VENV=''
            ;;
        *)
            rm -f "$VENV_LINK" 2>/dev/null || true
            ;;
    esac
    VENV_SWITCHED=0
}

rollback() {
    if [ "$LAUNCHER_CHANGED" -eq 1 ]; then
        if [ -n "$BACKUP" ] && [ -f "$BACKUP" ]; then
            mv -f "$BACKUP" "$BIN/forgel" 2>/dev/null || true
        else
            rm -f "$BIN/forgel" 2>/dev/null || true
        fi
        BACKUP=''
        LAUNCHER_CHANGED=0
    fi
    restore_venv
    if [ -n "$PUBLISHED" ]; then
        rm -rf "$PUBLISHED" 2>/dev/null || true
        PUBLISHED=''
    fi
    if [ "$BLOCK_STATE" = added ]; then
        "$PY" -c "$HELPER" profile "$PROFILE" "$BIN" remove >/dev/null 2>&1 || true
        BLOCK_STATE='absent'
    fi
    if [ -n "$STAGE" ]; then
        rm -rf "$STAGE" 2>/dev/null || true
        STAGE=''
    fi
    if [ "$ROOT_CREATED" -eq 1 ] && [ -d "$ROOT" ]; then
        rm -f "$ROOT/.installer" 2>/dev/null || true
        rmdir "$ROOT/versions" "$ROOT" 2>/dev/null || true
    fi
    if [ "$BIN_CREATED" -eq 1 ] && [ -d "$BIN" ]; then
        rmdir "$BIN" 2>/dev/null || true
    fi
}

do_resolve() {
    STEP='resolve'
    PY=$(interpreter)
    version=$("$PY" -c "$HELPER" resolve "$SOURCE" "$REF")
    printf '%s\n' "$version"
}

do_install() {
    STEP='platform'
    check_platform
    if [ -z "${HOME:-}" ]; then
        die "HOME is not set, so the installer cannot place anything for this user" \
            "set HOME to your home directory, then run the installer again"
    fi
    STEP='interpreter'
    PY=$(interpreter)
    STEP='resolve'
    version=$("$PY" -c "$HELPER" resolve "$SOURCE" "$REF")
    info "Resolved the target: Forgel $version"

    STEP='start-up settings'
    descriptor=$(startup_session)
    SESSION_SHELL=$(printf '%s\n' "$descriptor" | sed -n '1p')
    SESSION_KIND=$(printf '%s\n' "$descriptor" | sed -n '2p')
    PROFILE=$(printf '%s\n' "$descriptor" | sed -n '3p')
    info "A new terminal session runs '$SESSION_SHELL' and reads '$PROFILE'"

    STEP='location'
    if [ ! -d "$ROOT" ]; then
        ROOT_CREATED=1
    fi
    if [ ! -d "$BIN" ]; then
        BIN_CREATED=1
    fi
    MUTATED=1
    mkdir -p "$ROOT/versions" 2>/dev/null || die "the install location '$ROOT' cannot be created" \
        "check that you own '$ROOT' and its parent, or set FORGEL_INSTALL_ROOT to a directory you own, then run the installer again"
    printf 'forgel installer\n' >"$ROOT/.installer" || die "the install location '$ROOT' is not writable" \
        "check that you own '$ROOT', or set FORGEL_INSTALL_ROOT to a directory you own, then run the installer again"

    STEP='prepare'
    STAGE="$ROOT/.staging.$$"
    rm -rf "$STAGE"
    mkdir -p "$STAGE"
    info "Preparing the engine in $STAGE"
    "$PY" -c "$HELPER" stage "$SOURCE" "$version" "$STAGE"

    STEP='publish'
    PUBLISHED="$ROOT/versions/$version-$$"
    rm -rf "$PUBLISHED"
    if ! mv "$STAGE" "$PUBLISHED"; then
        die "the prepared engine cannot be moved into '$ROOT/versions'" \
            "check the free space and your permissions on '$ROOT', then run the installer again"
    fi
    STAGE=''

    STEP='dependency environment'
    info "Preparing the dependency environment for Forgel $version"
    "$PY" -c "$HELPER" environment "$PUBLISHED" "$PY"

    STEP='check'
    "$PY" -c "$HELPER" check "$PUBLISHED" "$PUBLISHED/venv/bin/python" "$version"

    STEP='dependency environment'
    VENV_LINK="$ROOT/venv"
    if [ -L "$VENV_LINK" ]; then
        PREVIOUS_VENV=$(readlink "$VENV_LINK" 2>/dev/null || true)
        PREVIOUS_VENV_KIND='link'
    elif [ -e "$VENV_LINK" ]; then
        PREVIOUS_VENV="$ROOT/.venv.previous.$$"
        PREVIOUS_VENV_KIND='other'
        if ! mv "$VENV_LINK" "$PREVIOUS_VENV"; then
            die "the existing dependency environment at '$VENV_LINK' cannot be moved aside" \
                "check that you own '$ROOT', then run the installer again"
        fi
        VENV_SWITCHED=1
    fi
    if ! "$PY" -c "$HELPER" env-link "$ROOT" "versions/$version-$$/venv"; then
        rollback
        exit 1
    fi
    VENV_SWITCHED=1

    STEP='start-up settings'
    info "Making the engine reachable through $PROFILE"
    BLOCK_STATE=$("$PY" -c "$HELPER" profile "$PROFILE" "$BIN" install)

    STEP='launcher'
    mkdir -p "$BIN" 2>/dev/null || die "the command directory '$BIN' cannot be created" \
        "check that you own '$BIN' and its parent, or set FORGEL_BIN_DIR to a directory you own, then run the installer again"
    if [ -f "$BIN/forgel" ]; then
        BACKUP="$ROOT/.launcher.$$"
        cp -p "$BIN/forgel" "$BACKUP"
    fi
    "$PY" -c "$HELPER" sh-launcher "$BIN/.forgel.$$" "$VENV_LINK/bin/python" "$PUBLISHED/forgel-launcher.py"
    if ! mv -f "$BIN/.forgel.$$" "$BIN/forgel"; then
        rm -f "$BIN/.forgel.$$"
        rollback
        die "the engine command cannot be placed at '$BIN/forgel'" \
            "check that you own '$BIN', then run the installer again"
    fi
    LAUNCHER_CHANGED=1
    STEP='reachability'
    info "Checking a newly started terminal session of the kind this user starts"
    if ! "$PY" -c "$HELPER" session "$SESSION_SHELL" "$BIN/forgel" "$version" "$HOME" "$PROFILE" "$SESSION_KIND"; then
        rollback
        exit 1
    fi

    STEP='daemon'
    DAEMON_HOME=${FORGEL_HOME:-$HOME/.forgel}
    if ! daemon_pid=$("$PY" -c "$HELPER" daemon-check "$DAEMON_HOME" "$ROOT"); then
        rollback
        exit 1
    fi
    if [ "$daemon_pid" != none ]; then
        info "Restarting the running daemon (pid $daemon_pid) on Forgel $version"
        if ! "$PY" -c "$HELPER" daemon-stop "$DAEMON_HOME" "$ROOT" "$daemon_pid"; then
            rollback
            exit 1
        fi
        DAEMON_STOPPED=1
        if ! daemon_new=$("$PY" -c "$HELPER" daemon-restart "$DAEMON_HOME" "$ROOT" "$BIN/forgel" "$PUBLISHED" "$version" "$daemon_pid"); then
            rollback
            if [ "$DAEMON_STOPPED" -eq 1 ] && [ -x "$BIN/forgel" ]; then
                "$BIN/forgel" daemon --home "$DAEMON_HOME" --ensure >/dev/null 2>&1 || true
            fi
            exit 1
        fi
        info "Restarted the running daemon (pid $daemon_pid) on Forgel $version (pid $daemon_new)."
    fi

    if [ -n "$BACKUP" ]; then
        rm -f "$BACKUP"
        BACKUP=''
    fi

    COMMITTED=1
    if [ "$PREVIOUS_VENV_KIND" = other ] && [ -n "$PREVIOUS_VENV" ]; then
        rm -rf "$PREVIOUS_VENV" 2>/dev/null || true
        PREVIOUS_VENV=''
    fi

    STEP='clean up'
    for old in "$ROOT/versions"/*; do
        if [ ! -e "$old" ]; then
            continue
        fi
        if [ "$old" = "$PUBLISHED" ]; then
            continue
        fi
        rm -rf "$old"
    done

    info "Installed Forgel $version; start a new terminal session to run 'forgel'."
    printf '%s\n' "$version"
}

do_uninstall() {
    STEP='uninstall'
    present=0
    if [ -f "$BIN/forgel" ] && grep -Fq "Installed by the Forgel installer" "$BIN/forgel" 2>/dev/null; then
        present=1
    fi
    if [ -f "$ROOT/.installer" ]; then
        present=1
    fi
    for candidate in "$HOME/.zshrc" "$HOME/.bashrc" "$HOME/.bash_profile" "$HOME/.profile"; do
        if [ -f "$candidate" ] && grep -Fq "$MARKER_START" "$candidate" 2>/dev/null; then
            present=1
        fi
    done
    if [ "$present" -eq 0 ]; then
        printf 'Nothing was installed for this user; nothing was removed.\n'
        return 0
    fi
    PY=$(interpreter)
    if [ -f "$BIN/forgel" ] && grep -Fq "Installed by the Forgel installer" "$BIN/forgel" 2>/dev/null; then
        rm -f "$BIN/forgel"
    fi
    for candidate in "$HOME/.zshrc" "$HOME/.bashrc" "$HOME/.bash_profile" "$HOME/.profile"; do
        if [ -f "$candidate" ] && grep -Fq "$MARKER_START" "$candidate" 2>/dev/null; then
            "$PY" -c "$HELPER" profile "$candidate" "$BIN" remove >/dev/null
        fi
    done
    if [ -f "$ROOT/.installer" ]; then
        rm -rf "$ROOT"
    fi
    printf 'Forgel was removed for this user; engine data was left in place.\n'
}

while [ "$#" -gt 0 ]; do
    case $1 in
        --resolve) MODE=resolve ;;
        --uninstall) MODE=uninstall ;;
        --help | -h) usage; exit 0 ;;
        *)
            printf 'error: unknown argument: %s\nnext: run with --resolve, --uninstall or no argument\n' "$1" >&2
            exit 1
            ;;
    esac
    shift
done

case $MODE in
    resolve) do_resolve ;;
    uninstall) do_uninstall ;;
    *) do_install ;;
esac
