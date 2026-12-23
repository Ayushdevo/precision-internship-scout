import unittest
from io import BytesIO
from resume import extract_resume_text

class FailingUpload(BytesIO):
    name = "resume.txt"
    def read(self, *args):
        super().read(1)
        raise OSError("upload interrupted")

class ResumeStreamFailures(unittest.TestCase):
    def test_read_failure_restores_cursor(self):
        upload = FailingUpload(b"Python")
        upload.seek(3)
        with self.assertRaisesRegex(ValueError, "Unable to read"):
            extract_resume_text(upload)
        self.assertEqual(upload.tell(), 3)

    def test_inaccessible_stream_has_actionable_error(self):
        file = BytesIO(b"Python")
        file.name = "resume.txt"
        file.close()
        with self.assertRaisesRegex(ValueError, "seekable binary stream"):
            extract_resume_text(file)
