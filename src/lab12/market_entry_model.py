"""Deterministic, evidence-aware market-entry decision support.

This module provides a transparent scoring and scenario-analysis aid. It does
not automate or replace executive, legal, regulatory, investment or country-risk
decisions. All sample inputs must be labelled and validated by the user.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from math import isclose
from typing import Mapping


class EvidenceQuality(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class DecisionBand(StrEnum):
    GO = "go"
    CONDITIONAL = "conditional"
    NO_GO = "no_go"


@dataclass(frozen=True)
class Criterion:
    key: str
    label: str
    score: int
    weight: float
    evidence_quality: EvidenceQuality
    evidence_reference: str
    rationale: str

    def __post_init__(self) -> None:
        if not self.key.strip() or not self.label.strip():
            raise ValueError("criterion key and label must be non-empty")
        if not isinstance(self.score, int) or isinstance(self.score, bool) or not 1 <= self.score <= 5:
            raise ValueError("criterion score must be an integer from 1 to 5")
        if not isinstance(self.evidence_quality, EvidenceQuality):
            raise ValueError("evidence_quality must be an EvidenceQuality value")
        if not 0 < self.weight <= 1:
            raise ValueError("criterion weight must be greater than 0 and at most 1")
        if not self.evidence_reference.strip():
            raise ValueError("evidence_reference is required")
        if not self.rationale.strip():
            raise ValueError("rationale is required")


@dataclass(frozen=True)
class DecisionGate:
    key: str
    passed: bool
    rationale: str

    def __post_init__(self) -> None:
        if not self.key.strip() or not self.rationale.strip():
            raise ValueError("gate key and rationale must be non-empty")


@dataclass(frozen=True)
class Scenario:
    key: str
    probability: float
    score_adjustments: Mapping[str, int]

    def __post_init__(self) -> None:
        if not self.key.strip():
            raise ValueError("scenario key must be non-empty")
        if not 0 <= self.probability <= 1:
            raise ValueError("scenario probability must be between 0 and 1")
        if any(not isinstance(value, int) or isinstance(value, bool) or not -4 <= value <= 4 for value in self.score_adjustments.values()):
            raise ValueError("scenario adjustments must be integers between -4 and 4")


@dataclass(frozen=True)
class Assessment:
    weighted_score: float
    lower_bound: float
    upper_bound: float
    decision_band: DecisionBand
    failed_gates: tuple[str, ...]
    scenario_scores: Mapping[str, float]


def _validate_criteria(criteria: tuple[Criterion, ...]) -> None:
    if not criteria:
        raise ValueError("at least one criterion is required")
    keys = [criterion.key for criterion in criteria]
    if len(keys) != len(set(keys)):
        raise ValueError("criterion keys must be unique")
    total_weight = sum(criterion.weight for criterion in criteria)
    if not isclose(total_weight, 1.0, rel_tol=0.0, abs_tol=1e-9):
        raise ValueError("criterion weights must sum to 1.0")


def _normalise(score: float) -> float:
    return round((score - 1.0) * 25.0, 2)


def assess_market(
    criteria: tuple[Criterion, ...],
    gates: tuple[DecisionGate, ...],
    scenarios: tuple[Scenario, ...] = (),
) -> Assessment:
    """Return a transparent weighted score, evidence range and gate outcome.

    Evidence uncertainty is represented as a bounded score interval. High
    quality uses +/-0.25, medium +/-0.75 and low +/-1.25 on the 1-5 scale.
    This is a declared sensitivity convention, not a statistical confidence
    interval. Scenario probabilities, when supplied, must sum to one.
    """
    _validate_criteria(criteria)

    scenario_scores: dict[str, float] = {}
    if scenarios:
        scenario_keys = [scenario.key for scenario in scenarios]
        if len(scenario_keys) != len(set(scenario_keys)):
            raise ValueError("scenario keys must be unique")
        known_criterion_keys = {item.key for item in criteria}
        if any(set(scenario.score_adjustments) - known_criterion_keys for scenario in scenarios):
            raise ValueError("scenario adjustments contain unknown criterion keys")
        if not isclose(
            sum(scenario.probability for scenario in scenarios),
            1.0,
            rel_tol=0.0,
            abs_tol=1e-9,
        ):
            raise ValueError("scenario probabilities must sum to 1.0")

    central = sum(item.score * item.weight for item in criteria)
    uncertainty = {
        EvidenceQuality.HIGH: 0.25,
        EvidenceQuality.MEDIUM: 0.75,
        EvidenceQuality.LOW: 1.25,
    }
    lower = sum(
        max(1.0, item.score - uncertainty[item.evidence_quality]) * item.weight
        for item in criteria
    )
    upper = sum(
        min(5.0, item.score + uncertainty[item.evidence_quality]) * item.weight
        for item in criteria
    )

    for scenario in scenarios:
        adjusted = 0.0
        for item in criteria:
            delta = scenario.score_adjustments.get(item.key, 0)
            adjusted += min(5, max(1, item.score + delta)) * item.weight
        scenario_scores[scenario.key] = _normalise(adjusted)

    failed_gates = tuple(gate.key for gate in gates if not gate.passed)
    if failed_gates:
        band = DecisionBand.NO_GO
    elif _normalise(central) >= 75:
        band = DecisionBand.GO
    elif _normalise(central) >= 50:
        band = DecisionBand.CONDITIONAL
    else:
        band = DecisionBand.NO_GO

    return Assessment(
        weighted_score=_normalise(central),
        lower_bound=_normalise(lower),
        upper_bound=_normalise(upper),
        decision_band=band,
        failed_gates=failed_gates,
        scenario_scores=scenario_scores,
    )
