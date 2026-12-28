"""Deterministic country-risk assessment and scenario analysis.

This is an evidence-led decision-support model, not a country forecast,
sanctions clearance, legal opinion or substitute for analyst judgement.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from math import isclose


class EvidenceQuality(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class RiskBand(StrEnum):
    LOW = "low"
    MODERATE = "moderate"
    ELEVATED = "elevated"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True)
class RiskFactor:
    key: str
    label: str
    likelihood: int
    impact: int
    weight: float
    evidence_quality: EvidenceQuality
    source_reference: str
    rationale: str
    early_warning_indicator: str
    horizon_months: int
    owner: str

    def __post_init__(self) -> None:
        if not self.key.strip() or not self.label.strip():
            raise ValueError("risk factor key and label must be non-empty")
        if not isinstance(self.likelihood, int) or isinstance(self.likelihood, bool) or not 1 <= self.likelihood <= 5:
            raise ValueError("likelihood must be an integer from 1 to 5")
        if not isinstance(self.impact, int) or isinstance(self.impact, bool) or not 1 <= self.impact <= 5:
            raise ValueError("impact must be an integer from 1 to 5")
        if not 0 < self.weight <= 1:
            raise ValueError("weight must be greater than 0 and at most 1")
        if not isinstance(self.evidence_quality, EvidenceQuality):
            raise ValueError("evidence_quality must be an EvidenceQuality value")
        if not all(
            value.strip()
            for value in (
                self.source_reference,
                self.rationale,
                self.early_warning_indicator,
                self.owner,
            )
        ):
            raise ValueError("source, rationale, indicator and owner are required")
        if self.horizon_months <= 0:
            raise ValueError("horizon_months must be positive")


@dataclass(frozen=True)
class CountryScenario:
    key: str
    probability: float
    likelihood_adjustments: dict[str, int]

    def __post_init__(self) -> None:
        if not self.key.strip():
            raise ValueError("scenario key must be non-empty")
        if not 0 <= self.probability <= 1:
            raise ValueError("scenario probability must be between 0 and 1")
        if any(
            not isinstance(value, int) or isinstance(value, bool) or not -4 <= value <= 4
            for value in self.likelihood_adjustments.values()
        ):
            raise ValueError("likelihood adjustments must be integers between -4 and 4")


@dataclass(frozen=True)
class CountryRiskResult:
    weighted_score: float
    risk_band: RiskBand
    evidence_confidence_coverage: float
    priority_factors: tuple[str, ...]
    scenario_scores: dict[str, float]


def _risk_band(score: float) -> RiskBand:
    if score <= 20:
        return RiskBand.LOW
    if score <= 40:
        return RiskBand.MODERATE
    if score <= 60:
        return RiskBand.ELEVATED
    if score <= 80:
        return RiskBand.HIGH
    return RiskBand.CRITICAL


def assess_country_risk(
    factors: tuple[RiskFactor, ...],
    scenarios: tuple[CountryScenario, ...] = (),
) -> CountryRiskResult:
    """Calculate weighted exposure, evidence coverage and scenario scores.

    Each factor's raw exposure is likelihood x impact (1-25). The weighted
    result is normalised to 0-100. Evidence confidence is reported separately
    and never used to reduce the risk score.
    """
    if not factors:
        raise ValueError("at least one risk factor is required")
    keys = [factor.key for factor in factors]
    if len(keys) != len(set(keys)):
        raise ValueError("risk factor keys must be unique")
    if not isclose(sum(factor.weight for factor in factors), 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("risk factor weights must sum to 1.0")

    confidence = {
        EvidenceQuality.HIGH: 1.0,
        EvidenceQuality.MEDIUM: 0.65,
        EvidenceQuality.LOW: 0.30,
    }
    raw = sum(factor.likelihood * factor.impact * factor.weight for factor in factors)
    confidence_coverage = sum(
        confidence[factor.evidence_quality] * factor.weight for factor in factors
    ) * 100
    priority = tuple(
        factor.key
        for factor in sorted(
            factors,
            key=lambda item: (item.likelihood * item.impact, item.weight),
            reverse=True,
        )
        if factor.likelihood * factor.impact >= 15
        or factor.evidence_quality is EvidenceQuality.LOW
    )

    scenario_scores: dict[str, float] = {}
    if scenarios:
        scenario_keys = [scenario.key for scenario in scenarios]
        if len(scenario_keys) != len(set(scenario_keys)):
            raise ValueError("scenario keys must be unique")
        if not isclose(
            sum(scenario.probability for scenario in scenarios),
            1.0,
            rel_tol=0.0,
            abs_tol=1e-9,
        ):
            raise ValueError("scenario probabilities must sum to 1.0")
        known_keys = set(keys)
        for scenario in scenarios:
            if set(scenario.likelihood_adjustments) - known_keys:
                raise ValueError("scenario contains unknown risk factor keys")
            scenario_raw = sum(
                min(5, max(1, factor.likelihood + scenario.likelihood_adjustments.get(factor.key, 0)))
                * factor.impact
                * factor.weight
                for factor in factors
            )
            scenario_scores[scenario.key] = round(scenario_raw * 4, 2)

    score = round(raw * 4, 2)
    return CountryRiskResult(
        weighted_score=score,
        risk_band=_risk_band(score),
        evidence_confidence_coverage=round(confidence_coverage, 2),
        priority_factors=priority,
        scenario_scores=scenario_scores,
    )
