import unittest

from scoring import compute_dynamic_match, normalize_requirements


class CompatibilityKeywordTests(unittest.TestCase):
    def test_fullwidth_requirements_do_not_inflate_coverage_denominator(self):
        self.assertEqual(normalize_requirements(["Python", "Ｐｙｔｈｏｎ", "PyTorch"]),
                         ["Python", "PyTorch"])

    def test_compatibility_forms_match_without_matching_substrings(self):
        score, matched, missing = compute_dynamic_match(["Python", "C++", "R"], "Ｐｙｔｈｏｎ Ｃ＋＋ Rust")
        self.assertEqual((score, matched, missing), (67, ["Python", "C++"], ["R"]))
