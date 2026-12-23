import unittest
from scoring import compute_dynamic_match, build_profile_text

class ProfileEvidenceTests(unittest.TestCase):
    def test_nontext_evidence_is_not_coerced_into_skills(self):
        for malformed in (None, True, 42, ["Python"], {"SQL": True}):
            with self.subTest(malformed=malformed):
                with self.assertRaisesRegex(ValueError, "evidence must be text"):
                    compute_dynamic_match(["Python"], malformed)
                with self.assertRaisesRegex(ValueError, "evidence must be text"):
                    build_profile_text("Python", malformed)

    def test_empty_and_separate_evidence_sources(self):
        self.assertEqual(compute_dynamic_match(["machine learning"], build_profile_text("machine", "learning"))[0], 0)
        self.assertEqual(compute_dynamic_match(["Python"], build_profile_text("", ""))[0], 0)
