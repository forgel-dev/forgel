from __future__ import annotations

import hashlib
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
CHECKER_PATH = REPO_ROOT / "environment" / "sqlite_version.py"
BUILD_SCRIPT_PATH = REPO_ROOT / "environment" / "build_sqlite.sh"
IMAGE_DEFINITIONS = {
    "engine image": REPO_ROOT / "Dockerfile",
    "check environment image": REPO_ROOT / "environment" / "Dockerfile",
}

EXPLICIT_PIN = re.compile(r"SQLITE_VERSION[=:]\s*[\"']?(\d+\.\d+\.\d+)")
ARCHIVE_PIN = re.compile(r"sqlite-autoconf-(\d{7})")


def load_checker() -> Any:
    name = "forgel_sqlite_version"
    spec = importlib.util.spec_from_file_location(name, CHECKER_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def stages(text: str) -> list[str]:
    """Split a Dockerfile into its stages, each starting at its FROM line."""
    chunks = re.split(r"(?m)^FROM\s+", text)
    return ["FROM " + chunk for chunk in chunks[1:]]


def final_stage(text: str) -> str:
    return stages(text)[-1]


def copy_instructions(text: str) -> list[tuple[list[str], list[str]]]:
    """Return the flags and the paths of every COPY instruction."""
    joined = re.sub(r"\\\n", " ", text)
    instructions: list[tuple[list[str], list[str]]] = []
    for line in joined.splitlines():
        stripped = line.strip()
        if not stripped.upper().startswith("COPY "):
            continue
        tokens = stripped.split()[1:]
        flags = [token for token in tokens if token.startswith("--")]
        paths = [token for token in tokens if not token.startswith("--")]
        instructions.append((flags, paths))
    return instructions


def version_from_source_id(number: str) -> str:
    return f"{int(number[0])}.{int(number[1:3])}.{int(number[3:]) // 100}"


class SqliteVersionDecisionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.checker = load_checker()

    def test_the_pinned_version_is_at_or_above_the_minimum(self) -> None:
        self.assertEqual(self.checker.MINIMUM_VERSION, "3.51.3")
        pinned = self.checker.parse_version(self.checker.PINNED_VERSION)
        minimum = self.checker.parse_version(self.checker.MINIMUM_VERSION)
        self.assertGreaterEqual(pinned, minimum)

    def test_the_source_archive_follows_sqlite_numbering(self) -> None:
        self.assertEqual(self.checker.source_id("3.51.3"), "3510300")
        self.assertEqual(self.checker.source_id("3.55.0"), "3550000")
        self.assertEqual(
            self.checker.archive_name("3.55.0"),
            "sqlite-autoconf-3550000.tar.gz",
        )
        self.assertEqual(
            self.checker.archive_url("3.55.0", "2026"),
            "https://www.sqlite.org/2026/sqlite-autoconf-3550000.tar.gz",
        )
        self.assertTrue(self.checker.archive_url().startswith("https://www.sqlite.org/"))

    def test_the_exact_pinned_version_is_accepted(self) -> None:
        accepted, message = self.checker.decision(self.checker.PINNED_VERSION)
        self.assertTrue(accepted, message)
        self.assertIn(f"found {self.checker.PINNED_VERSION}", message)

    def test_the_old_pin_is_below_the_minimum_and_distinct(self) -> None:
        old = self.checker.parse_version(self.checker.OLD_VERSION)
        minimum = self.checker.parse_version(self.checker.MINIMUM_VERSION)
        pinned = self.checker.parse_version(self.checker.PINNED_VERSION)
        self.assertLess(old, minimum)
        self.assertNotEqual(old, pinned)

    def test_each_source_archive_has_a_recorded_digest(self) -> None:
        for name in ("PINNED_SHA256", "OLD_SHA256"):
            with self.subTest(digest=name):
                value = getattr(self.checker, name)
                self.assertRegex(value, r"\A[0-9a-f]{64}\Z")
        self.assertNotEqual(
            self.checker.PINNED_SHA256, self.checker.OLD_SHA256
        )

    def test_the_digest_decision_accepts_only_the_recorded_digest(self) -> None:
        recorded = self.checker.PINNED_SHA256
        accepted, message = self.checker.digest_decision(
            recorded, recorded, "archive.tar.gz"
        )
        self.assertTrue(accepted, message)
        self.assertIn(recorded, message)
        tampered = "0" * 64
        accepted, message = self.checker.digest_decision(
            tampered, recorded, "archive.tar.gz"
        )
        self.assertFalse(accepted)
        self.assertIn(f"found sha256 {tampered}", message)
        self.assertIn(f"expected sha256 {recorded}", message)

    def test_verify_archive_reads_the_downloaded_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            archive = Path(directory) / "archive.tar.gz"
            archive.write_bytes(b"source archive bytes")
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            accepted, message = self.checker.verify_archive(
                str(archive), digest
            )
            self.assertTrue(accepted, message)
            accepted, message = self.checker.verify_archive(
                str(archive), self.checker.PINNED_SHA256
            )
            self.assertFalse(accepted)
            self.assertIn(f"found sha256 {digest}", message)
            self.assertIn(
                f"expected sha256 {self.checker.PINNED_SHA256}", message
            )

    def test_the_old_archive_follows_sqlite_numbering(self) -> None:
        self.assertEqual(
            self.checker.old_archive_name("3.46.1"),
            "sqlite-autoconf-3460100.tar.gz",
        )
        self.assertEqual(
            self.checker.old_archive_name(),
            "sqlite-autoconf-3460100.tar.gz",
        )
        self.assertEqual(
            self.checker.old_archive_url(),
            "https://www.sqlite.org/2024/sqlite-autoconf-3460100.tar.gz",
        )

    def test_the_old_decision_accepts_only_the_pinned_older_version(self) -> None:
        accepted, message = self.checker.old_decision(self.checker.OLD_VERSION)
        self.assertTrue(accepted, message)
        self.assertIn(f"found {self.checker.OLD_VERSION}", message)
        for found in (
            self.checker.PINNED_VERSION,
            self.checker.MINIMUM_VERSION,
            "3.46.2",
            "3.51.2",
        ):
            with self.subTest(found=found):
                accepted, message = self.checker.old_decision(found)
                self.assertFalse(accepted)
                self.assertIn(f"found {found}", message)
                self.assertIn(
                    f"pinned old {self.checker.OLD_VERSION}", message
                )
                self.assertIn(
                    f"required minimum {self.checker.MINIMUM_VERSION}", message
                )
        accepted, message = self.checker.old_decision(
            self.checker.OLD_VERSION,
            old=self.checker.PINNED_VERSION,
        )
        self.assertFalse(accepted)
        self.assertIn("not below the required minimum", message)

    def test_a_version_below_the_minimum_is_rejected(self) -> None:
        for found in ("3.51.2", "3.46.1", "3.40.1"):
            with self.subTest(found=found):
                accepted, message = self.checker.decision(
                    found,
                    pinned=self.checker.PINNED_VERSION,
                    minimum=self.checker.MINIMUM_VERSION,
                )
                self.assertFalse(accepted)
                self.assertIn(f"found {found}", message)
                self.assertIn(f"pinned {self.checker.PINNED_VERSION}", message)
                self.assertIn(
                    f"required minimum {self.checker.MINIMUM_VERSION}", message
                )

    def test_a_version_above_the_pinned_one_is_rejected(self) -> None:
        major, minor, patch = self.checker.parse_version(
            self.checker.PINNED_VERSION
        )
        above = f"{major}.{minor}.{patch + 1}"
        accepted, message = self.checker.decision(
            above,
            pinned=self.checker.PINNED_VERSION,
            minimum=self.checker.MINIMUM_VERSION,
        )
        self.assertFalse(accepted)
        self.assertIn(f"found {above}", message)
        self.assertIn(f"pinned {self.checker.PINNED_VERSION}", message)
        self.assertIn(
            f"required minimum {self.checker.MINIMUM_VERSION}", message
        )

    def test_a_version_above_the_minimum_but_not_the_pin_is_rejected(self) -> None:
        minimum = self.checker.MINIMUM_VERSION
        head, patch = minimum.rsplit(".", 1)
        above_minimum = f"{head}.{int(patch) + 1}"
        self.assertNotEqual(above_minimum, self.checker.PINNED_VERSION)
        accepted, message = self.checker.decision(
            above_minimum,
            pinned=self.checker.PINNED_VERSION,
            minimum=minimum,
        )
        self.assertFalse(accepted)
        self.assertIn(f"found {above_minimum}", message)
        self.assertIn(f"pinned {self.checker.PINNED_VERSION}", message)
        self.assertIn(f"required minimum {minimum}", message)

    def test_a_pin_below_the_minimum_is_rejected(self) -> None:
        accepted, message = self.checker.decision(
            "3.51.2", pinned="3.51.2", minimum="3.51.3"
        )
        self.assertFalse(accepted)
        self.assertIn("found 3.51.2", message)
        self.assertIn("pinned 3.51.2", message)
        self.assertIn("required minimum 3.51.3", message)

    def test_a_version_that_is_not_a_release_is_rejected(self) -> None:
        accepted, message = self.checker.decision("3.51")
        self.assertFalse(accepted)
        self.assertIn("found 3.51", message)
        self.assertIn(f"pinned {self.checker.PINNED_VERSION}", message)
        self.assertIn(
            f"required minimum {self.checker.MINIMUM_VERSION}", message
        )


class SqliteVersionCheckCommandTest(unittest.TestCase):
    def run_checker(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(CHECKER_PATH), *arguments],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_the_command_reports_the_pin_the_images_compile(self) -> None:
        checker = load_checker()
        pin = self.run_checker("pin")
        self.assertEqual(pin.returncode, 0, pin.stderr)
        self.assertEqual(pin.stdout.strip(), checker.PINNED_VERSION)
        url = self.run_checker("archive-url")
        self.assertEqual(url.returncode, 0, url.stderr)
        self.assertEqual(url.stdout.strip(), checker.archive_url())

    def test_the_command_accepts_the_pinned_version(self) -> None:
        checker = load_checker()
        result = self.run_checker("check", checker.PINNED_VERSION)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_the_command_rejects_a_wrong_version_and_names_the_three(
        self,
    ) -> None:
        checker = load_checker()
        major, minor, patch = checker.parse_version(checker.PINNED_VERSION)
        for found in ("3.46.1", "3.51.2", f"{major}.{minor}.{patch + 1}"):
            with self.subTest(found=found):
                result = self.run_checker("check", found)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"found {found}", result.stderr)
                self.assertIn(f"pinned {checker.PINNED_VERSION}", result.stderr)
                self.assertIn(
                    f"required minimum {checker.MINIMUM_VERSION}",
                    result.stderr,
                )

    def test_the_command_reports_the_recorded_archive_digests(self) -> None:
        checker = load_checker()
        for command, recorded in (
            ("archive-sha256", checker.PINNED_SHA256),
            ("old-archive-sha256", checker.OLD_SHA256),
        ):
            with self.subTest(command=command):
                result = self.run_checker(command)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), recorded)

    def test_the_command_rejects_a_downloaded_archive_with_another_digest(
        self,
    ) -> None:
        checker = load_checker()
        with tempfile.TemporaryDirectory() as directory:
            archive = Path(directory) / "archive.tar.gz"
            archive.write_bytes(b"tampered sqlite source archive")
            found = hashlib.sha256(archive.read_bytes()).hexdigest()
            for command, recorded in (
                ("verify-archive", checker.PINNED_SHA256),
                ("old-verify-archive", checker.OLD_SHA256),
            ):
                with self.subTest(command=command):
                    result = self.run_checker(command, str(archive))
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(
                        "sqlite source archive digest check failed",
                        result.stderr,
                    )
                    self.assertIn(f"found sha256 {found}", result.stderr)
                    self.assertIn(
                        f"expected sha256 {recorded}", result.stderr
                    )

    def test_the_command_reports_the_old_pin_and_checks_the_old_version(
        self,
    ) -> None:
        checker = load_checker()
        pin = self.run_checker("old-pin")
        self.assertEqual(pin.returncode, 0, pin.stderr)
        self.assertEqual(pin.stdout.strip(), checker.OLD_VERSION)
        name = self.run_checker("old-archive-name")
        self.assertEqual(name.returncode, 0, name.stderr)
        self.assertEqual(name.stdout.strip(), checker.old_archive_name())
        url = self.run_checker("old-archive-url")
        self.assertEqual(url.returncode, 0, url.stderr)
        self.assertEqual(url.stdout.strip(), checker.old_archive_url())
        accepted = self.run_checker("old-check", checker.OLD_VERSION)
        self.assertEqual(accepted.returncode, 0, accepted.stderr)
        rejected = self.run_checker("old-check", checker.PINNED_VERSION)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn(f"found {checker.PINNED_VERSION}", rejected.stderr)
        self.assertIn(
            f"required minimum {checker.MINIMUM_VERSION}", rejected.stderr
        )


class ImageDefinitionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.checker = load_checker()
        self.definitions = {
            label: path.read_text(encoding="utf-8")
            for label, path in IMAGE_DEFINITIONS.items()
        }

    def test_each_image_compiles_the_pinned_source_release(self) -> None:
        for label, text in self.definitions.items():
            with self.subTest(image=label):
                builder = [
                    stage
                    for stage in stages(text)
                    if "AS sqlite-builder" in stage
                ]
                self.assertEqual(len(builder), 1)
                self.assertIn("build-essential", builder[0])
                self.assertIn("build_sqlite.sh", builder[0])

    def test_the_build_script_fetches_the_pinned_archive(self) -> None:
        script = BUILD_SCRIPT_PATH.read_text(encoding="utf-8")
        self.assertIn("sqlite_version.py", script)
        self.assertIn("archive-name", script)
        self.assertIn("archive-url", script)
        self.assertIn("--enable-shared", script)
        self.assertIsNone(
            re.search(r"sqlite-autoconf-\d", script),
            "the build script must not hardcode a SQLite release",
        )

    def test_the_build_script_can_build_the_older_release(self) -> None:
        script = BUILD_SCRIPT_PATH.read_text(encoding="utf-8")
        self.assertIn("old-archive-name", script)
        self.assertIn("old-archive-url", script)
        self.assertIn('prefix="${2:-/opt/sqlite}"', script)
        self.assertIn('python="${PYTHON:-python3}"', script)
        self.assertIsNone(
            re.search(r"sqlite-autoconf-\d", script),
            "the older build must not hardcode a SQLite release",
        )

    def test_the_build_script_verifies_each_archive_before_extracting(
        self,
    ) -> None:
        script = BUILD_SCRIPT_PATH.read_text(encoding="utf-8")
        self.assertIn('verify="verify-archive"', script)
        self.assertIn('verify="old-verify-archive"', script)
        download_at = script.find("curl -fsSL")
        verify_at = script.find('"$python" "$checker" "$verify"')
        extract_at = script.find("tar -xzf")
        self.assertNotEqual(download_at, -1)
        self.assertNotEqual(verify_at, -1)
        self.assertNotEqual(extract_at, -1)
        self.assertLess(
            download_at,
            verify_at,
            "the digest is verified before the archive is downloaded",
        )
        self.assertLess(
            verify_at,
            extract_at,
            "the archive is extracted before its digest is verified",
        )

    def test_the_end_to_end_stack_carries_the_older_library(self) -> None:
        text = (REPO_ROOT / "environment" / "Dockerfile").read_text(
            encoding="utf-8"
        )
        builder = [
            stage for stage in stages(text) if "AS sqlite-builder" in stage
        ]
        self.assertEqual(len(builder), 1)
        self.assertIn("old /opt/sqlite-old", builder[0])
        produced = final_stage(text)
        self.assertRegex(
            produced,
            r"COPY --from=sqlite-builder /opt/sqlite-old/lib/"
            r"libsqlite3\.so\* /opt/forgel-e2e/sqlite-old/lib/",
        )
        self.assertIn(
            "LD_LIBRARY_PATH=/opt/forgel-e2e/sqlite-old/lib", produced
        )
        self.assertIn("sqlite_version.py old-check", produced)

    def test_the_engine_image_does_not_carry_the_older_library(self) -> None:
        text = (REPO_ROOT / "Dockerfile").read_text(encoding="utf-8")
        self.assertNotIn("sqlite-old", text)
        self.assertNotIn("forgel-e2e", text)

    def test_each_image_installs_the_compiled_library_in_the_produced_image(
        self,
    ) -> None:
        for label, text in self.definitions.items():
            with self.subTest(image=label):
                produced = final_stage(text)
                self.assertRegex(
                    produced,
                    r"COPY --from=sqlite-builder /opt/sqlite/lib/"
                    r"libsqlite3\.so\*",
                )
                self.assertIn("ldconfig", produced)

    def test_each_image_verifies_the_version_its_runtime_loads(self) -> None:
        for label, text in self.definitions.items():
            with self.subTest(image=label):
                produced = final_stage(text)
                copy_at = produced.find("libsqlite3.so*")
                query_at = produced.find("sqlite3.sqlite_version")
                check_at = produced.find("sqlite_version.py check")
                self.assertNotEqual(copy_at, -1)
                self.assertNotEqual(query_at, -1)
                self.assertNotEqual(check_at, -1)
                self.assertLess(
                    copy_at,
                    check_at,
                    "the version is checked before the compiled library is "
                    "installed",
                )
                self.assertLess(
                    query_at,
                    check_at,
                    "the version check does not observe the runtime",
                )

    def test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime(
        self,
    ) -> None:
        for label, text in self.definitions.items():
            with self.subTest(image=label):
                produced = final_stage(text)
                self.assertNotIn("build-essential", produced)
                self.assertNotIn("sqlite-autoconf", produced)
                self.assertNotIn("./configure", produced)
                self.assertNotIn("make install", produced)

    def test_each_image_pins_the_shared_version(self) -> None:
        pinned = self.checker.PINNED_VERSION
        minimum = self.checker.parse_version(self.checker.MINIMUM_VERSION)
        declared: dict[str, set[str]] = {}
        for label, text in self.definitions.items():
            versions = set(EXPLICIT_PIN.findall(text))
            versions |= {
                version_from_source_id(number)
                for number in ARCHIVE_PIN.findall(text)
            }
            declared[label] = versions
            with self.subTest(image=label):
                for version in versions:
                    self.assertEqual(
                        version,
                        pinned,
                        f"the {label} pins {version}, not the shared {pinned}",
                    )
                    self.assertGreaterEqual(
                        self.checker.parse_version(version), minimum
                    )
                self.assertIn(
                    "sqlite_version.py",
                    text,
                    f"the {label} does not take its pin from the shared file",
                )
                self.assertIn("build_sqlite.sh", text)
        self.assertEqual(
            set().union(*declared.values()),
            set(),
            "an image hardcodes a SQLite release instead of the shared pin",
        )


class BuildScriptDigestTest(unittest.TestCase):
    def setUp(self) -> None:
        self.checker = load_checker()

    def test_each_build_stops_when_the_downloaded_archive_does_not_match(
        self,
    ) -> None:
        for variant, recorded in (
            ("pinned", self.checker.PINNED_SHA256),
            ("old", self.checker.OLD_SHA256),
        ):
            with self.subTest(variant=variant):
                with tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    stub = root / "bin"
                    stub.mkdir()
                    curl = stub / "curl"
                    curl.write_text(
                        "#!/bin/sh\n"
                        "for last do :; done\n"
                        "printf 'tampered sqlite source archive' > \"$last\"\n",
                        encoding="utf-8",
                    )
                    curl.chmod(0o755)
                    prefix = root / "prefix"
                    environment = dict(os.environ)
                    environment["PATH"] = (
                        str(stub)
                        + os.pathsep
                        + environment.get("PATH", "")
                    )
                    environment["PYTHON"] = sys.executable
                    completed = subprocess.run(
                        [
                            "sh",
                            str(BUILD_SCRIPT_PATH),
                            variant,
                            str(prefix),
                        ],
                        cwd=str(REPO_ROOT),
                        env=environment,
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    self.assertNotEqual(completed.returncode, 0)
                    self.assertIn(
                        "sqlite source archive digest check failed",
                        completed.stderr,
                    )
                    self.assertIn("found sha256", completed.stderr)
                    self.assertIn(
                        f"expected sha256 {recorded}", completed.stderr
                    )
                    self.assertFalse(
                        prefix.exists(),
                        "the build compiled an archive with a wrong digest",
                    )


def dockerignore_patterns(path: Path) -> list[str]:
    if not path.is_file():
        return []
    patterns: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            patterns.append(line)
    return patterns


def _matches_ignore(relative: str, pattern: str) -> bool:
    body = pattern[1:] if pattern.startswith("!") else pattern
    body = body.strip("/")
    if not body:
        return False
    parts = relative.split("/")
    if "/" in body:
        candidates = [
            "/".join(parts[:index]) for index in range(1, len(parts) + 1)
        ]
        return any(fnmatchcase(candidate, body) for candidate in candidates)
    return any(fnmatchcase(part, body) for part in parts)


def dockerignore_excludes(relative: str, patterns: list[str]) -> bool:
    excluded = False
    for pattern in patterns:
        if _matches_ignore(relative, pattern):
            excluded = not pattern.startswith("!")
    return excluded


def context_source_present(
    root: Path, source: str, patterns: list[str]
) -> bool:
    path = root / source
    if not path.exists():
        return False
    if path.is_dir():
        return any(
            candidate.is_file()
            and not dockerignore_excludes(
                candidate.relative_to(root).as_posix(), patterns
            )
            for candidate in path.rglob("*")
        )
    return not dockerignore_excludes(Path(source).as_posix(), patterns)


def missing_image_copy_sources(
    text: str, root: Path, patterns: list[str]
) -> list[str]:
    missing: list[str] = []
    for flags, paths in copy_instructions(text):
        if any(flag.startswith("--from=") for flag in flags):
            continue
        for source in paths[:-1]:
            if not context_source_present(root, source, patterns):
                missing.append(source)
    return missing


class ImageBuildContextTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = (REPO_ROOT / "Dockerfile").read_text(encoding="utf-8")
        self.patterns = dockerignore_patterns(
            REPO_ROOT / ".dockerignore"
        )

    def test_the_image_build_context_carries_every_image_copy_source(
        self,
    ) -> None:
        self.assertEqual(
            missing_image_copy_sources(
                self.text, REPO_ROOT, self.patterns
            ),
            [],
        )
        for source in (
            "environment/sqlite_version.py",
            "environment/build_sqlite.sh",
            "docker/entrypoint.sh",
        ):
            with self.subTest(source=source):
                self.assertTrue(
                    context_source_present(REPO_ROOT, source, self.patterns),
                    source,
                )

    def test_a_missing_or_excluded_copy_source_is_reported(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "present.txt").write_text("ok", encoding="utf-8")
            (root / "excluded.txt").write_text("excluded", encoding="utf-8")
            (root / "src").mkdir()
            (root / "src" / "app.py").write_text("app", encoding="utf-8")
            text = (
                "FROM scratch\n"
                "COPY present.txt missing.txt excluded.txt /app/\n"
                "COPY src /app/src\n"
            )
            self.assertEqual(
                missing_image_copy_sources(text, root, ["excluded.txt"]),
                ["missing.txt", "excluded.txt"],
            )
            self.assertEqual(
                missing_image_copy_sources(text, root, ["src"]),
                ["missing.txt", "src"],
            )


class ImageEntrypointTest(unittest.TestCase):
    def test_container_arguments_are_forgel_subcommands(self) -> None:
        script = (REPO_ROOT / "docker" / "entrypoint.sh").read_text(
            encoding="utf-8"
        )
        self.assertIn("chown -R 10001:10001", script)
        self.assertIn('--clear-groups forgel "$@"', script)
        self.assertIn('exec forgel "$@"', script)

    def test_the_image_and_local_compose_share_the_runtime_layout(self) -> None:
        dockerfile = (REPO_ROOT / "Dockerfile").read_text(encoding="utf-8")
        self.assertIn(
            "COPY docker/entrypoint.sh /usr/local/bin/forgel-entrypoint",
            dockerfile,
        )
        self.assertIn('ENTRYPOINT ["forgel-entrypoint"]', dockerfile)
        self.assertIn("groupadd --gid 10001 forgel", dockerfile)
        self.assertIn("useradd --uid 10001", dockerfile)
        local = (REPO_ROOT / "compose.yaml").read_text(encoding="utf-8")
        self.assertIn("build: .", local)
        self.assertNotIn("telegram", local.lower())


if __name__ == "__main__":
    unittest.main()
