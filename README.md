# Lab 12: International Governance and Strategic Expansion

[English](#english-version) | [Français](#french-version)

<a id="english-version"></a>

English Version (Scroll down for French Version)

## Business Problem
A European financial technology (FinTech) company wants to expand into West Africa (specifically Côte d'Ivoire and Senegal). They have a strong product, but they lack the local regulatory knowledge, the security governance structure, and the market intelligence to enter safely. The CEO has hired a strategic advisor to conduct a full market entry analysis and design a local governance framework.

## Key Features
- **Macro-Environment Analysis:** PESTEL analysis (Political, Economic, Social, Technological, Environmental, Legal) of the target markets.
- **Industry Analysis:** Porter's Five Forces to assess the competitiveness of the West African FinTech sector.
- **Strategic Formulation:** SWOT and TOWS analysis to define market entry strategies (SO, ST, WO, WT).
- **Governance & Compliance:** Designing a local governance model that aligns with both European standards (GDPR, DORA) and local regulations (BCEAO, local data protection laws).
- **Risk Management:** A specific risk matrix for cross-border expansion.

## Repository Structure
- `01-context/`: The expansion scenario.
- `02-architecture/`: PESTEL and Porter's Five Forces analysis.
- `03-implementation/`: SWOT and TOWS matrices.
- `04-operations/`: The 12-month governance roadmap.
- `05-governance/`: The cross-border risk matrix.

---

<details>
<summary><b>Cliquez ici pour lire la version française</b></summary>

<br>

<a id="french-version"></a>
# Lab 12 : Gouvernance Internationale et Expansion Stratégique

## Le Problème Métier
Une entreprise européenne de technologie financière (FinTech) souhaite s'étendre en Afrique de l'Ouest (plus précisément en Côte d'Ivoire et au Sénégal). Elle dispose d'un produit solide, mais manque de connaissances réglementaires locales, de structure de gouvernance de la sécurité et d'intelligence de marché pour entrer en toute sécurité. Le CEO a fait appel à un conseiller stratégique pour mener une analyse complète de l'entrée sur le marché et concevoir un cadre de gouvernance local.

## Fonctionnalités Clés
- **Analyse du Macro-Environnement :** Analyse PESTEL (Politique, Économique, Social, Technologique, Environnemental, Légal) des marchés cibles.
- **Analyse du Secteur :** Les Cinq Forces de Porter pour évaluer la compétitivité du secteur de la FinTech en Afrique de l'Ouest.
- **Formulation Stratégique :** Analyse SWOT et TOWS pour définir les stratégies d'entrée sur le marché (SO, ST, WO, WT).
- **Gouvernance & Conformité :** Conception d'un modèle de gouvernance local aligné sur les normes européennes (RGPD, DORA) et les réglementations locales (BCEAO, lois locales sur la protection des données).
- **Gestion des Risques :** Une matrice de risque spécifique pour l'expansion transfrontalière.

## Structure du Répertoire
- `01-context/` : Le scénario d'expansion.
- `02-architecture/` : Analyse PESTEL et les Cinq Forces de Porter.
- `03-implementation/` : Matrices SWOT et TOWS.
- `04-operations/` : La feuille de route de gouvernance sur 12 mois.
- `05-governance/` : La matrice de risque transfrontalière.

</details>

## Geopolitical and country-risk assessment / Évaluation géopolitique et risque pays

- [Country-risk assessment methodology (EN/FR)](07-decision-support/country-risk-model-methodology_en_fr.md)
- [Deterministic country-risk model](src/lab12/country_risk.py)
- [Country-risk tests](tests/test_country_risk.py)

## Quantitative market-entry decision support / Aide quantitative à la décision d'entrée sur un marché

- [Market-entry decision model and methodology (EN/FR)](07-decision-support/market-entry-model-methodology_en_fr.md)
- [Deterministic implementation](src/lab12/market_entry_model.py)
- [Automated tests](tests/test_market_entry_model.py)

## Advanced threat and resilience assurance / Assurance des menaces et de la résilience

- [Advanced threat and resilience assurance (EN/FR)](docs/ADVANCED_THREAT_AND_RESILIENCE_ASSURANCE_EN_FR.md)


## Governance and assurance work product / Livrable de gouvernance et d'assurance

- [cross border market entry governance (EN/FR)](05-governance/cross-border-market-entry-governance_en_fr.md)


## Scenario status / Statut du scénario

The expansion case is hypothetical. Market observations, competitor references, regulatory assumptions, partner projections and the 12-month roadmap are starting hypotheses for validation, not current legal advice or verified market research.

Le cas d’expansion est hypothétique. Les observations de marché, références concurrentielles, hypothèses réglementaires, projections partenaires et la feuille de route de 12 mois sont des hypothèses initiales à valider, et non un conseil juridique actuel ni une étude de marché vérifiée.
