import unittest

from forgel import versions


class VersionOrderingTest(unittest.TestCase):
    def test_a_final_release_is_ordered_component_by_component(self) -> None:
        self.assertEqual(versions.compare("1.2.3", "1.2.3"), 0)
        self.assertEqual(versions.compare("1.2.3", "1.2.4"), -1)
        self.assertEqual(versions.compare("1.10.0", "1.9.0"), 1)

    def test_a_leading_marker_and_a_build_suffix_carry_no_order(self) -> None:
        self.assertEqual(versions.compare("v1.2.0", "1.2.0"), 0)
        self.assertEqual(versions.compare("1.2.0+build.7", "1.2.0"), 0)

    def test_a_prerelease_sorts_below_its_final(self) -> None:
        self.assertEqual(versions.compare("1.2.3-alpha.1", "1.2.3"), -1)
        self.assertEqual(versions.compare("1.2.3-rc.9", "1.2.3"), -1)
        self.assertEqual(versions.compare("1.2.3", "1.2.3-alpha.1"), 1)

    def test_the_stages_order_alpha_beta_rc_final(self) -> None:
        ordered = [
            "1.2.3-alpha.9",
            "1.2.3-beta.1",
            "1.2.3-rc.1",
            "1.2.3",
        ]
        self.assertEqual(sorted(ordered, key=versions.key), ordered)

    def test_prerelease_numbers_order_numerically(self) -> None:
        self.assertEqual(
            versions.compare("1.2.3-alpha.2", "1.2.3-alpha.10"), -1
        )

    def test_pep_440_spellings_are_the_same_versions(self) -> None:
        self.assertEqual(versions.compare("1.2.3a4", "1.2.3-alpha.4"), 0)
        self.assertEqual(versions.compare("1.2.3b2", "1.2.3-beta.2"), 0)
        self.assertEqual(versions.compare("1.2.3rc1", "1.2.3-rc.1"), 0)

    def test_trailing_zero_components_compare_equal(self) -> None:
        self.assertEqual(versions.compare("1.2", "1.2.0"), 0)

    def test_an_unreadable_version_has_no_order(self) -> None:
        self.assertIsNone(versions.compare("latest", "1.0.0"))
        self.assertFalse(versions.is_version("latest"))
        self.assertFalse(versions.is_version(""))
        self.assertFalse(versions.is_version(None))

    def test_final_and_prerelease_are_told_apart(self) -> None:
        self.assertTrue(versions.is_final("1.2.3"))
        self.assertFalse(versions.is_final("1.2.3-alpha.1"))
        self.assertTrue(versions.is_prerelease("1.2.3-alpha.1"))
        self.assertFalse(versions.is_prerelease("1.2.3"))

    def test_the_final_a_prerelease_belongs_to_is_named(self) -> None:
        self.assertEqual(versions.final_of("0.3.0-alpha.1"), "0.3.0")
        self.assertEqual(versions.final_of("1.2.3"), "1.2.3")
        self.assertEqual(versions.final_of("nonsense"), "")


if __name__ == "__main__":
    unittest.main()
