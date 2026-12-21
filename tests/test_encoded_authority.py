import unittest
from rendering import safe_careers_url

class EncodedAuthorityTests(unittest.TestCase):
    def test_ambiguous_authorities_are_not_rendered_as_links(self):
        for url in ("https://%65xample.com", "https://example.com%40other.com", "https://example.com:"):
            self.assertIsNone(safe_careers_url(url))
        self.assertEqual(safe_careers_url("https://example.com:443/jobs%20open"),"https://example.com:443/jobs%20open")
