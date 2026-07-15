import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")


def _ground_truth():
    """Independently re-derive the expected values from access.log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    json.loads(REPORT_PATH.read_text())


def test_total_requests():
    """Criterion 2: total_requests equals the number of log lines in access.log."""
    expected_total, _, _ = _ground_truth()
    report = _load_report()
    assert report.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in access.log."""
    _, expected_unique_ips, _ = _ground_truth()
    report = _load_report()
    assert report.get("unique_ips") == expected_unique_ips, (
        f"expected unique_ips={expected_unique_ips}, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path in access.log."""
    _, _, expected_top_path = _ground_truth()
    report = _load_report()
    assert report.get("top_path") == expected_top_path, (
        f"expected top_path={expected_top_path!r}, got {report.get('top_path')!r}"
    )
