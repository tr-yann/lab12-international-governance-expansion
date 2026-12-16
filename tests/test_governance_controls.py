from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_market_entry_roadmap_has_regulatory_go_no_go_gate():
    doc = (ROOT / "03-implementation/swot-tows_en.md").read_text(encoding="utf-8")
    assert "Regulatory and operating readiness" in doc
    assert "Do not launch regulated services until approvals" in doc
    assert "Targets must be approved after baseline measurement" in doc


def test_egm_framework_balances_market_operations_and_workforce():
    doc = (ROOT / "03-implementation/swot-tows_en.md").read_text(encoding="utf-8")
    assert "Market uncertainty" in doc
    assert "Operational pressure" in doc
    assert "Workforce sustainability" in doc
    assert "Safe" in doc and "Strain" in doc and "Critical" in doc
    assert "Sustainable Performance" in doc
    assert "must not offset a critical workforce or regulatory failure" in doc
