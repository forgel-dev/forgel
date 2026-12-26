from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any

from forgel import deploy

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


class DeployContextTest(unittest.TestCase):
    def test_the_deploy_build_context_carries_every_image_copy_source(
        self,
    ) -> None:
        text = (REPO_ROOT / "Dockerfile").read_text(encoding="utf-8")
        files = deploy._context_files()
        self.assertIn("context/environment/sqlite_version.py", files)
        self.assertIn("context/environment/build_sqlite.sh", files)
        for flags, paths in copy_instructions(text):
            if any(flag.startswith("--from=") for flag in flags):
                continue
            for source in paths[:-1]:
                with self.subTest(source=source):
                    if source in {"src", "registry", "jurisdiction"}:
                        self.assertTrue(
                            any(
                                key.startswith(f"context/{source}/")
                                for key in files
                            ),
                            source,
                        )
                        continue
                    self.assertIn(f"context/{source}", files)


if __name__ == "__main__":
    unittest.main()
