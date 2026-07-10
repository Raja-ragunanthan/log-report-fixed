import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Expected values are derived from the fixed input environment/access.log:
# 6 non-empty lines; client IPs 192.168.0.1, 192.168.0.2, 10.0.0.5;
# /index.html requested 3 times, /about.html twice, /api/login once.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _report():
    return json.loads(REPORT.read_text())


def test_report_is_json_object_with_exact_keys():
    """Criterion 1: /app/report.json exists and is a single valid JSON object
    with exactly the keys total_requests, unique_ips and top_path."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _report()
    assert isinstance(data, dict), "report.json is not a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_value():
    """Criterion 2: total_requests is the integer count of requests
    (every non-empty log line is one request)."""
    data = _report()
    assert isinstance(data["total_requests"], int)
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips_value():
    """Criterion 3: unique_ips is the integer count of distinct client IPs."""
    data = _report()
    assert isinstance(data["unique_ips"], int)
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path_value():
    """Criterion 4: top_path is the most-requested path, as a string,
    exactly as written in the request line."""
    data = _report()
    assert isinstance(data["top_path"], str)
    assert data["top_path"] == EXPECTED_TOP_PATH
