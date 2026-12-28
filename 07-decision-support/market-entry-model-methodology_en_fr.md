# Market-entry decision model / Modèle d'aide à la décision d'entrée sur un marché

## Purpose / Objectif

This deterministic Python model supports structured market-entry analysis. It is not an automated investment decision, legal opinion, regulatory determination or substitute for executive judgement.

Ce modèle Python déterministe soutient une analyse structurée d'entrée sur un marché. Il ne constitue ni une décision d'investissement automatisée, ni un avis juridique, ni une détermination réglementaire, ni un substitut au jugement de la direction.

## Method / Méthode

Each criterion has a score from 1 to 5, a weight, an evidence-quality label, a source reference and a rationale. Weights must sum to 1.0. The score is normalised to 0-100.

Chaque critère reçoit une note de 1 à 5, un poids, une qualification de la qualité des preuves, une référence de source et une justification. Les poids doivent totaliser 1,0. Le score est normalisé de 0 à 100.

Evidence-quality uncertainty bands are explicit sensitivity conventions:
- High: +/- 0.25 on the 1-5 score.
- Medium: +/- 0.75.
- Low: +/- 1.25.

These are not statistical confidence intervals. They make evidence weakness visible and allow the reader to inspect how much the result depends on low-quality inputs.

Les marges liées à la qualité des preuves sont des conventions explicites d'analyse de sensibilité, et non des intervalles de confiance statistiques. Elles rendent visibles les faiblesses des preuves.

## Mandatory gates / Conditions impératives

A failed mandatory gate overrides the weighted score and returns NO-GO. Examples include an unverified legal operating route, missing authorisation where required, unacceptable sanctions exposure, unresolved safety concerns or an unmitigated critical dependency. Gate design must be adapted to the transaction and jurisdiction.

Une condition impérative non satisfaite prime sur le score pondéré et conduit à NO-GO. Exemples : voie d'exploitation juridique non vérifiée, autorisation requise manquante, exposition aux sanctions non acceptable, enjeu de sécurité non résolu ou dépendance critique non maîtrisée. Les conditions doivent être adaptées à l'opération et à la juridiction.

## Scenario analysis / Analyse de scénarios

Scenarios must have unique identifiers and probabilities summing to 1.0. Criterion adjustments are bounded and applied transparently. Scenarios represent alternative assumptions, not predictions.

Les scénarios doivent avoir des identifiants uniques et des probabilités totalisant 1,0. Les ajustements sont bornés et appliqués de manière transparente. Les scénarios représentent des hypothèses alternatives, et non des prévisions.

## Interpretation / Interprétation

- GO: weighted score at least 75 and no failed mandatory gate.
- CONDITIONAL: weighted score from 50 to below 75 and no failed mandatory gate.
- NO-GO: weighted score below 50 or at least one failed mandatory gate.

The result is a decision-support signal only. Senior decision-makers must review evidence quality, scenario assumptions, legal advice, financing, local operating capability and risk appetite. A high score must never override a legal prohibition or non-negotiable safety requirement.

Le résultat est uniquement un signal d'aide à la décision. Les décideurs doivent examiner la qualité des preuves, les hypothèses, les conseils juridiques, le financement, les capacités opérationnelles locales et l'appétence au risque. Un score élevé ne doit jamais neutraliser une interdiction légale ou une exigence de sécurité non négociable.

## Validation / Validation

Automated tests cover weight integrity, duplicate identifiers, invalid scores, mandatory-gate override, scenario probability validation and deterministic scenario scoring. The test suite does not validate any real country or market assessment.

Les tests automatisés couvrent l'intégrité des poids, les identifiants dupliqués, les notes invalides, la primauté des conditions impératives, la validation des probabilités et le calcul déterministe des scénarios. Ils ne valident aucune analyse réelle de pays ou de marché.

## Example / Exemple

The tests use explicitly illustrative inputs. Do not copy their values into a real investment decision. For a real assessment, retain the source date, source methodology, jurisdiction, evidence confidence and accountable reviewer for every criterion.
