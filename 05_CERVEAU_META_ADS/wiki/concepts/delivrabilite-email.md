---
type: concept
title: Delivrabilite email — le seuil des 35 %
created: 2026-07-20
updated: 2026-07-20
tags: [email-marketing, klaviyo, delivrabilite, spam]
sources: [[2026-07-20-qamar-email-marketing-module]]
---

# Delivrabilite email — le seuil des 35 %

Source : module Email marketing Qamar (100). Claims cited.

## La regle

**Toujours rester au-dessus de 35 % de taux d'ouverture.** En dessous (30 %, 29 %...), le risque de bascule en spam augmente — ce sont les algorithmes de Gmail, Yahoo et Microsoft qui arbitrent, pas Klaviyo.

La reponse n'est jamais « envoyer plus », c'est **mieux segmenter** : exclure les non-ouvreurs des envois pour remonter mecaniquement le taux.

## Segments de base (auto-actualises, illimites)

| Segment | Condition Klaviyo | Usage |
|---|---|---|
| Ouvreurs | `Opened email at least 2 times in the last 30 days` | Cible principale des campagnes |
| **Non-ouvreurs** | `Opened email 0 times in the last 30 days` | **A exclure de tous les envois** |
| Clickers | `Clicked email at least once in the last 30 days` | Segment chaud |
| Acheteurs | `Placed order at least once over all time` | Cross-sell, fidelisation |
| Acheteurs d'un produit | `Ordered product` + filtre produit | Sequences ciblees |

## Hygiene d'envoi

- **Calendrier editorial mensuel** melangeant informer / eduquer / promouvoir / engager. La promo seule fait chuter l'engagement, puis la delivrabilite.
- **Lien de desabonnement obligatoire** : mieux vaut un desabonnement qu'un signalement spam, qui degrade durablement la reputation d'expediteur.
- Page de confirmation d'inscription : inviter a verifier les spams et a mettre l'expediteur en boite principale.
- **100 Ko max par email** — au-dela, Gmail tronque le message en plein milieu (« clipping »).
- Double opt-in (RGPD) : moins d'adresses collectees, mais liste nettement plus engagee.

Parallele utile : la delivrabilite email fonctionne comme le score de page cote Meta ([[compte-pub-restreint]]) — un signal de qualite degrade se paie en diffusion, pas en avertissement.
