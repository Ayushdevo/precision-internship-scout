"""Search and score illustrative internship samples without starting Streamlit."""
import argparse
import sys

from exports import export_matches_csv
from jobs import fetch_vetted_jobs
from scoring import build_profile_text, compute_dynamic_match


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--query", default="", help="Search titles, companies, locations, and requirements")
    parser.add_argument("--skills", default="", help="Local skill text for keyword coverage")
    parser.add_argument("--min-coverage", type=int, default=0, help="Keep samples at or above this keyword coverage percentage")
    args = parser.parse_args(argv)
    if not 0 <= args.min_coverage <= 100:
        parser.error("--min-coverage must be between 0 and 100")
    profile = build_profile_text(args.skills, "")
    jobs = fetch_vetted_jobs(args.query)
    if args.min_coverage:
        jobs = [job for job in jobs if compute_dynamic_match(job["requirements"], profile)[0] >= args.min_coverage]
    sys.stdout.write(export_matches_csv(jobs, profile))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
