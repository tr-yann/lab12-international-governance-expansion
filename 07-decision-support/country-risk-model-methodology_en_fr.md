# Country-risk assessment model / Modèle d'évaluation du risque pays

## Purpose / Objectif

This deterministic model supports structured country-risk analysis for international strategy, investment, market entry, M&A and supply-chain decisions. It does not forecast political events, provide legal sanctions clearance or replace country specialists and executive judgement.

Ce modèle déterministe soutient l'analyse structurée du risque pays pour la stratégie internationale, l'investissement, l'entrée sur un marché, les opérations M&A et la chaîne d'approvisionnement. Il ne prévoit pas les événements politiques, ne fournit pas de validation juridique des sanctions et ne remplace ni les spécialistes pays ni le jugement de la direction.

## Factor method / Méthode par facteur

Each risk factor records likelihood and impact on a 1-5 scale, weight, evidence quality, source reference, rationale, early-warning indicator, time horizon and accountable owner. Raw exposure is likelihood multiplied by impact. Weighted exposure is normalised to 0-100.

Chaque facteur consigne la vraisemblance et l'impact sur une échelle de 1 à 5, le poids, la qualité des preuves, la source, la justification, l'indicateur d'alerte précoce, l'horizon temporel et le responsable. L'exposition brute correspond à la vraisemblance multipliée par l'impact. L'exposition pondérée est normalisée de 0 à 100.

## Evidence confidence / Confiance dans les preuves

Evidence confidence is reported separately from the risk score. High, medium and low evidence labels contribute to a coverage indicator, but weak evidence never reduces the risk score. Low-quality evidence should trigger source verification and analyst follow-up.

La confiance dans les preuves est présentée séparément du score de risque. Les niveaux élevé, moyen et faible contribuent à un indicateur de couverture, mais une preuve faible ne réduit jamais le score de risque. Une preuve de faible qualité doit déclencher une vérification de source et un suivi par l'analyste.

## Scenario analysis / Analyse de scénarios

Scenarios adjust likelihood by bounded integer values, retain the impact assumptions, and must have probabilities summing to 1.0. Scenario scores are sensitivities, not predictions. Document causal assumptions, time horizons and early-warning triggers outside the model.

Les scénarios ajustent la vraisemblance par des valeurs entières bornées, conservent les hypothèses d'impact et doivent avoir des probabilités totalisant 1,0. Les scores de scénario sont des sensibilités, et non des prévisions. Documenter en dehors du modèle les hypothèses causales, horizons temporels et seuils d'alerte.

## Risk bands / Niveaux de risque

- 0-20: Low / Faible
- Above 20-40: Moderate / Modéré
- Above 40-60: Elevated / Élevé
- Above 60-80: High / Fort
- Above 80: Critical / Critique

Bands are an illustrative convention and must be calibrated to the organisation's risk appetite, decision context and source methodology.

Ces niveaux sont une convention illustrative à calibrer selon l'appétence au risque, le contexte de décision et la méthodologie des sources.

## Validation / Validation

Tests cover weight integrity, duplicate keys, risk-score and confidence separation, priority factors, scenario probabilities, unknown keys and invalid inputs. Passing tests validates code behaviour only, not the truth of any country assessment.

Les tests couvrent l'intégrité des pondérations, les clés dupliquées, la séparation entre score de risque et confiance, les facteurs prioritaires, les probabilités de scénario, les clés inconnues et les entrées invalides. Leur réussite valide uniquement le comportement du code, et non la véracité d'une évaluation pays.
