import json
from pathlib import Path
from unicodedata import normalize

from rendering import safe_careers_url

MAX_LISTING_BYTES = 2 * 1024 * 1024


def _unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Listing JSON contains a duplicate object field")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError("Listing JSON contains a nonfinite number")


def load_local_jobs(path: Path) -> list[dict]:
    """Read bounded, user-provided listings; no claim of live verification."""
    with Path(path).open("rb") as stream:
        raw = stream.read(MAX_LISTING_BYTES + 1)
    if len(raw) > MAX_LISTING_BYTES:
        raise ValueError("Listing file exceeds 2 MiB")
    try:
        records = json.loads(raw, object_pairs_hook=_unique_fields, parse_constant=_reject_constant)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise ValueError("Listing file must contain valid, unambiguous JSON") from exc
    stack = [(records, 0)]
    while stack:
        value, depth = stack.pop()
        if depth > 20:
            raise ValueError("Listing file must contain valid, unambiguous JSON (nesting limit exceeded)")
        if isinstance(value, dict):
            stack.extend((item, depth + 1) for item in value.values())
        elif isinstance(value, list):
            stack.extend((item, depth + 1) for item in value)
    if not isinstance(records, list):
        raise ValueError("Listing JSON must contain an array")
    jobs = []
    for number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"Listing {number} must be an object")
        for field in ("title", "company", "location"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                raise ValueError(f"Listing {number} requires nonempty {field}")
        requirements = record.get("requirements")
        if not isinstance(requirements, list) or not all(isinstance(item, str) and item.strip() for item in requirements):
            raise ValueError(f"Listing {number} requires an array of nonempty requirement labels")
        link = record.get("target_link")
        if safe_careers_url(link) is None:
            raise ValueError(f"Listing {number} requires a valid HTTPS careers link")
        jobs.append({key: record[key] for key in ("title", "company", "location", "requirements", "target_link")})
        jobs[-1].update(source_type="local", verified=False)
    return jobs


def filter_jobs(jobs: list[dict], role_keyword: str) -> list[dict]:
    terms = normalize_query(role_keyword).split()
    return [job for job in jobs if all(
        any(term in normalize_query(value)
            for value in [job["title"], job["company"], job["location"], *job["requirements"]])
        for term in terms
    )]


def normalize_query(value: str) -> str:
    return " ".join(normalize("NFKC", value).split()).casefold()


def fetch_vetted_jobs(role_keyword: str) -> list:
    """Search illustrative sample listings, not verified current openings.

    Empty keywords return all samples; unmatched keywords return an empty list.
    """
    # Curated premium mock listings representing high-signal target pipelines
    mock_jobs = [
        {
            "title": "Research Intern, AI Engineering (2026)",
            "company": "Google DeepMind",
            "location": "London, UK / Mountain View, CA",
            "requirements": [
                "Python",
                "PyTorch",
                "JAX",
                "Transformers",
                "Strong mathematical foundation",
                "Publication record or contribution to open-source AI projects"
            ],
            "target_link": "https://deepmind.google/careers"
        },
        {
            "title": "Quantitative AI Research Intern (2026)",
            "company": "QuantLabs",
            "location": "New York, NY",
            "requirements": [
                "Python",
                "C++",
                "PyTorch",
                "Time-series forecasting",
                "High-performance computing",
                "Stochastic calculus"
            ],
            "target_link": "https://quantlabs.com/careers"
        },
        {
            "title": "AI Platform Engineer Intern (2026)",
            "company": "TechScale AI",
            "location": "San Francisco, CA",
            "requirements": [
                "Python",
                "Docker",
                "vLLM",
                "RAG",
                "LangChain",
                "Vector Databases",
                "API design and microservices"
            ],
            "target_link": "https://techscale.ai/careers"
        }
    ]
    
    for job in mock_jobs:
        job["source_type"] = "demo"
        job["verified"] = False
    return filter_jobs(mock_jobs, role_keyword)
