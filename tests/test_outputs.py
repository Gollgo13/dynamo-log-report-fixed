import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_report_exists_and_is_valid_json():
    """Verifies success criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.is_file()
    assert isinstance(load_report(), dict)


def test_total_requests():
    """Verifies success criterion 2: total_requests equals the number of log entries."""
    assert load_report()["total_requests"] == 8


def test_unique_ips():
    """Verifies success criterion 3: unique_ips equals the distinct client IP count."""
    assert load_report()["unique_ips"] == 5


def test_status_counts():
    """Verifies success criterion 4: status_counts contains exact HTTP status frequencies."""
    assert load_report()["status_counts"] == {
        "200": 4,
        "201": 1,
        "304": 1,
        "404": 1,
        "500": 1,
    }


def test_path_counts():
    """Verifies success criterion 5: path_counts contains exact request path frequencies."""
    assert load_report()["path_counts"] == {
        "/api/items": 3,
        "/api/items/7": 1,
        "/assets/app.css": 1,
        "/index.html": 2,
        "/missing": 1,
    }


def test_top_path():
    """Verifies success criterion 6: top_path is the lexicographically smallest most-requested path."""
    assert load_report()["top_path"] == "/api/items"
