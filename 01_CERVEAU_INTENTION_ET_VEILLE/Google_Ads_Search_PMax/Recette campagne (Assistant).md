---
type: recette
title: Recette campagne Google, plan JSON pour l'Assistant
cerveau: INTENTION
updated: 2026-11-24
tags: [google-ads, shopping, search, campagne-google, assistant]
---

# Recette campagne Google : produire `campagne-google.json`

> [!abstract] Mission
> Une niche, un plan de campagne chiffré que le vérificateur contrôle et que Cortex lit pour créer la campagne en pause. Cette recette produit le fichier, rien d'autre.
>
> **Entrées** : le [[BRIEF NICHE]], la fiche de marge (`04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md`), `Niches/<niche>/SEO menu et collections.md`, l'étude de la niche, les produits Shopify lus en lecture seule (`~/.shopify-<niche>.env`).
> **Sortie** : `Niches/<niche>/campagne-google.json` (euros, 2 décimales : seuils et dépenses en HT, `prix` = prix de vente affiché TTC), trace `Niches/<niche>/verif-campagne_google.json`.
> **Cerveau de rattachement** : [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!danger] Interdit
> Aucune écriture Google Ads, aucune écriture Shopify, aucun appel à l'API Google Ads depuis cette recette. Shopify se lit seulement. La campagne se crée en pause côté Cortex, et seul Raji l'active.

## 1. Lire

1. Le BRIEF NICHE : persona, angle, offre, preuve. Les annonces n'affirment que ce qu'il établit.
2. La fiche de marge : `prix`, `remise_max`, `cout`, `frais_paiement`, `provision_retours` de chaque produit.
3. `SEO menu et collections` : les collections qui deviennent des groupes Search, leurs URL, leurs produits.
4. L'étude de la niche : mots de départ et mots à exclure.
5. Shopify en lecture : handles, titres, prix réels. Un handle absent de la boutique ne va pas dans le plan.
6. La balise `<!-- params:{…} -->` de la consigne : `compte` (identifiant client Google Ads, 10 chiffres), `adresse` (adresse Google de la connexion), `merchant_id` et `offres` (liste `{offre, feed_label, titre}` lue par Cortex dans le Merchant Center). **Recopier ces valeurs telles quelles** : `compte` et `merchant_id` dans le plan, et pour chaque produit retenu l'`offre` et le `feed_label` de la ligne de `offres` dont le titre correspond. Jamais d'identifiant déduit ou inventé ; une `offre` ou un `feed_label` absent de `offres` : le produit n'entre pas dans le plan (Cortex refuse « offre inconnue du Merchant » à la création).

## 2. Calculer (euros)

Le plan porte le **prix de vente affiché** (TTC ; identique au HT tant que le store est en franchise en base). Les seuils (`coupe`, `perte_acceptee`) et la dépense se comptent en euros HT.

`k = 1,2` si `tva_recuperable` est faux (franchise en base, défaut), `1` sinon. `floor2(x)` arrondit vers le bas au centime.

| Champ | Formule |
|---|---|
| `marge_nette` | `prix - remise_max - cout - frais_paiement - provision_retours` |
| `cpc_plafond` | `floor2(marge_nette × 0,01 ÷ k)` |
| `coupe` | `floor2(2 × marge_nette ÷ k)` |
| plafond d'un mot Search | `floor2(médiane des marges des produits du groupe × 0,01 ÷ k)` |

Toute enchère (`enchere_depart`, `mots[].enchere`) reste au plus égale à son plafond. Un produit dont `marge_nette <= 0` ou `cpc_plafond < 0,01` va dans `shopping.hors_campagne` avec sa `raison`, jamais dans `produits`. Le vérificateur recalcule tout, tolérance 0,01 : les champs calculés ne sont jamais crus.

## 3. Structurer : 80/20

- `repartition` : 80 % Shopping, 20 % Search du `budget_jour_total`. Un autre partage exige un `motif` écrit.
- Shopping : un nœud par produit retenu (une fiche isolable, coupable seule). Search : un groupe par collection, mots en `exact` ou `expression`, 10 à 15 titres de 30 caractères au plus, 2 à 4 descriptions de 90 au plus.
- Annonces : aucune fausse urgence, aucun chiffre absent de la page, aucun mot interdit (liste miroir de Cortex dans le vérificateur), zéro cadratin.
- `fenetre` : `fin` entre `debut_prevu` + 7 j et + 21 j ; `budget_jour_total × jours <= perte_acceptee` ; `perte_acceptee >= Σ(enchere_depart ÷ 0,01)` ; `budget Shopping × 7 >= max(enchere_depart ÷ 0,01)`.
- `regles` : valeurs de passage `jours_sans_toucher` 7, `clics_min` 100, `multiple_marge` 2, `negatif_clics` 10, `mention` « valeur de passage ».

Méthode et justification : [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google|Structures de campagnes Google]] § 5 (budget de test, fenêtre, règles de décision) ; pilotage ensuite : [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe|Pilotage des enchères et coupe]] § 3 (fenêtre d'observation) et § 4 (rendement, trois issues).

## 4. Vérifier

```
python3 _Scripts/verifier_metier.py campagne_google Niches/<niche>
```

Code 0 et trace sans faute exigés avant que l'Assistant propose la création. Une faute se corrige dans le plan, pas dans la trace : modifier le fichier change son hash et périme la trace.

## 5. Definition of done

- [ ] Toutes les formules recalculées par le vérificateur, zéro faute.
- [ ] Produits sous seuil en `hors_campagne` avec raison.
- [ ] 80/20 (ou motif), fenêtre de 7 à 21 jours, perte acceptée couvrant budget et enveloppe d'enchères.
- [ ] Aucune écriture Google Ads ni Shopify faite pendant la recette.
