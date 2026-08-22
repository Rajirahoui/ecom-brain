---
type: source
title: "EcomBoss M4 — Le check-up final avant de lancer le GMC"
created: 2026-08-22
updated: 2026-08-22
tags: [ecom-boss, gmc, seo, coherence, ia]
sources: "[[raw/transcripts/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc]]"
auteur: "EcomBoss (Yann ou coach — voix du module boutique)"
duree: 00:10:24
conflit_interet: "formateur vendant l'accès à sa communauté Skool"
---

# EcomBoss M4 — Le check-up final avant de lancer le GMC

## Résumé

Dernière passe avant de connecter le Merchant Center : une **chasse aux incohérences assistée par IA** sur tout le site, démontrée en direct — l'auteur y attrape une « livraison gratuite » fantôme qui aurait, selon lui, bloqué le site immédiatement. Plus une donnée d'amont : le GMC ne se lance pas sur un site fraîchement publié.

## Claims

- **[00:00:00]** `asserted` — **Incubation SEO ~14 jours** avant de connecter le GMC : attendre que la Search Console remonte des requêtes et que des pages entrent dans l'index. L'auteur avoue ne pas l'avoir respectée pour les besoins du tournage (« attendez plus que moi »). → concepts: [[Incubation pré-GMC]], [[SEO canal de capitalisation]]
- **[00:01:17]** `asserted` — Recette : récupérer `/sitemap.xml` → sitemap produits → le donner à l'IA avec le prompt « analyse mon site et repère les incohérences qui pourraient bloquer le GMC » — l'IA visite chaque URL. → concepts: [[Incubation pré-GMC]], [[Suspension GMC]]
- **[00:02:35]** `asserted` — Incohérences typiques attrapées : matière de la fiche ≠ caractéristiques (cuir vs métal) ; références à un artiste/marque dans titres et balises alt (Dalí) → **masquer le produit de tous les canaux de vente** ; horaires SAV différents entre footer et page contact. → concepts: [[Suspension GMC]]
- **[00:04:24]** `asserted` — Le cas le plus grave : politique d'expédition annonçant la **livraison gratuite** alors que le site facture 4,90 € — « si j'avais lancé en l'état, on aurait été bloqué direct ». Corriger la politique, le template et les pages pour dire la même chose (offerte dès 49 €, sinon 4,90 €). → concepts: [[Délai de livraison annoncé]], [[Suspension GMC]]
- **[00:08:18]** `asserted` — Les pays des politiques doivent égaler les pays réellement configurés (retirer Belgique/Suisse si seule la France est ouverte). → concepts: [[Suspension GMC]]

## Contradictions repérées

- L'auteur viole sa propre règle des 14 jours dans la démonstration — assumé et signalé par lui. La règle reste `asserted`, sans mesure indépendante du délai exact.
- **Convergence** avec `Merchant_Center_et_Flux_Produit.md` § 3 (délai décomposé identique partout) : ce check-up est l'outillage qui rend la règle contrôlable à l'échelle du site entier.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** — incubation 14 j + check-up IA pré-GMC entrent dans l'ordre de mise en place (§ 2) de `Merchant_Center_et_Flux_Produit.md` (réconciliation `ajoute`, 2026-08-22).
- **Cerveau MÈRE** — le check-up est un candidat naturel de pré-SHIP GATE (étape 8) : mêmes vérifications, plus tôt. Signalé seulement.
