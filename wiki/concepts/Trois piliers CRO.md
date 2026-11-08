---
type: concept
title: Trois piliers CRO
aliases: [Offre rareté trust, CRO testing, Ancre de prix, Decoy]
topics: []
knowledge_domain: ecommerce
cerveaux: [CREATION, TECHNIQUE]
relations:
  - {type: complète, target: "[[Fausse urgence]]"}
  - {type: complète, target: "[[Taux de conversion]]"}
  - {type: complète, target: "[[Upsell]]"}
created: 2026-07-20
updated: 2026-11-08
tags: [conversion, cro, boutique, offre]
---

# Trois piliers CRO : offre, rareté/urgence, trust

À mettre en place dès le testing. Source : [[wiki/sources/2026-07-20-qamar-boutique-module|module 4 Qamar]] (047 + coachings 050/051/148/149). Claims `cited`. Alimente le §4 (offre) du BRIEF NICHE.

## 1. Offre

- Image sous le bouton ATC qui **justifie la promo** (« Special Hiking Week -50 % ») + garantie 30 jours satisfait ou remboursé (peu la proposent ; rembourser sans discuter).
- Types : réduction / bundle même produit x2-x3 / BOGO / pack complémentaire — **adapter au produit** (chaussures → réduction ; assiettes → packs de 4/6/8).
- Ancre de prix à 3 niveaux (solo 48 / duo 83 / family 117 EUR : le 117 fait paraître 48 bon marché) (051).
- **Plafond de réduction France : -40 % idéal, -50 % max — -60/-70 % « fait direct scam »** (047, [14:04]) ; US/UK plus tolérants. Converge avec le constat Reddit de La Meute : en France, promotion agressive = perçue comme arnaque.
- Coût pub moyen d'une vente ≈ 13-14 EUR (051) → plancher prix 25-30 EUR ([[Valeur perçue et marge x3]]).
- Levier offre avant de retester des créas : ex. 29,99 → 34,90 + cadeau + livraison 4,90 (030).

### ⭐ La 3e offre est un LEURRE (decoy) — coaching 149

Une offre qui ne se vend **jamais** se garde quand même : sa fonction est de faire paraître **l'offre du milieu moins chère**. Effet d'ancrage, pas une offre réelle (licite : elle est achetable au prix affiché).

**Répliquer l'offre du concurrent, pas seulement sa page** : mêmes cadeaux, même structure de bundle. Inventer son propre pack est un second temps, après validation — innover dès le départ fait que le marché compare et décroche. Offre gagnante observée chez deux leaders FR : **1 acheté = 1 offert**.

**Justifier l'offre** par un mini-visuel sous le bouton (une occasion datée et vraie). ⚠️ Changer d'offre trop souvent **casse l'apprentissage de Meta** — et l'équivalent Google : cohérence annonce → page ([[Phase d'apprentissage]]).

**Psychologie des prix** (148) : jamais de prix rond ni de décimales issues d'un calcul de bundle (60,20 EUR). Terminer en **.99** ou **.90/.95**. À l'inverse, afficher les **cadeaux à prix ronds** (10 EUR) — signale une valeur réelle.
- Terminaison des prix : jamais de prix rond, tout prix affiché finit en ,95 ou ,99, prix barrés, valeurs de cadeaux et totaux de pack compris ; devise explicite hors États-Unis. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 7, yassine § offres) **Arbitrage de Raji du 2026-11-08 : adopté partout**, à la place de la règle « x4,90 / x9 selon les codes de la niche » de `02_CERVEAU_CREATION_ET_CONVERSION/offres.md` § 5 ; promotion et mise à jour des prix Chateliers et Calinuage à faire séparément (fiche `docs/superpowers/reconciliation/2026-11-08-02-CREATION.md`).
- Un libellé d'offre fort se reprend mot pour mot (« 2+1 OFFERT »), on ne l'affadit pas ; s'il devient faux avec les vrais prix, on renomme l'offre, on n'affiche pas un calcul faux. L'abonnement se place après les offres de pack et n'est jamais coché par défaut. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 7, yassine § offres)


## 2. Rareté / urgence

- **« Seulement si c'est vrai. Il ne faut pas mentir sur la rareté ou sur l'urgence »** (047, [05:54]) — aligné avec le veto [[Fausse urgence]].
- Corrections en coaching : chrono figé « offre flash » = « ça fait fake », à enlever (050) ; compteur « 40 personnes en train de commander » du concurrent = faux, ne pas copier (051).
- ⚠️ Contradiction interne flaguée : la vidéo 039 fait installer « il reste peu d'articles disponibles » sans vérifier le stock — notre règle : uniquement si l'info est réelle.

## 3. Trust

- Logos des transporteurs RÉELLEMENT utilisés (Colissimo/Chronopost — vérifié sur ses propres commandes).
- Badge nombre d'avis : **uniquement à partir de 100+ avis réels** (en dessous, ça baisse la conversion) ; slider Trustpilot réservé à la phase marque.
- Témoignages courts (2 lignes) placés tôt ; conformité : [[Avis importés et conformité]].
- « Vu dans les médias » : ne pas inventer (le concurrent qui l'affiche est « probablement faux », 051).
- Claims autorisées seulement si vraies : « recommandé par les pédiatres », « résultats en 1 semaine » (050) — même famille que [[Preuve invérifiable]].
- La garantie se place à côté du prix, jamais en pied de page ni dans la FAQ ; « satisfaction garantie » ne veut rien dire ; au moins deux sources d'autorité réelles (tests, normes, ancienneté, « + de N clients » vérifiable). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § cro-pdp § 8 erreurs, yassine § grille psycho)


## Frictions à supprimer (045-047)

Livraison 0 EUR en testing (puis tester 3,99-4,99) · max 4 choix de couleurs (idéal 2-3) · bouton share OFF · produits recommandés en haut OFF · bouton « acheter maintenant » OFF · comptes clients OFF · barre de recherche OFF · panier en tiroir · images JPEG < 300 Ko.

## Sources

- [[wiki/sources/2026-07-20-qamar-boutique-module]] — les 3 piliers, decoy, frictions.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 7, yassine § offres et § grille psycho, cro-pdp : terminaisons de prix, libellés d'offre, place de la garantie.


## Concepts liés

- [[Fausse urgence]] — relation déclarée `complète` : la frontière du pilier 2.
- [[Panier moyen]] / [[Upsell]] — le bundle comme levier de panier.
- [[Les gens ne lisent pas]] — le pilier invisible : le branding-gate.
- [[Buy box]] : les trois piliers mis en scène au premier écran de la fiche.
