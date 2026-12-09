"""Search and score illustrative internship samples without starting Streamlit."""
import argparse
import sys

from exports import export_matches_csv
from jobs import fetch_vetted_jobs
from scoring import build_profile_text


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--query", default="", help="Search titles, companies, locations, and requirements")
    parser.add_argument("--skills", default="", help="Local skill text for keyword coverage")
    args = parser.parse_args(argv)
    profile = build_profile_text(args.skills, "")
    sys.stdout.write(export_matches_csv(fetch_vetted_jobs(args.query), profile))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
