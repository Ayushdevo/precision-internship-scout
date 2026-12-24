from pathlib import Path
import tempfile
import unittest
from jobs import load_local_jobs

class LocalJSONBoundaryTests(unittest.TestCase):
    def test_duplicate_fields_nonfinite_constants_and_excessive_nesting_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"jobs.json"
            for raw in ('[{"title":"one","title":"two"}]', '[{"extra":NaN}]', '['*3000+']'*3000):
                path.write_text(raw)
                with self.assertRaisesRegex(ValueError,"unambiguous JSON"):
                    load_local_jobs(path)
