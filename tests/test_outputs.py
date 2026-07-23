import json
from pathlib import Path


def load_report():
    """Load and parse the generated JSON report."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json was not created"

    try:
        return json.loads(report_path.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("report.json is not valid JSON") from exc


def test_total_requests():
    """Success criterion 1: report total_requests equals 6."""
    report = load_report()
    assert report.get("total_requests") == 6


def test_unique_ips():
    """Success criterion 2: report unique_ips equals 3."""
    report = load_report()
    assert report.get("unique_ips") == 3


def test_top_path():
    """Success criterion 3: report top_path equals /index.html."""
    report = load_report()
    assert report.get("top_path") == "/index.html"
