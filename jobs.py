from unicodedata import normalize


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
    if not role_keyword:
        return mock_jobs

    terms = normalize_query(role_keyword).split()
    filtered_jobs = []
    for job in mock_jobs:
        fields = [job["title"], job["company"], job["location"], *job["requirements"]]
        searchable = [normalize_query(value) for value in fields]
        if all(any(term in value for value in searchable) for term in terms):
            filtered_jobs.append(job)

    return filtered_jobs
