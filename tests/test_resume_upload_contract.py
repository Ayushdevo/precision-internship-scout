import unittest
from io import BytesIO, StringIO
from resume import extract_resume_text

class ResumeUploadContractTests(unittest.TestCase):
    def test_missing_filename(self):
        with self.assertRaisesRegex(ValueError, "filename"):
            extract_resume_text(BytesIO(b"Python"))

    def test_non_binary_stream_restores_position(self):
        stream = StringIO("Python")
        stream.name = "resume.txt"
        stream.seek(2)
        with self.assertRaisesRegex(ValueError, "binary stream"):
            extract_resume_text(stream)
        self.assertEqual(stream.tell(), 2)
