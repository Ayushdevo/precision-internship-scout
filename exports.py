"""Portable export of sample matches without candidate resume content."""
import csv
from unicodedata import category
from io import StringIO
from scoring import JobAssessment, rank_matches
from rendering import safe_careers_url


def _cell(value):
    value = "" if value is None else str(value)
    # Spreadsheet applications may evaluate formula-like CSV cells.
    probe = value.lstrip()
    # Spreadsheet importers may discard invisible format and control marks.
    while probe and category(probe[0]) in {"Cf", "Cc"}:
        probe = probe[1:].lstrip()
    return "'" + value if probe.startswith(("=", "+", "-", "@")) else value


def export_matches_csv(jobs: list[dict], profile_text: str, *, min_coverage: int = 0) -> str:
    return export_assessments_csv(rank_matches(jobs, profile_text, min_coverage=min_coverage))


def export_assessments_csv(assessments: list[JobAssessment]) -> str:
    buffer = StringIO(newline="")
    writer = csv.writer(buffer)
    writer.writerow(["company", "title", "location", "keyword_coverage_percent", "matched_requirements", "missing_requirements", "source_type", "verified", "careers_url"])
    for result in assessments:
        job = result.job
        score, matched, missing = result.score, result.matched, result.missing
        writer.writerow([_cell(value) for value in [job["company"], job["title"], job["location"], score,
            "; ".join(matched), "; ".join(missing), job.get("source_type", "unknown"),
            job.get("verified") is True and job.get("source_type") != "demo",
            safe_careers_url(job.get("target_link"))]])
    return buffer.getvalue()
