import pytest

from lab12.country_risk import (
    CountryScenario,
    EvidenceQuality,
    RiskBand,
    RiskFactor,
    assess_country_risk,
)


def factor(
    key: str,
    likelihood: int,
    impact: int,
    weight: float,
    quality: EvidenceQuality,
) -> RiskFactor:
    return RiskFactor(
        key=key,
        label=key.replace("_", " ").title(),
        likelihood=likelihood,
        impact=impact,
        weight=weight,
        evidence_quality=quality,
        source_reference=f"source:{key}",
        rationale="Illustrative risk hypothesis requiring validation.",
        early_warning_indicator=f"indicator:{key}",
        horizon_months=12,
        owner="Country risk lead",
    )


def test_weighted_country_risk_and_confidence_are_reported_separately():
    result = assess_country_risk(
        (
            factor("political", 4, 5, 0.6, EvidenceQuality.MEDIUM),
            factor("currency", 3, 3, 0.4, EvidenceQuality.HIGH),
        )
    )
    assert result.weighted_score == 82.8
    assert result.risk_band is RiskBand.CRITICAL
    assert result.evidence_confidence_coverage == 79.0
    assert result.priority_factors == ("political",)


def test_low_evidence_quality_is_flagged_without_reducing_risk_score():
    result = assess_country_risk(
        (
            factor("security", 2, 2, 1.0, EvidenceQuality.LOW),
        )
    )
    assert result.weighted_score == 16.0
    assert result.evidence_confidence_coverage == 30.0
    assert result.priority_factors == ("security",)


def test_scenario_adjustments_are_bounded_and_deterministic():
    result = assess_country_risk(
        (
            factor("political", 3, 4, 0.5, EvidenceQuality.HIGH),
            factor("supply_chain", 3, 3, 0.5, EvidenceQuality.MEDIUM),
        ),
        (
            CountryScenario("baseline", 0.7, {}),
            CountryScenario("escalation", 0.3, {"political": 2, "supply_chain": 1}),
        ),
    )
    assert result.scenario_scores == {"baseline": 42.0, "escalation": 68.0}


def test_invalid_weights_and_duplicate_keys_are_rejected():
    with pytest.raises(ValueError, match="weights must sum to 1.0"):
        assess_country_risk(
            (
                factor("political", 3, 3, 0.4, EvidenceQuality.HIGH),
                factor("currency", 3, 3, 0.4, EvidenceQuality.HIGH),
            )
        )
    with pytest.raises(ValueError, match="keys must be unique"):
        assess_country_risk(
            (
                factor("political", 3, 3, 0.5, EvidenceQuality.HIGH),
                factor("political", 2, 2, 0.5, EvidenceQuality.HIGH),
            )
        )


def test_scenario_probabilities_and_factor_keys_are_validated():
    with pytest.raises(ValueError, match="probabilities must sum to 1.0"):
        assess_country_risk(
            (factor("political", 3, 3, 1.0, EvidenceQuality.HIGH),),
            (CountryScenario("baseline", 0.8, {}),),
        )
    with pytest.raises(ValueError, match="unknown risk factor keys"):
        assess_country_risk(
            (factor("political", 3, 3, 1.0, EvidenceQuality.HIGH),),
            (CountryScenario("stress", 1.0, {"unmapped": 1}),),
        )


def test_invalid_factor_values_are_rejected():
    with pytest.raises(ValueError, match="likelihood must be an integer"):
        factor("political", 6, 3, 1.0, EvidenceQuality.HIGH)
    with pytest.raises(ValueError, match="horizon_months must be positive"):
        RiskFactor(
            key="political",
            label="Political",
            likelihood=3,
            impact=3,
            weight=1.0,
            evidence_quality=EvidenceQuality.HIGH,
            source_reference="source:political",
            rationale="Illustrative.",
            early_warning_indicator="indicator",
            horizon_months=0,
            owner="Risk lead",
        )
