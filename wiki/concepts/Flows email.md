---
type: concept
title: Flows email
aliases: [Séquences email automatisées, Welcome flow, Checkout abandonné, Win-back]
topics: []
knowledge_domain: ecommerce
cerveaux: [META]
relations:
  - {type: complète, target: "[[Trame SAV]]"}
  - {type: dépend_de, target: "[[Lead magnet]]"}
created: 2026-08-23
updated: 2026-08-27
tags: [ecom, concept, email, retention]
---

# Flows email

## Définition synthétique

Séquences automatiques déclenchées par une action du prospect (inscription, abandon, achat), par opposition aux campagnes envoyées manuellement. L'architecture complète couvre avant/pendant/après achat — mais deux flows concentrent l'essentiel du rendement.

## Points importants

- L'email pèse **20-40 % du CA** en régime installé, « très rare en dessous de 20 % avec tous les systèmes en place » (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] @00:03:57) `asserted` — confirmé 25-30 % en high ticket par l'hôte.
- **Les deux flows rois : Welcome + Paiement abandonné ≈ 75-80 % du CA email** (cas Q4 : 150-160 k€ dont ~60 k + ~60 k) (même source @00:16:45) `asserted`. À mettre en place dès le premier trafic payant, le reste vient avec le volume.
- Bloc abandon : rentabilité croissante avec la profondeur du funnel — navigation < produit < panier < **paiement** (même source @00:16:19) `asserted`.
- Welcome : pop-up à 30-40 s, 3 emails minimum, **exclusions logiques strictes** (un acheteur ou un client en checkout ne le reçoit jamais) ; l'avant-achat ajoute ~10 % de conversion (même source @00:14:10-15:53) `asserted`.
- 💎 **Séquence retard proactive** (dropshipping) : 3 emails pendant les 20-25 j de livraison, annonçant le retard avant que le client ne demande, avec de la valeur (guide, tips) → moins de SAV, moins de remboursements (même source @00:18:27) `asserted`.
- Win-back dès 3-4 mois de vie : séquences 60/90/150 j — une mise en place couvre 360 jours (même source @00:20:35) `asserted`.
- Spy licite : s'inscrire aux pop-ups des concurrents et abandonner des paniers → récupérer leurs flows complets (persona, angles, preuve sociale) (même source @00:28:40) `asserted`.
- ⚠️ Gate : les leviers « stock/urgence » proposés dans les welcome ne passent que si l'urgence est réelle.
- ⭐⭐ **D'où viennent les adresses : de la capture sur les pages de contenu.** La plupart des visites atterrissent sur les articles de blog, pas sur les fiches produit — c'est là que le [[Lead magnet]] se pose. Sans lui, les séquences n'ont personne à travailler. (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:00:29) — `asserted`
- **Les newsletters génèrent des ventes** dans des proportions que l'auteur juge sous-estimées — affirmation sans chiffre. (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:02:20) — `asserted`

## Méthodes

1. Jour 1 du trafic payant : welcome (3 emails) + checkout abandonné.
2. Volume venu : abandon panier, abandon produit, post-achat (avec séquence retard), win-back.
3. A/B systématique sur la profondeur de remise — **-15 % convertit souvent comme -25 %**, le contenu porte (même source @00:26:58) `asserted`.

## Chiffres

- 20-40 % — part du CA attribuable à l'email en régime installé — 2025-02 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] @00:03:57)
- 75-80 % — part du CA email des deux flows rois — 2025-02 — `asserted` — (même source @00:17:10)

## Contradictions / points de vue

- Aucune interne ; chiffres d'agence, non audités.

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] — l'architecture complète.
- [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:01:25 — le trafic n'est pas une audience ; la capture fait la différence.

## Concepts liés

- [[Trame SAV]] — relation `complète` : la séquence retard proactive est le versant email de la trame.
- [[Délivrabilité email]] — la condition de survie de tout flow.
- [[Klaviyo]] — l'outil de référence du corpus.
- [[Lead magnet]] — `dépend_de` : il remplit la liste que les séquences travaillent.
