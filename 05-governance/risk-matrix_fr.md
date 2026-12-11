[🇬🇧 Read in English](risk-matrix_en.md) | 🇫🇷 Version Française

# Matrice de Risque Transfrontalière

## 1. Objectif
L'expansion internationale introduit des risques qui n'existent pas sur le marché domestique. Cette matrice de risque identifie les 5 principaux risques de l'expansion en Afrique de l'Ouest et les stratégies d'atténuation.

## 2. Matrice d'Évaluation des Risques

| ID Risque | Description du Risque | Probabilité | Impact | Stratégie d'Atténuation | Propriétaire |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RISK-01** | **Rejet Réglementaire :** La BCEAO refuse ou retarde la licence en raison de processus KYC/AML incomplets. | Moyenne | Élevé | Recruter un cabinet de conseil local au Mois 1 avec une expérience directe de la navigation dans les réglementations de la BCEAO. | Juridique/Conformité |
| **RISK-02** | **Conflit de Souveraineté des Données :** Les lois locales (Convention de Malabo) entrent en conflit avec le RGPD, rendant illégal le transfert de données vers l'Europe. | Élevée | Élevé | Mettre en œuvre une architecture de données "locale d'abord". Conserver les données des utilisateurs ouest-africains dans un datacenter local. Utiliser les Clauses Contractuelles Types (CCT) uniquement si strictement nécessaire. | CTO/CISO |
| **RISK-03** | **Blocage Télécom :** Orange ou MTN bloque l'accès aux canaux USSD pour favoriser leurs propres produits de mobile money. | Élevée | Élevé | Développer une application smartphone (iOS/Android) qui contourne l'USSD. Négocier un accord de gros à long terme avec les télécoms avant le lancement. | CEO |
| **RISK-04** | **Menace Interne Locale :** Des employés locaux sont contraints ou soudoyés pour faciliter la fraude ou divulguer des données. | Moyenne | Élevé | Mettre en œuvre une stricte Séparation des Tâches (SoD) dans le bureau d'Abidjan. Imposer des politiques de congés obligatoires de deux semaines pour les utilisateurs privilégiés. | CISO Local |
| **RISK-05** | **Fluctuation Monétaire :** Le Franc CFA est arrimé à l'Euro, mais les frais des partenaires bancaires ou l'inflation pourraient affecter la rentabilité. | Faible | Moyen | Maintenir une réserve en monnaie locale. S'associer à une banque offrant des taux de conversion favorables. | CFO |
