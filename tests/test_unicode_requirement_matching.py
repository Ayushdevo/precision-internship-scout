import unittest
from scoring import compute_dynamic_match, normalize_requirements

class UnicodeRequirementTests(unittest.TestCase):
    def test_compatibility_spaces_are_collapsed_before_matching(self):
        # U+00A8 (spacing diaeresis) expands to SPACE + combining diaeresis.
        label = "skill \u00a8"
        normalized = "skill \u0308"
        self.assertEqual(len(normalize_requirements([label, normalized])), 1)
        self.assertEqual(compute_dynamic_match([label], normalized)[0], 100)
