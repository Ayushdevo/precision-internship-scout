import contextlib
import io
import json
import unittest
from scoring import rank_matches, summarize_requirement_gaps
from scout_cli import main

class GapSummaryTests(unittest.TestCase):
    def test_counts_each_requirement_at_most_once_per_listing(self):
        jobs=[{"requirements":["Python","RUST","rust"]},{"requirements":["Rust","SQL"]}]
        result=summarize_requirement_gaps(rank_matches(jobs,"Python"))
        self.assertEqual(result["listings_assessed"],2)
        self.assertEqual(result["unverified_requirements"],[{"requirement":"RUST","listings":2},{"requirement":"SQL","listings":1}])
        self.assertNotIn("Python",str(result["unverified_requirements"]))
    def test_cli_marks_demo_results_unverified_and_applies_filters(self):
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(main(["--gap-summary","--query","nonexistent role"]),0)
        parsed=json.loads(buf.getvalue())
        self.assertEqual(parsed["listings_assessed"],0)
        self.assertFalse(parsed["verified"])
        self.assertEqual(parsed["source_type"],"demo")
