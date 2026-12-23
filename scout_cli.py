"""Search and score illustrative or user-supplied listings without starting Streamlit."""
import argparse
import sys
from pathlib import Path

from exports import export_matches_csv
from jobs import fetch_vetted_jobs, filter_jobs, load_local_jobs
from resume import extract_resume_text
from scoring import build_profile_text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--query", default="", help="Search titles, companies, locations, and requirements")
    parser.add_argument("--skills", default="", help="Local skill text for keyword coverage")
    parser.add_argument("--min-coverage", type=int, default=0, help="Keep samples at or above this keyword coverage percentage")
    parser.add_argument("--resume", type=Path, help="Read a local TXT or PDF without including its text in the CSV")
    parser.add_argument("--jobs-json", type=Path, help="Read local JSON listings; imported listings remain unverified")
    args = parser.parse_args(argv)
    if not 0 <= args.min_coverage <= 100:
        parser.error("--min-coverage must be between 0 and 100")
    resume_text = ""
    if args.resume is not None:
        try:
            with args.resume.open("rb") as resume_file:
                resume_text = extract_resume_text(resume_file)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
    profile = build_profile_text(args.skills, resume_text)
    try:
        jobs = (filter_jobs(load_local_jobs(args.jobs_json), args.query)
                if args.jobs_json is not None else fetch_vetted_jobs(args.query))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    sys.stdout.write(export_matches_csv(jobs, profile, min_coverage=args.min_coverage))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
