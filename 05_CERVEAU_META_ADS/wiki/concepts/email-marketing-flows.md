---
type: concept
title: Email marketing — les 3 flows et leur rendement
created: 2026-07-20
updated: 2026-07-20
tags: [email-marketing, klaviyo, retention, ltv]
sources: [[2026-07-20-qamar-email-marketing-module]]
---

# Email marketing — les 3 flows

Source : module Email marketing Qamar. Recette pas-a-pas : `_Ressources/Recette - Flows email Klaviyo.md`. Claims cited.

## Pourquoi

- L'email represente **15-30 % du CA** d'une marque e-commerce, a ~0 EUR de cout media → **marge ~50 %** contre ~30 % en acquisition Meta.
- Cas chiffre du formateur : 365 kEUR de CA sur 30 jours, dont **75 kEUR via l'email (~20 %)**.
- **Acquerir un nouveau client coute 7 fois plus cher que faire racheter un client existant** → l'email est le levier de [[ltv-lifetime-value]].
- **Prerequis de sequencement** : ne pas mettre l'email en place avant d'avoir valide un testing et d'etre rentable en pub — sinon on ralentit le rythme de testing (1/semaine minimum). C'est aussi un prerequis avant de scaler ([[arbre-decision-scaling]]).

## Les 3 sequences

| Flow | Declencheur | Sequence | Role |
|---|---|---|---|
| **Panier abandonne** | Started Checkout | **30 min → +5 h → +10 h** | Le plus rentable. 1 email = 1 objection (livraison, doute d'efficacite, prix) |
| **Welcome** | Inscription (pop-up a 45 s) | **immediat → +1 j → +1 j** | Coupon -10 %, 2e generateur de ventes |
| **Post-purchase** | Placed Order | **J+1 → J+4 → J+9/10** | Satisfaction et **reduction du SAV**, pas la vente. Le J+4 (reassurance livraison) desengorge le support |

Delais Klaviyo par defaut (3 h puis 2 jours sur le panier abandonne) explicitement juges **trop longs** : « plus le temps est long, plus la personne vous oublie ».

Filtre commun aux flows de vente : `Placed Order = 0 times since starting this flow` (stoppe la sequence des l'achat).

## Regles de conversion

1 email = 1 message = 1 objectif · attention reelle **3-5 secondes** · objet et preview qui intriguent **sans reveler le chiffre** · **mobile first** (60-90 % des lecteurs) + gestion du dark mode Gmail · offre et CTA **au-dessus de la ligne de flottaison**, second CTA en bas · benefices emotionnels puis fonctionnels ([[benefices-fonctionnels-vs-emotionnels]]) · pas de boutons reseaux sociaux (echappatoire) · **100 Ko max** sinon Gmail tronque l'email.

⚠️ Points GATE HALAL (urgence reelle, avis reels, delais tenus) : detailles dans la recette et dans [[avis-importes-et-conformite]].
