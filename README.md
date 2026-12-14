# Precision Internship Scout

A Streamlit demonstration that searches three illustrative job listings and compares
their requirement keywords with a supplied skills profile and resume. An optional
FastMCP adapter exposes the same local sample data as a tool.

## Data provenance

These listings and careers links are **not verified current vacancies**. Keyword
coverage is not a hiring probability. The app does not submit applications and does
not use an LLM or autonomous agents. No API key is required.

## Run locally

Use Python 3.11 or newer:

```bash
git clone https://github.com/Ayushdevo/precision-internship-scout.git
cd precision-internship-scout
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

To expose the sample source over MCP, run `python mcp_server.py`.

Resume processing occurs in the Streamlit server process. When deployed remotely,
the uploaded resume is sent to that server; it does not remain on the browser device.
The app does not intentionally write uploaded resumes to disk.

## Tests and result handling

```bash
python -m pip install pytest
python -m pytest -q
```

Tests cover filters, keyword boundaries and score arithmetic, uploaded resume parsing,
escaped card rendering, CSV exports, and Streamlit search/rerun behavior. GitHub Actions
runs them on Python 3.11 and 3.12. Sample resumes are opt-in. Uploads accept UTF-8 TXT
or text-based PDF up to 2 MB; scanned PDFs need OCR before uploading. Search results
persist while editing a profile and clear when the search keyword changes. CSV exports
include listing provenance and matched requirements, but exclude uploaded resume text. Both the dashboard and CSV show the highest keyword coverage first, preserving sample order when scores tie.

### Offline CSV demo

```sh
python scout_cli.py --query Quant --skills "Python, PyTorch" > results.csv
```

The CSV contains illustrative sample listings, not confirmed job openings. It shows keyword coverage and its supporting requirement labels, not a hiring prediction or the supplied skills text.

Use `--min-coverage 30` to show only samples with at least 30% keyword overlap.

Use `--resume ./resume.txt` or a text-based PDF to add local evidence. Do not pass private résumé content as a shell argument. Neither résumé nor skill text is exported.
