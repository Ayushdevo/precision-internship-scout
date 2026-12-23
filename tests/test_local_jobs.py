import contextlib
import csv
import io
import json
from pathlib import Path
import tempfile
import unittest
from jobs import load_local_jobs, MAX_LISTING_BYTES
from scout_cli import main

class LocalJobsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "jobs.json"
        self.job = dict(title="Machine Learning Intern", company="Example", location="Remote",
                        requirements=["Python", "SQL"], target_link="https://example.com/jobs",
                        source_type="verified", verified=True)
    def save(self, records):
        self.path.write_text(json.dumps(records), encoding="utf-8")
    def test_import_never_trusts_provenance_and_cli_filters(self):
        self.save([self.job, {**self.job, "title": "Backend Intern"}])
        self.assertEqual(load_local_jobs(self.path)[0]["source_type"], "local")
        self.assertIs(load_local_jobs(self.path)[0]["verified"], False)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["--jobs-json", str(self.path), "--query", "learning", "--skills", "Python"]), 0)
        rows = list(csv.DictReader(io.StringIO(output.getvalue())))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["keyword_coverage_percent"], "50")
        self.assertEqual(rows[0]["verified"], "False")
    def test_invalid_schema_and_oversized_input(self):
        for records in ({}, [None], [{**self.job, "requirements": "Python"}],
                        [{**self.job, "target_link": "javascript:alert(1)"}],
                        [{**self.job, "location": " "}]):
            self.save(records)
            with self.assertRaises(ValueError):
                load_local_jobs(self.path)
        self.path.write_bytes(b" " * (MAX_LISTING_BYTES + 1))
        with self.assertRaisesRegex(ValueError, "2 MiB"):
            load_local_jobs(self.path)
