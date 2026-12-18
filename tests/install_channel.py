"""Deterministic local package index used by the installer tests.

The engine installer obtains its runtime dependencies from a package index.
Tests serve that index from this local stand-in, a PEP 503 simple index
carrying PEP 427 wheels, so no test reaches the real distribution channel.
"""

from __future__ import annotations

import base64
import functools
import hashlib
import html
import http.server
import io
import re
import tempfile
import threading
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Mapping


def _normalize_project(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _wheel_component(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")


def _record_line(path: str, data: bytes) -> str:
    digest = (
        base64.urlsafe_b64encode(hashlib.sha256(data).digest())
        .rstrip(b"=")
        .decode("ascii")
    )
    return f"{path},sha256={digest},{len(data)}"


def _build_wheel(
    project: str,
    version: str,
    requires_dist: Iterable[str],
    extras: Iterable[str],
    entry_points: str,
    package_files: Mapping[str, bytes],
) -> tuple[str, bytes]:
    distribution = _wheel_component(project)
    dist_info = f"{distribution}-{version}.dist-info"
    filename = f"{distribution}-{version}-py3-none-any.whl"

    files: dict[str, bytes] = {}
    for path, content in package_files.items():
        files[path] = (
            content if isinstance(content, bytes) else content.encode("utf-8")
        )

    metadata = [
        "Metadata-Version: 2.1",
        f"Name: {project}",
        f"Version: {version}",
    ]
    for extra in extras:
        metadata.append(f"Provides-Extra: {extra}")
    for requirement in requires_dist:
        metadata.append(f"Requires-Dist: {requirement}")
    files[f"{dist_info}/METADATA"] = (
        "\n".join(metadata) + "\n"
    ).encode("utf-8")
    files[f"{dist_info}/WHEEL"] = (
        "Wheel-Version: 1.0\n"
        "Generator: forgel-distribution-channel-stub\n"
        "Root-Is-Purelib: true\n"
        "Tag: py3-none-any\n"
    ).encode("utf-8")
    if entry_points:
        files[f"{dist_info}/entry_points.txt"] = entry_points.encode("utf-8")

    record_path = f"{dist_info}/RECORD"
    record_lines = [_record_line(path, files[path]) for path in sorted(files)]
    record_lines.append(f"{record_path},,")
    files[record_path] = ("\n".join(record_lines) + "\n").encode("utf-8")

    archive = io.BytesIO()
    with zipfile.ZipFile(
        archive, "w", compression=zipfile.ZIP_DEFLATED
    ) as wheel:
        for path in sorted(files):
            info = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            wheel.writestr(info, files[path])
    return filename, archive.getvalue()


@dataclass(frozen=True)
class Release:
    project: str
    version: str
    requires_dist: tuple[str, ...] = ()
    extras: tuple[str, ...] = ()
    entry_points: str = ""
    package_files: Mapping[str, bytes] = field(default_factory=dict)


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return None


class DistributionChannel:
    """Deterministic local PEP 503 simple index for installer tests."""

    def __init__(self) -> None:
        self._temporary = tempfile.TemporaryDirectory(
            prefix="forgel-distribution-channel-"
        )
        self.root = Path(self._temporary.name)
        self.packages = self.root / "packages"
        self.simple = self.root / "simple"
        self.packages.mkdir(parents=True)
        self.simple.mkdir(parents=True)
        self._releases: list[tuple[Release, str]] = []
        self._server: http.server.ThreadingHTTPServer | None = None
        self._thread: threading.Thread | None = None

    def add_release(
        self,
        project: str,
        version: str,
        *,
        requires_dist: Iterable[str] = (),
        extras: Iterable[str] = (),
        entry_points: str = "",
        package_files: Mapping[str, bytes] | None = None,
    ) -> str:
        release = Release(
            project=project,
            version=version,
            requires_dist=tuple(requires_dist),
            extras=tuple(extras),
            entry_points=entry_points,
            package_files=dict(package_files or {}),
        )
        filename, wheel = _build_wheel(
            release.project,
            release.version,
            release.requires_dist,
            release.extras,
            release.entry_points,
            release.package_files,
        )
        (self.packages / filename).write_bytes(wheel)
        self._releases.append((release, filename))
        self._write_project_page(project)
        return filename

    def _write_project_page(self, project: str) -> None:
        normalized = _normalize_project(project)
        project_dir = self.simple / normalized
        project_dir.mkdir(parents=True, exist_ok=True)
        links: list[str] = []
        for release, filename in self._releases:
            if _normalize_project(release.project) != normalized:
                continue
            data = (self.packages / filename).read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            href = html.escape(f"../../packages/{filename}")
            links.append(
                f'<a href="{href}#sha256={digest}">{html.escape(filename)}</a><br/>'
            )
        document = (
            "<!DOCTYPE html><html><body>\n"
            + "\n".join(links)
            + "\n</body></html>\n"
        )
        (project_dir / "index.html").write_text(document, encoding="utf-8")

    @property
    def index_url(self) -> str:
        if self._server is None:
            raise RuntimeError("DistributionChannel has not been started")
        host, port = self._server.server_address[:2]
        return f"http://{host}:{port}/simple"

    def start(self) -> "DistributionChannel":
        if self._server is not None:
            return self
        handler = functools.partial(_QuietHandler, directory=str(self.root))
        self._server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self._thread = threading.Thread(
            target=self._server.serve_forever, daemon=True
        )
        self._thread.start()
        return self

    def close(self) -> None:
        if self._server is not None:
            self._server.shutdown()
            self._server.server_close()
            if self._thread is not None:
                self._thread.join(timeout=5)
            self._server = None
            self._thread = None
        self._temporary.cleanup()

    def __enter__(self) -> "DistributionChannel":
        return self.start()

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        self.close()
