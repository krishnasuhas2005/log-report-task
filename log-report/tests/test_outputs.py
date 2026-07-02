import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_total_requests_count():
    """Verifies the instruction criterion: 'total_requests: The absolute number of log rows/requests recorded.'"""
    assert REPORT_PATH.exists(), "report.json missing"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "total_requests" in data, "Missing 'total_requests' key"
    assert data["total_requests"] == 6, f"Expected 6 total requests, got {data['total_requests']}"

def test_unique_ips_count():
    """Verifies the instruction criterion: 'unique_ips: The count of unique client IP addresses found.'"""
    assert REPORT_PATH.exists(), "report.json missing"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "unique_ips" in data, "Missing 'unique_ips' key"
    assert data["unique_ips"] == 3, f"Expected 3 unique IPs, got {data['unique_ips']}"

def test_top_popular_path():
    """Verifies the instruction criterion: 'top_path: The single most popular page/URL path queried across all entries.'"""
    assert REPORT_PATH.exists(), "report.json missing"
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "top_path" in data, "Missing 'top_path' key"
    assert data["top_path"] == "/index.html", f"Expected top path to be '/index.html', got {data['top_path']}"