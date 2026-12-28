sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from france_cote_ivoire_case import run_case
from lab12.market_entry_model import DecisionBand
from lab12.country_risk import RiskBand


def test_france_cote_ivoire_case_fails_closed_on_unverified_entry_gates():
    market, _ = run_case()
    assert market.decision_band is DecisionBand.NO_GO
    assert len(market.failed_gates) == 5
    assert market.weighted_score == 52.5
    assert set(market.scenario_scores) == {
        "base_case", "institutional_transition_delay", "demand_validation_upside"
    }


def test_country_risk_case_keeps_evidence_coverage_separate():
    _, country = run_case()
    assert country.weighted_score == 43.0
    assert country.risk_band is RiskBand.MODERATE
    assert country.evidence_confidence_coverage == 77.25
    assert "sector_demand_gap" in country.priority_factors
    assert set(country.scenario_scores) == {
        "base_case", "administrative_transition", "external_and_demand_stress"
    }
