[🇫🇷 Lire en Français](risk-matrix_fr.md) | 🇬🇧 English Version

# Cross-Border Risk Matrix

## 1. Purpose
Expanding internationally introduces risks that do not exist in the domestic market. This risk matrix identifies the top 5 risks of the West African expansion and the mitigation strategies.

## 2. Risk Assessment Matrix

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy | Risk Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RISK-01** | **Regulatory Rejection:** The BCEAO denies or delays the license due to incomplete KYC/AML processes. | Medium | High | Hire a local consultancy firm in Month 1 with direct experience navigating BCEAO regulations. | Legal/Compliance |
| **RISK-02** | **Data Sovereignty Conflict:** Local laws (Malabo Convention) conflict with GDPR, making it illegal to transfer data back to Europe. | High | High | put in place a "local-first" data architecture. Keep West African user data in a local data center or cloud region. Use Standard Contractual Clauses (SCCs) only if strictly necessary. | CTO/CISO |
| **RISK-03** | **Telecom Blockage:** Orange or MTN blocks access to USSD channels to favor their own mobile money products. | High | High | Build a smartphone app (iOS/Android) that bypasses USSD. Negotiate a long-term wholesale agreement with the telecoms before launch. | CEO |
| **RISK-04** | **Local Insider Threat:** Local employees are coerced or bribed to help fraud or leak data. | Medium | High | put in place strict Segregation of Duties (SoD) in the Abidjan office. Enforce mandatory two-week vacation policies for privileged users. | Local CISO |
| **RISK-05** | **Currency Fluctuation:** The CFA Franc is pegged to the Euro, but banking partner fees or inflation could affect profitability. | Low | Medium | Maintain a buffer in the local currency. Partner with a bank that offers favorable conversion rates. | CFO |
