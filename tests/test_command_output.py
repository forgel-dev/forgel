from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from forgel import command_output
from forgel.layout import ProjectLayout


class PagingTest(unittest.TestCase):
    def setUp(self) -> None:
        self.body = (
            "BEGIN-MARKER-"
            + "p" * 9_000
            + "-MIDDLE-MARKER-"
            + "q" * 9_000
            + "-TAIL-MARKER"
        )

    def test_pages_together_are_the_complete_output(self) -> None:
        total = command_output.page_count(self.body)
        self.assertGreater(total, 1)
        pages = [
            command_output.page(self.body, number)
            for number in range(1, total + 1)
        ]
        self.assertEqual("".join(pages), self.body)

    def test_the_last_page_carries_the_tail(self) -> None:
        total = command_output.page_count(self.body)
        last = command_output.page(self.body, total)
        self.assertIn("-TAIL-MARKER", last)
        self.assertTrue(last.endswith("-TAIL-MARKER"))
        self.assertNotIn("-TAIL-MARKER", command_output.page(self.body, 1))

    def test_a_page_outside_the_output_is_an_error(self) -> None:
        total = command_output.page_count(self.body)
        with self.assertRaises(ValueError):
            command_output.page(self.body, 0)
        with self.assertRaises(ValueError):
            command_output.page(self.body, total + 1)

    def test_a_shortened_view_names_the_rest_of_the_output(self) -> None:
        total = command_output.page_count(self.body)
        first = command_output.render_page(self.body, 1, source="run.log")
        self.assertIn(f"[page 1 of {total};", first)
        self.assertIn("more output exists", first)
        self.assertIn(f"page {total} carries the tail", first)
        self.assertIn("source: run.log", first)
        last = command_output.render_page(self.body, total)
        self.assertIn(f"[page {total} of {total};", last)
        self.assertNotIn("more output exists", last)
        self.assertIn("-TAIL-MARKER", last)

    def test_an_empty_output_is_one_page(self) -> None:
        self.assertEqual(command_output.page_count(""), 1)
        self.assertEqual(command_output.page("", 1), "")

    def test_the_closing_part_is_whole_when_it_fits_one_page(self) -> None:
        short = "all of a short result"
        self.assertEqual(command_output.closing_part(short), short)
        self.assertFalse(
            command_output.tail_withheld(short, f"material: {short}")
        )

    def test_a_withheld_tail_is_named_with_its_page(self) -> None:
        total = command_output.page_count(self.body)
        first_only = command_output.page(self.body, 1)
        self.assertTrue(command_output.tail_withheld(self.body, first_only))
        self.assertFalse(
            command_output.tail_withheld(
                self.body, command_output.page(self.body, total)
            )
        )
        message = command_output.missing_tail_message(
            role="release audit material",
            kind="failed unit command",
            command="python3 -m unittest",
            exit_code=1,
            output=self.body,
        )
        self.assertIn("missing tail", message)
        self.assertIn(f"tail page {total} of {total}", message)
        self.assertIn("python3 -m unittest", message)


class PreservedArtifactTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.layout = ProjectLayout(root=self.root, kind="legacy")
        self.store = command_output.CommandOutputStore.for_layout(self.layout)
        self.body = (
            "BEGIN-MARKER-"
            + "a" * 20_000
            + "-MIDDLE-MARKER-"
            + "b" * 20_000
            + "-TAIL-MARKER"
        )

    def test_the_artifact_lives_in_the_project_records(self) -> None:
        self.assertEqual(
            self.store.directory,
            self.root / command_output.OUTPUT_DIR,
        )

    def test_a_failed_command_keeps_its_complete_output(self) -> None:
        path = self.store.preserve(
            command="python -m unittest", exit_code=1, output=self.body
        )
        self.assertTrue(path.is_file())
        self.assertEqual(path.read_text(encoding="utf-8"), self.body)
        self.assertEqual(self.store.latest(), path)

    def test_the_artifact_outlives_the_store_that_wrote_it(self) -> None:
        self.store.preserve(
            command="python -m unittest", exit_code=1, output=self.body
        )
        later = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = later.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        self.assertEqual(later.read(artifact), self.body)

    def test_a_successful_long_command_keeps_its_complete_output(self) -> None:
        path = self.store.preserve(
            command="python -m unittest", exit_code=0, output=self.body
        )
        self.assertIsNotNone(path)
        assert path is not None
        self.assertEqual(path.read_text(encoding="utf-8"), self.body)
        last = self.store.page(path, self.store.pages(path))
        self.assertIn("-TAIL-MARKER", last)

    def test_a_successful_long_commands_record_outlives_the_run(self) -> None:
        self.store.preserve(
            command="python -m unittest", exit_code=0, output=self.body
        )
        later = command_output.CommandOutputStore.for_layout(self.layout)
        artifact = later.latest()
        self.assertIsNotNone(artifact)
        assert artifact is not None
        self.assertEqual(later.read(artifact), self.body)
        total = later.pages(artifact)
        self.assertGreater(total, 1)
        pages = [later.page(artifact, number) for number in range(1, total + 1)]
        self.assertEqual("".join(pages), self.body)
        self.assertIn("-TAIL-MARKER", pages[-1])

    def test_a_successful_short_command_leaves_no_record(self) -> None:
        path = self.store.preserve(
            command="python -c pass", exit_code=0, output="ok\n"
        )
        self.assertIsNone(path)
        self.assertEqual(self.store.artifacts(), [])

    def test_a_failed_short_command_is_still_kept(self) -> None:
        path = self.store.preserve(
            command="false", exit_code=1, output="boom\n"
        )
        self.assertIsNotNone(path)
        assert path is not None
        self.assertEqual(self.store.read(path), "boom\n")

    def test_the_tail_is_reachable_page_by_page(self) -> None:
        artifact = self.store.preserve(
            command="python -m unittest", exit_code=1, output=self.body
        )
        total = self.store.pages(artifact)
        self.assertGreater(total, 1)
        pages = [
            self.store.page(artifact, number)
            for number in range(1, total + 1)
        ]
        self.assertEqual("".join(pages), self.body)
        self.assertIn("-TAIL-MARKER", pages[-1])
        rendered = self.store.render(artifact, total)
        self.assertIn("source: " + str(artifact), rendered)
        self.assertIn("-TAIL-MARKER", rendered)

    def test_two_failures_of_one_command_keep_separate_artifacts(self) -> None:
        first = self.store.preserve(
            command="make test", exit_code=2, output="first\n"
        )
        second = self.store.preserve(
            command="make test", exit_code=2, output="second\n"
        )
        self.assertNotEqual(first, second)
        self.assertEqual(len(self.store.artifacts()), 2)
        self.assertEqual(self.store.read(second), "second\n")

    def test_artifacts_are_pruned_to_the_kept_newest(self) -> None:
        with mock.patch.object(command_output, "KEEP_ARTIFACTS", 3):
            for index in range(5):
                self.store.preserve(
                    command=f"make test-{index}",
                    exit_code=1,
                    output=f"run {index}\n",
                )
        kept = self.store.artifacts()
        self.assertEqual(len(kept), 3)
        self.assertEqual(
            [self.store.read(item) for item in kept],
            ["run 2\n", "run 3\n", "run 4\n"],
        )


if __name__ == "__main__":
    unittest.main()
