from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_market_entry_roadmap_has_regulatory_go_no_go_gate():
    doc = (ROOT / "03-implementation/swot-tows_en.md").read_text(encoding="utf-8")
    assert "Regulatory and operating readiness" in doc
    assert "Do not launch regulated services until approvals" in doc
    assert "Targets must be approved after baseline measurement" in doc
