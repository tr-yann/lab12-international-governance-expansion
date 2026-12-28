"""Illustrative France-to-Côte d'Ivoire market-entry and country-risk case.

All ordinal ratings and scenario probabilities are analyst assumptions for a
training case, not official country ratings or statistical forecasts.
"""
from lab12.country_risk import (
    CountryScenario,
    EvidenceQuality as RiskEvidenceQuality,
    RiskFactor,
    assess_country_risk,
)
from lab12.market_entry_model import (
    Criterion,
    DecisionGate,
    EvidenceQuality as MarketEvidenceQuality,
    Scenario,
    assess_market,
)


def run_case():
    criteria = (
        Criterion("bilateral_trade", "France-Côte d'Ivoire trade corridor", 4, 0.15, MarketEvidenceQuality.HIGH,
                  "https://www.tresor.economie.gouv.fr/Pays/CI/relations-bilaterales",
                  "Official French customs data show €3.9bn bilateral goods trade in 2025; trade presence is evidence of a corridor, not proof of demand for this service."),
        Criterion("macro_resilience", "Macroeconomic resilience", 4, 0.15, MarketEvidenceQuality.MEDIUM,
                  "https://www.imf.org/en/Countries/CIV",
                  "IMF and World Bank projections differ; growth remains robust but external uncertainty and inflation risks remain."),
        Criterion("sector_demand", "Demand for the hypothetical service", 2, 0.20, MarketEvidenceQuality.LOW,
                  "evidence-gap://customer-interviews-and-tender-pipeline",
                  "No verified addressable-market sizing, customer interviews, tender pipeline or willingness-to-pay evidence is included."),
        Criterion("institutional_transition", "Investment-promotion institutional transition", 2, 0.15, MarketEvidenceQuality.HIGH,
                  "https://www.presidence.ci/communiques-ministres/communique-du-conseil-des-ministres-du-mercredi-16-decembre-2026/",
                  "A December 2026 ordinance changes the institutional framework and establishes a new CEPICI form; operational transition must be verified."),
        Criterion("partner_ecosystem", "Potential partner ecosystem", 4, 0.15, MarketEvidenceQuality.MEDIUM,
                  "https://www.tresor.economie.gouv.fr/Pays/CI/relations-bilaterales",
                  "The French Treasury reports more than 1,000 French-linked companies; this does not validate any particular prospective partner."),
        Criterion("investment_framework", "Investment framework visibility", 3, 0.10, MarketEvidenceQuality.MEDIUM,
                  "https://www.cepici.ci/guichet-des-investissements",
                  "The official portal displays Ordinance 2024-857 and investment regimes; current implementation after the December 2026 institutional reform requires confirmation."),
        Criterion("delivery_capability", "Local delivery and service capability", 3, 0.10, MarketEvidenceQuality.LOW,
                  "evidence-gap://local-staffing-service-partners-insurance",
                  "No local staffing, delivery partner, insurance, service-level or support model has been validated."),
    )
    gates = (
        DecisionGate("customer_demand_and_unit_economics", False, "Customer discovery, willingness to pay and unit economics are not evidenced."),
        DecisionGate("current_investment_authority_and_procedure", False, "Confirm the new CEPICI institutional structure and implementing procedures after the December 2026 reform."),
        DecisionGate("local_legal_tax_employment_and_data_review", False, "Obtain jurisdiction-specific legal, tax, employment, privacy and cross-border transfer review."),
        DecisionGate("partner_ownership_integrity_and_capability", False, "No partner due diligence, beneficial ownership verification or capability assessment has been completed."),
        DecisionGate("operational_delivery_and_cash_collection", False, "Validate staffing, service delivery, insurance, receivables, payment collection and working capital."),
    )
    market_scenarios = (
        Scenario("base_case", 0.60, {}),
        Scenario("institutional_transition_delay", 0.25, {"institutional_transition": -1, "investment_framework": -1}),
        Scenario("demand_validation_upside", 0.15, {"sector_demand": 1, "delivery_capability": 1}),
    )
    market = assess_market(criteria, gates, market_scenarios)

    risk_factors = (
        RiskFactor("macro_external_shocks", "External demand, oil and inflation shocks", 2, 4, 0.20,
                   RiskEvidenceQuality.MEDIUM, "https://www.elibrary.imf.org/downloadpdf/view/journals/002/2026/171/article-A000-en.pdf",
                   "IMF projects 2026 growth moderation and higher inflation amid global uncertainty.",
                   "Monthly CPI, oil prices, cocoa receipts and current-account data", 12, "Country risk lead"),
        RiskFactor("fiscal_debt", "Fiscal and sovereign financing", 2, 4, 0.15,
                   RiskEvidenceQuality.HIGH, "https://www.elibrary.imf.org/downloadpdf/view/journals/002/2026/171/article-A000-en.pdf",
                   "IMF assesses debt distress risk as low while noting a temporary 2026 deficit target relaxation.",
                   "Fiscal outturns, debt service, spreads and WAEMU convergence", 12, "Finance lead"),
        RiskFactor("institutional_transition", "Investment-promotion institutional transition", 3, 4, 0.20,
                   RiskEvidenceQuality.HIGH, "https://www.presidence.ci/communiques-ministres/communique-du-conseil-des-ministres-du-mercredi-16-decembre-2026/",
                   "December 2026 reform establishes a new institutional form for CEPICI; implementation and service continuity need verification.",
                   "Publication of implementing texts, updated procedures and service-level evidence", 6, "Legal and government relations lead"),
        RiskFactor("trade_concentration", "Commodity and export concentration", 3, 4, 0.15,
                   RiskEvidenceQuality.HIGH, "https://apps.douanes.ci/sites/default/files/03-commerce_exterieur_2021-2025.pdf",
                   "The five leading export product groups represented 74.1% of goods exports in 2025; this can transmit commodity-price shocks.",
                   "Export concentration, cocoa prices and major product receipts", 12, "Country risk lead"),
        RiskFactor("sector_demand_gap", "Unverified demand for the hypothetical service", 4, 4, 0.15,
                   RiskEvidenceQuality.LOW, "evidence-gap://customer-interviews-and-market-sizing",
                   "No validated customer pipeline or willingness-to-pay evidence is available in this desk case.",
                   "Qualified pipeline, paid pilot conversion and customer concentration", 6, "Commercial lead"),
        RiskFactor("administrative_execution", "Administrative and partner execution", 3, 3, 0.15,
                   RiskEvidenceQuality.MEDIUM, "https://www.cepici.ci/guichet-des-investissements",
                   "The current investment portal provides a framework reference, but post-reform operational implementation must be confirmed.",
                   "Processing time, document rejection rate and unresolved investor queries", 6, "Local operations lead"),
    )
    country_scenarios = (
        CountryScenario("base_case", 0.60, {}),
        CountryScenario("administrative_transition", 0.25, {"institutional_transition": 1, "administrative_execution": 1}),
        CountryScenario("external_and_demand_stress", 0.15, {"macro_external_shocks": 1, "sector_demand_gap": 1}),
    )
    country = assess_country_risk(risk_factors, country_scenarios)
    return market, country


if __name__ == "__main__":
    market, country = run_case()
    print("MARKET ENTRY:", market)
    print("COUNTRY RISK:", country)
