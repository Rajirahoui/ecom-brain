---
type: plan
title: Campagne 28, recherche produit Qamar v2 sur TrendTrack
created: 2026-11-14
statut: fait, en attente du choix produit de Raji
---

# Campagne 28 : recherche produit Qamar v2 (TrendTrack, dernier jour)

## Pourquoi
La formation Qamar Ecom v2 (source : `Downloads/Obsidian Meta 1/Obsidian-Meta-1/raw/formation-qamar-ecom-v2/008` a `024`) remplace la methode v1. TrendTrack s'arrete le **15/11 vers 20 h 45** avec **20 510 credits** restants : tout ce qui depend de lui se fait avant, le reste apres.

## Arbitrages de Raji (14/11)
- Marche de lancement : **Europe ouverte**, on prend pour chaque produit le pays europeen le plus vide.
- Methodes : **Early Market + Proof Market**. Seasonal et Angle Switch ecartes.
- Prix de vente plancher : **40 EUR**.
- Oreiller cervical (c27) et kit compression voyage : **re-mesures** et classes avec les autres.

## Phase A : extraction TrendTrack (avant le 15/11 20 h)
| Etape | Filtres (Qamar v2) | Credits estimes |
|---|---|---|
| Early Market | 7 pays visiteurs US, UK, CA, AU, DE, FR, NL · trafic < 20 K · boutique < 4 mois (age produit date ensuite) · > 60 ads Meta actives | ~8 000 |
| Proof Market | memes pays · trafic 10-50 K · boutique 4-12 mois · > 60 ads | ~8 000 |
| Re-mesure c27 + kit compression | fiches des acteurs deja connus | < 100 |
| Reserve finalistes | best-sellers, pages Meta, courbes | ~4 400 |
Astuce formation appliquee : lancer aussi sans plancher d'ads, trie par ads, pour attraper les 49-60 en montee. Routes internes gratuites (`shops/trending`, `websites/infos`, `website/products`) en priorite, API publique en complement. Tout est ecrit dans `_donnees/` : apres la coupure, plus aucune dependance a TrendTrack.

## Phase B : crible (sans TrendTrack)
1. **Gate HALAL et vetos** (V1 a V5 de `Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion`) : exclus d'office labo, cosmetique, ingere, allegation sante, licences, mode femme, bijou, chien, vetement religieux.
2. **Criteres Qamar** : boutique de drop partie de zero, ratio actives/inactives, nombre d'ads > 1 mois, courbe stable ou en hausse, le moins brande, anti-scam (pas de vente sous x1,5).
3. **Ads Library pays par pays** (FR, DE, NL, BE, IT, ES, AT, CH, IE) : 0 concurrent direct installe, ou 1-2 recents. Choix du pays cible par produit.
4. **AliExpress** : Choice, note >= 4,8, >= 100 commandes, prix courant (jamais le prix bienvenue), vente >= 40 EUR et >= x3 du cout livre.
5. **Grille impulsion 63 points** + score Qamar /10, top 3.

## Livrable
`Recherche.xlsx` au format ECOM BOSS intact (colonnes ajoutees : methode, pays cible, score Qamar /10, grille /63), `Synthese.md`, `_donnees/`. Puis ingest de la v2 dans `wiki/`.

## Execution (GO de Raji le 14/11, execution native)
- [x] A0 depart 20 510 credits. Routes internes V2 RETIREES (410 GONE, TrendTrack V3) : tout passe par l'API publique
- [x] A1+A2 Early et Proof en une passe par PRODUIT (`/v1/products/query`, date de creation du produit = critere v2) : `produits_large.jsonl` 1 199 lignes (7 pays) + reserve `produits_europe_hors7.jsonl` 368 lignes
- [x] A3 crible local `crible.json` (467 survivants) + gate manuel (83 exclus) = `classement.json` 384 ; compteurs ads actives / > 30 j / inactives par landing page `compteurs.json`
- [x] A3 bis concurrence EU par mot-cle local et pays (`scan_eu.json`, `scan_eu2.json`), vendeurs par produit (`vendeurs_par_produit.json`), ads + medias des finalistes (`finalistes/`, `medias/` 14 videos), fiches boutiques
- [x] A4 re-mesure `remesure.json` (oreiller c27 : 4 installes en FR = NO-GO copie ; Rhona 1 195 actives)
- [x] A5 14/11 soir : 5 502 credits restants, inventaire fait. Scripts dans `_donnees/scripts/`
- [x] B1-B5 (14/11 nuit) : Ads Library 52 requetes (`adlibrary_eu.json`), AliExpress 14 recherches + 5 fiches (`aliexpress.json`, `aliexpress_fiches.json`), classeur `Recherche.xlsx` 9 lignes 0 vide, `Synthese.md`. Statut : en attente du choix de Raji

## Hors perimetre
Seasonal (ete 2027), Angle Switch, Noel 2026 (delai AliExpress incompatible avec une livraison avant le 24/12).
