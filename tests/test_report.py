import json
from pathlib import Path


def test_report_exists_and_well_formed():
    p = Path("report.json")
    assert p.exists()
    data = json.loads(p.read_text(encoding="utf-8"))
    assert "summary" in data and "details" in data
    assert isinstance(data["details"], list)
    assert data["summary"]["total_issues"] == len(data["details"])