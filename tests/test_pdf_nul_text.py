import io
import unittest
from types import SimpleNamespace
from unittest.mock import patch
from resume import extract_resume_text


class PdfNulTextTest(unittest.TestCase):
    def test_corrupt_extracted_text_is_not_used_for_keyword_scoring(self):
        stream=io.BytesIO(b'fake PDF')
        stream.name='resume.pdf'
        stream.seek(2)
        page=SimpleNamespace(extract_text=lambda:'Python\x00SQL')
        reader=SimpleNamespace(is_encrypted=False,pages=[page])
        with patch('pypdf.PdfReader',return_value=reader),self.assertRaisesRegex(ValueError,'NUL'):
            extract_resume_text(stream)
        self.assertEqual(stream.tell(),2)
