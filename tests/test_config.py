from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from forgel.project_config import (
    ConfigError,
    e2e_enabled,
    load_project_config,
    render_project_config,
)


class ProjectConfigTest(unittest.TestCase):
    def test_render_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "forgel.toml"
            path.write_text(
                render_project_config(
                    "demo",
                    "hello-web@0.1.0",
                    qa_runtime="docker",
                    jurisdiction_pack="eu",
                ),
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            self.assertIsNotNone(config)
            assert config is not None
            self.assertEqual(config.name, "demo")
            self.assertEqual(config.recipe, "hello-web@0.1.0")
            self.assertEqual(config.qa.runtime, "docker")
            self.assertEqual(config.jurisdiction.pack, "eu")
            self.assertEqual(config.budget.per_feature_usd, 10.0)
            self.assertEqual(config.budget.per_project_usd, 300.0)
            self.assertFalse(config.release.auto_patch)
            self.assertFalse(config.release.propose_minor)
            self.assertTrue(config.simplicity.enabled)
            self.assertEqual(config.simplicity.max_added_lines, 400)
            self.assertTrue(config.refactoring.enabled)
            self.assertEqual(config.refactoring.budget_percent, 10)
            self.assertEqual(config.models.context_window, 1_000_000)
            self.assertTrue(config.e2e.enabled)

    def test_e2e_is_enabled_by_default_and_can_be_disabled(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                render_project_config("demo"), encoding="utf-8"
            )
            self.assertTrue(e2e_enabled(Path(tmp)))
            (Path(tmp) / "forgel.toml").write_text(
                render_project_config("demo", e2e_enabled=False),
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            assert config is not None
            self.assertFalse(config.e2e.enabled)
            self.assertFalse(e2e_enabled(Path(tmp)))

    def test_e2e_flag_rejects_a_non_boolean(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                '[e2e]\nenabled = "no"\n', encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_context_window_is_configurable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                render_project_config("demo", model_context_window=32768),
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            assert config is not None
            self.assertEqual(config.models.context_window, 32768)

    def test_peak_policy_is_configurable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                render_project_config("demo", model_peak_policy="always"),
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            assert config is not None
            self.assertEqual(config.models.peak_policy, "always")

    def test_invalid_peak_policy_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                '[models]\npeak_policy = "sometimes"\n', encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_invalid_context_window_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                "[models]\ncontext_window = 1000\n", encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))
            (Path(tmp) / "forgel.toml").write_text(
                '[models]\ncontext_window = "big"\n', encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(load_project_config(Path(tmp)))

    def test_invalid_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                '[qa]\nruntime = "bogus"\n', encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_invalid_toml(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text("[qa\n", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_negative_budget(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                "[budget]\nper_feature_usd = -1\n", encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_release_flags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                "[release]\nauto_patch = true\npropose_minor = true\n",
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            self.assertIsNotNone(config)
            assert config is not None
            self.assertTrue(config.release.auto_patch)
            self.assertTrue(config.release.propose_minor)

    def test_release_flags_must_be_boolean(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                '[release]\nauto_patch = "yes"\n', encoding="utf-8"
            )
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_simplicity_overrides(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                "[simplicity]\nenabled = false\nmax_added_lines = 50\n",
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            self.assertIsNotNone(config)
            assert config is not None
            self.assertFalse(config.simplicity.enabled)
            self.assertEqual(config.simplicity.max_added_lines, 50)

    def test_git_defaults_and_overrides(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "forgel.toml"
            path.write_text(render_project_config("demo"), encoding="utf-8")
            config = load_project_config(Path(tmp))
            assert config is not None
            self.assertEqual(config.git.provider, "github")
            self.assertEqual(config.git.auth, "auto")
            self.assertEqual(config.git.base_branch, "main")
            self.assertEqual(config.git.merge, "auto")
            self.assertTrue(config.git.require_ci)
            self.assertTrue(config.git.draft_pr)

            path.write_text(
                "[git]\nmerge = \"human\"\nrequire_ci = false\n"
                "auth = \"pat\"\nbase_branch = \"develop\"\n",
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            assert config is not None
            self.assertEqual(config.git.merge, "human")
            self.assertFalse(config.git.require_ci)
            self.assertEqual(config.git.auth, "pat")
            self.assertEqual(config.git.base_branch, "develop")

    def test_invalid_git_values(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "forgel.toml"
            path.write_text("[git]\nmerge = \"sometimes\"\n", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))
            path.write_text("[git]\nauth = \"magic\"\n", encoding="utf-8")
            with self.assertRaises(ConfigError):
                load_project_config(Path(tmp))

    def test_refactoring_overrides(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "forgel.toml").write_text(
                "[refactoring]\nenabled = false\nbudget_percent = 0\n",
                encoding="utf-8",
            )
            config = load_project_config(Path(tmp))
            self.assertIsNotNone(config)
            assert config is not None
            self.assertFalse(config.refactoring.enabled)
            self.assertEqual(config.refactoring.budget_percent, 0)


if __name__ == "__main__":
    unittest.main()
