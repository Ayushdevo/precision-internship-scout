import unittest
from scoring import normalize_requirements, compute_dynamic_match

class RequirementsCollectionTests(unittest.TestCase):
    def test_strings_mappings_and_unordered_collections_are_not_labels(self):
        for value in ("Python", b"Python", {"Python": True}, {"Python"}, None):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "sequence"):
                normalize_requirements(value)
        self.assertEqual(compute_dynamic_match(("Python", "SQL"), "SQL"), (50, ["SQL"], ["Python"]))
