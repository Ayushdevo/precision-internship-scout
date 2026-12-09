import csv
from io import StringIO

from scout_cli import main


def test_offline_csv_reports_demo_provenance_and_no_private_text(capsys):
    assert main(["--query", "Quant", "--skills", "Python, PRIVATE_TEST_MARKER"]) == 0
    output = capsys.readouterr().out
    rows = list(csv.DictReader(StringIO(output)))
    assert len(rows) == 1
    assert rows[0]["source_type"] == "demo"
    assert rows[0]["verified"] == "False"
    assert rows[0]["keyword_coverage_percent"] == "17"
    assert "PRIVATE_TEST_MARKER" not in output


def test_offline_csv_preserves_header_for_an_empty_search(capsys):
    main(["--query", "unobtainium"])
    reader = csv.DictReader(StringIO(capsys.readouterr().out))
    assert list(reader) == []
    assert "company" in reader.fieldnames


def test_coverage_filter_includes_exact_boundary(capsys):
    main(["--query", "Quant", "--skills", "Python", "--min-coverage", "17"])
    assert len(list(csv.DictReader(StringIO(capsys.readouterr().out)))) == 1
    main(["--query", "Quant", "--skills", "Python", "--min-coverage", "18"])
    assert not list(csv.DictReader(StringIO(capsys.readouterr().out)))


def test_coverage_filter_rejects_out_of_range_values(capsys):
    import pytest
    with pytest.raises(SystemExit, match="2"):
        main(["--min-coverage", "101"])
    assert "between 0 and 100" in capsys.readouterr().err
