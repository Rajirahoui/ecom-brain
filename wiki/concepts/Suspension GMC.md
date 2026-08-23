---
type: concept
title: Suspension GMC
aliases: [Misrepresentation, Déclaration trompeuse, Website Needs Improvement, Suspension Merchant Center]
topics: [[[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION]
relations:
  - {type: complète, target: "[[Flux produit]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, concept, gmc, suspension]
---

# Suspension GMC

## Définition synthétique

Blocage du compte Google Merchant Center qui suspend **toute** diffusion Shopping et Performance Max — distinct d'un refus de produit isolé. Deux motifs couvrent l'essentiel, ne tombent jamais ensemble, et n'ont ni la même gravité ni la même voie de sortie : **Misrepresentation** (déclaration trompeuse) et **Website Needs Improvement**.

## Points importants

- La Misrepresentation ne sanctionne pas que le mensonge : aussi l'**absence, l'incohérence ou l'opacité** d'information — volontaire ou non (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-k-suspension-gmc-misrepresentation]] @00:00:30) `asserted`.
- Détection = analyse automatisée **+ audit manuel** ; Google croise les infos société déclarées avec le contenu du site — un faux nom dans « notre histoire » se détecte (même source @00:00:57, @00:02:28) `asserted`.
- Causes n°1 : politiques incomplètes ou inaccessibles, adresse en boîte postale, SIREN absent, prix flux ≠ site, délais contradictoires entre pages (même source @00:01:58) `asserted`.
- WNI = site conforme mais expérience jugée insuffisante ; plus rare, bien plus facile à lever, et **le support Google est joignable** sur ce motif — impossible en Misrepresentation (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-h-suspension-gmc-website-needs-improvement]] @00:04:04) `asserted`.
- Le téléphone déclaré doit être réellement joignable — Google peut appeler (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-g-suspension-gmc-misrepresentation]] @00:11:15) `asserted`.

## Méthodes

1. **Trame de levée Misrepresentation** : lire le reproche exact → coordonnées complètes → footer complet → cohérence flux ↔ site (GTIN/MPN) → délais identiques partout → zéro lien mort → relecture tierce → appel en révision manuelle (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-g-suspension-gmc-misrepresentation]] @00:00:32-06:31) `asserted`.
2. **Après échec de l'appel** : recréation du GMC après 48 h (délai de déliaison de l'admin), ou prestataire spécialisé Fiverr/Upwork ~50-100 € — déblocage annoncé 2 cas sur 3 (même source @00:06:31-09:33, @00:12:07) `asserted`. Un second compte **en parallèle** grille le domaine ; la voie licite est séquentielle.
3. **Checklist WNI** : .com, zéro contenu par défaut, collections sectionnées, pages contact **et** suivi de commande avec coordonnées complètes ; contacter le support d'abord (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-h-suspension-gmc-website-needs-improvement]] @00:01:19-03:35) `asserted`.
4. **Méthode Forcing** (secours, après 2-3 échecs de la voie classique) : provoquer la première Misrep au jour 1, valider l'identité des deux côtés, délier, faire appel (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-m-methode-2-forcing]] @00:00:54-02:18) `asserted` — arbitrage Raji 2026-08-22 : gardée, zone grise ToS assumée, jamais par défaut.

## Chiffres

- ~90 % — part des GMC prenant au moins une Misrepresentation — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-m-methode-2-forcing]] @00:00:26) — chiffre de formateur, jamais à citer comme statistique.
- 2 cas sur 3 — taux de déblocage annoncé des prestataires spécialisés — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-g-suspension-gmc-misrepresentation]] @00:12:07).
- 48 h — délai avant recréation d'un GMC supprimé — 2026-08 — `asserted` — (même source @00:06:31).

## Contradictions / points de vue

- **[[wiki/sources/2026-08-20-ecom-boss-module-04-g-suspension-gmc-misrepresentation]] @00:01:26** : « un petit peu faux mais pas trop » — **rejetée par le gate HALAL** (arbitrage Raji 2026-08-22), conservée pour traçabilité.
- La même formation exige ailleurs zéro faux avis et des coordonnées réelles (M4.K) : le corpus se contredit lui-même sur la ligne du vrai.

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-module-04-g-suspension-gmc-misrepresentation]] — trame de levée complète.
- [[wiki/sources/2026-08-16-ecom-boss-module-04-k-suspension-gmc-misrepresentation]] — définition, signaux, causes.
- [[wiki/sources/2026-08-20-ecom-boss-module-04-h-suspension-gmc-website-needs-improvement]] — motif WNI.
- [[wiki/sources/2026-08-16-ecom-boss-module-04-m-methode-2-forcing]] — méthode de secours.

## Concepts liés

- [[Flux produit]] — relation `complète` : la cohérence flux ↔ site est le premier signal surveillé.
- [[Timeline GMC vers Ads]] — le séquencement qui évite la suspension évitable.
- [[Délai de livraison annoncé]] — l'incohérence de délai est un déclencheur direct.
