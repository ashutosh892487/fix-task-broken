from pathlib import Path
import json

def test_report_exists():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    with open(path) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json is not a JSON object"

def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["total_requests"] == 6, f"expected total_requests=6, got {data['total_requests']}"

def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["unique_ips"] == 3, f"expected unique_ips=3, got {data['unique_ips']}"

def test_top_path():
    """Criterion 4: top_path is the most frequently requested path in the log."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data["top_path"] == "/index.html", f"expected top_path=/index.html, got {data['top_path']}"