"""Deterministic keyword coverage, not a hiring prediction."""
import re
from dataclasses import dataclass
from collections.abc import Sequence
from unicodedata import normalize


def normalize_requirements(requirements: list) -> list[str]:
    """Preserve the first nonempty label, ignoring case/spacing duplicates."""
    if isinstance(requirements, (str, bytes)) or not isinstance(requirements, Sequence):
        raise ValueError("Job requirements must be a sequence of labels")
    unique_requirements = []
    seen = set()
    for requirement in requirements:
        if not isinstance(requirement, str):
            continue
        label = " ".join(requirement.split())
        key = " ".join(normalize("NFKC", label).casefold().split())
        if label and key not in seen:
            seen.add(key)
            unique_requirements.append(label)
    return unique_requirements


def compute_dynamic_match(requirements: list, profile_text: str, default_score: int = 0) -> tuple:
    requirements = normalize_requirements(requirements)
    if not isinstance(profile_text, str):
        raise ValueError("Profile evidence must be text")
    profile_text = re.sub(r"\s+", " ", normalize("NFKC", profile_text)).casefold()
    if not profile_text.strip():
        return 0, [], requirements
    matched, missing = [], []
    for req in requirements:
        pattern = r"(?<![\w+#])" + re.escape(" ".join(normalize("NFKC", req).casefold().split())) + r"(?![\w+#])"
        (matched if re.search(pattern, profile_text) else missing).append(req)
    if not requirements:
        return 0, [], []
    return round(100 * len(matched) / len(requirements)), matched, missing


def build_profile_text(skills: str, resume: str) -> str:
    """Only supplied skill evidence and resume text participate in scoring."""
    if not all(isinstance(source, str) for source in (skills, resume)):
        raise ValueError("Skills and resume evidence must be text")
    sources = [source for source in (skills, resume) if source]
    # A phrase should never be assembled from two different evidence fields.
    return "\n|\n".join(sources)


@dataclass(frozen=True)
class JobAssessment:
    job: dict
    score: int
    matched: list[str]
    missing: list[str]


def rank_matches(jobs: list[dict], profile_text: str, *, min_coverage: int = 0) -> list[JobAssessment]:
    """Rank by the same rounded score users see, preserving source order for ties."""
    if isinstance(min_coverage, bool) or not isinstance(min_coverage, int) or not 0 <= min_coverage <= 100:
        raise ValueError("min_coverage must be an integer from 0 to 100")
    assessments = []
    for job in jobs:
        score, matched, missing = compute_dynamic_match(job["requirements"], profile_text)
        if score >= min_coverage:
            assessments.append(JobAssessment(job, score, matched, missing))
    return sorted(assessments, key=lambda result: -result.score)


def summarize_requirement_gaps(assessments: list[JobAssessment]) -> dict:
    """Count listing-level unverified requirements; not a hiring prediction."""
    counts = {}
    for assessment in assessments:
        for label in normalize_requirements(assessment.missing):
            key = " ".join(normalize("NFKC", label).casefold().split())
            entry = counts.setdefault(key, {"requirement": label, "listings": 0})
            entry["listings"] += 1
    return {
        "listings_assessed": len(assessments),
        "unverified_requirements": sorted(counts.values(), key=lambda entry: (-entry["listings"], entry["requirement"].casefold())),
        "note": "Keyword evidence only; unverified requirements do not imply absent skills.",
    }

