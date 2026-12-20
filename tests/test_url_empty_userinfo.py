import unittest
from rendering import safe_careers_url


class CareersUrlUserinfoTest(unittest.TestCase):
    def test_invisible_marks_and_empty_userinfo_are_not_exported(self):
        for url in ('https://@example.com/jobs', 'https://:@example.com/jobs',
                    'https://example.com/\u200bjobs', 'https://example.com/\x85jobs'):
            with self.subTest(url=url):
                self.assertIsNone(safe_careers_url(url))

    def test_normal_https_link_is_preserved(self):
        self.assertEqual(safe_careers_url('https://example.com/jobs?a=1'), 'https://example.com/jobs?a=1')
