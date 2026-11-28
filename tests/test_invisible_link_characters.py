"""Invisible formatting controls must not disguise career destinations."""
import pytest
from rendering import safe_careers_url


@pytest.mark.parametrize("mark", ["\u200b", "\u200e", "\u202e", "\ufeff"])
def test_invisible_formatting_mark_in_url_is_rejected(mark):
    assert safe_careers_url("https://example.com/" + mark + "jobs") is None
    assert safe_careers_url("https://exa" + mark + "mple.com/jobs") is None


def test_regular_unicode_path_is_preserved():
    url = "https://example.com/café"
    assert safe_careers_url(url) == url
