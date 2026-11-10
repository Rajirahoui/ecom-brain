---
type: concept
title: ROAS breakeven — le pivot de toutes les decisions
created: 2026-07-20
updated: 2026-11-03
tags: [meta-ads, roas, marge, kpi]
sources: [[2026-07-20-qamar-testing-module]], [[2026-11-03-qamar-v2-testing]]
---

# ROAS breakeven (ROAS BE)

Le ROAS a partir duquel on ne perd pas d'argent. **Toutes les decisions kill/keep/scale se prennent par rapport a lui**, jamais dans l'absolu. Source : module 6 Qamar (077), utilise dans 078/079/090/092. Claims cited.

<!-- v2:2026-11-03-qamar-v2-testing -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> Calcul v2 : **calculateur de la web app** (prix, COGS = produit + livraison, TVA, abonnement Shopify, passerelle, frais) → marge, multiplicateur, **ROAS BE** et **CPA max** ; un BE enregistré par produit [061].
> - **CPA max = prix − coûts** ; ROAS BE = prix ÷ CPA max (59 $, COGS 14 → CPA max 43, BE ~1,3) [061 03:50].
> - Marge de sûreté **optionnelle** (+2-3 $ pour les remboursements) — remplace la marge systématique de 7 % de la v1.
> - Grille : **1,3 top · 1,4-1,5 ça va · 1,5-1,6 un peu élevé · vers 2 élevé** ; exception : concurrent qui scale à 1,77 sans no-ship [061 02:55-03:28]. Prix visé ×4, ×5 ou plus.
> - « ROAS > BE = on gagne de l'argent, tout le reste est indicatif » [064 00:41]. En France, ne pas oublier la TVA et la taxe UE de 3 € par petit colis.
> Source : [[2026-11-03-qamar-v2-testing]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## Calcul (fichier fourni par la formation)

1. Cout total unitaire = prix produit + livraison (exemple : 3 EUR + 4 EUR = **7 EUR**).
2. Prix de vente = cout x3-4, arrondi en ,99/,90 (**29,99 EUR** dans l'exemple ; paliers 24,99 / 29,99 / 34,99 / 39,99).
3. Ajouter une **marge de surete de 7 %** (frais Shopify/Stripe/apps).
4. → **ROAS BE = 1,43** : 100 EUR de pub doivent rapporter 143 EUR de CA pour etre a l'equilibre.

## Regle

- **Viser un ROAS BE le plus bas possible, ideal < 1,3-1,4** → cela impose un produit a forte valeur percue permettant x5-6 ([[valeur-percue-marge-x3]]).
- **Le ROAS prime sur tous les autres KPI** : « vous pouvez avoir une KPI consideree comme mauvaise et etre en tres bonne rentabilite » (077, [01:32]). Un CPM de 47 EUR au Canada est acceptable si le ROAS est bon ([[kpi-meta-seuils]]).
- Seuils de scaling exprimes en multiples du BE : 1,5× BE → +20 % de budget ; 2× BE → +40-50 % ([[arbre-decision-scaling]]).
- Corollaire : **la marge compte plus que le CA** ; Facebook sous-trace les ventes → verifier la rentabilite reelle en caisse, pas dans le reporting.
