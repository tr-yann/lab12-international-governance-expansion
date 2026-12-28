import pytest

from src.lab12.market_entry_model import (
    Criterion,
    DecisionBand,
    DecisionGate,
    EvidenceQuality,
    Scenario,
    assess_market,
)


def criterion(key: str, score: int, weight: float, quality: EvidenceQuality) -> Criterion:
    return Criterion(
        key=key,
        label=key.replace("_", " ").title(),
        score=score,
        weight=weight,
        evidence_quality=quality,
        evidence_reference=f"source:{key}",
        rationale="Illustrative assessment input requiring validation.",
    )


def test_weighted_score_and_evidence_interval_are_bounded():
    result = assess_market(
        (
            criterion("market", 4, 0.6, EvidenceQuality.HIGH),
            criterion("regulatory", 3, 0.4, EvidenceQuality.LOW),
        ),
        (DecisionGate("licensing_route", True, "Route verified for scenario."),),
    )
    assert result.weighted_score == 62.5
    assert result.lower_bound <= result.weighted_score <= result.upper_bound
    assert result.decision_band is DecisionBand.CONDITIONAL


def test_failed_mandatory_gate_overrides_attractive_score():
    result = assess_market(
        (
            criterion("market", 5, 0.5, EvidenceQuality.HIGH),
            criterion("capability", 5, 0.5, EvidenceQuality.HIGH),
        ),
        (DecisionGate("legal_authorisation", False, "Required approval is absent."),),
    )
    assert result.weighted_score == 100
    assert result.decision_band is DecisionBand.NO_GO
    assert result.failed_gates == ("legal_authorisation",)


def test_scenario_analysis_is_deterministic_and_probability_weighted_inputs_are_validated():
    scenarios = (
        Scenario("base", 0.7, {"market": 0, "regulatory": 0}),
        Scenario("stress", 0.3, {"market": -2, "regulatory": -1}),
    )
    criteria = (
        criterion("market", 4, 0.5, EvidenceQuality.MEDIUM),
        criterion("regulatory", 4, 0.5, EvidenceQuality.HIGH),
    )
    result = assess_market(criteria, (), scenarios)
    assert result.scenario_scores == {"base": 75.0, "stress": 37.5}


def test_invalid_weights_are_rejected():
    with pytest.raises(ValueError, match="sum to 1.0"):
        assess_market(
            (
                criterion("market", 4, 0.4, EvidenceQuality.HIGH),
                criterion("regulatory", 4, 0.4, EvidenceQuality.HIGH),
            ),
            (),
        )


def test_scenario_probabilities_must_sum_to_one():
    with pytest.raises(ValueError, match="probabilities must sum to 1.0"):
        assess_market(
            (criterion("market", 4, 1.0, EvidenceQuality.HIGH),),
            (),
            (Scenario("base", 0.8, {}),),
        )


def test_duplicate_criterion_keys_are_rejected():
    with pytest.raises(ValueError, match="keys must be unique"):
        assess_market(
            (
                criterion("market", 4, 0.5, EvidenceQuality.HIGH),
                criterion("market", 3, 0.5, EvidenceQuality.HIGH),
            ),
            (),
        )


def test_scores_and_gate_inputs_are_validated():
    with pytest.raises(ValueError, match="score must be an integer"):
        criterion("market", 6, 1.0, EvidenceQuality.HIGH)
    with pytest.raises(ValueError, match="gate key and rationale"):
        DecisionGate("", True, "")


def test_non_integer_scores_are_rejected():
    with pytest.raises(ValueError, match="integer from 1 to 5"):
        Criterion(
            key="market",
            label="Market",
            score=3.5,
            weight=1.0,
            evidence_quality=EvidenceQuality.HIGH,
            evidence_reference="source:market",
            rationale="Illustrative input.",
        )


def test_scenario_adjustments_cannot_reference_unknown_criteria():
    with pytest.raises(ValueError, match="unknown criterion keys"):
        assess_market(
            (criterion("market", 4, 1.0, EvidenceQuality.HIGH),),
            (),
            (Scenario("stress", 1.0, {"unmapped": -1}),),
        )
