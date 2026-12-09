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
