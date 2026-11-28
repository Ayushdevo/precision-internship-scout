"""Reject ambiguous authorities while permitting encoded URL paths."""
from rendering import safe_careers_url


def test_percent_encoded_host_is_rejected():
    assert safe_careers_url("https://%65xample.com/jobs") is None
    assert safe_careers_url("https://example.com%2eattacker.test/jobs") is None


def test_encoded_path_remains_valid():
    url = "https://example.com/jobs/AI%20intern"
    assert safe_careers_url(url) == url
