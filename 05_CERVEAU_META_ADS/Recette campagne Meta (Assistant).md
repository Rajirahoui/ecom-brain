---
type: recette
title: Recette campagne Meta, plan JSON pour l'Assistant
cerveau: META
updated: 2026-11-24
tags: [meta-ads, campagne-meta, assistant, test-creatives]
---

# Recette campagne Meta : produire `campagne-meta.json`

> [!abstract] Mission
> Une niche, un plan de test créatif chiffré que le vérificateur contrôle et que Cortex lit pour créer la campagne en pause. Cette recette produit le fichier, rien d'autre.
>
> **Entrées** : le [[BRIEF NICHE]] (§ 3 angles), la fiche de marge (`04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md`), le `README.md` des statiques (`Niches/<niche>/statiques/README.md`), les produits Shopify lus en lecture seule.
> **Sortie** : `Niches/<niche>/campagne-meta.json` (euros, 2 décimales), trace `Niches/<niche>/verif-campagne_meta.json`.
> **Cerveau de rattachement** : [[05_CERVEAU_META_ADS/00_Cerveau META|Cerveau META ADS]].

> [!danger] Interdit
> Aucune écriture Meta, aucune écriture Shopify, aucun appel à l'API Meta depuis cette recette. Shopify se lit seulement. La campagne se crée en pause côté Cortex, et seul Raji l'active. Aucune créa hors `Niches/<niche>/statiques/` ou `Niches/<niche>/creas-meta/sorties/`.

## 1. Lire

1. Le BRIEF NICHE § 3 : les angles. Une cellule = un angle ; les pubs n'affirment que ce que le BRIEF établit.
2. La fiche de marge : `marge_nette` du produit porté par l'angle (prix de vente affiché moins remise, coût, frais de paiement, provision retours).
3. Le `README.md` des statiques : fichier, texte principal, titre de la pub et page de destination de chaque statique, à recopier mot pour mot. `meta-coffret` n'entre dans le plan que si le coffret expédié contient une vraie boîte prête à offrir : alors, et alors seulement, `coffret_reel: true`.
4. Shopify en lecture : un handle de destination absent de la boutique ne va pas dans le plan.
5. La balise `<!-- params:{…} -->` de la consigne : `compte`, `pixel` et `page`. **Recopier ces valeurs telles quelles** dans le plan. Jamais d'identifiant déduit ou inventé.

## 2. Calculer (euros)

`k = 1,2` si `tva_recuperable` est faux (franchise en base, défaut), `1` sinon. `floor2(x)` arrondit vers le bas au centime.

| Champ | Règle |
|---|---|
| `cpa_cible` | `floor2(marge_nette ÷ k)` |
| `budget_test_par_crea` | entre `2 × cpa_cible` et `3 × cpa_cible` |
| `budget_jour_total` | somme des `budget_jour` des cellules |
| `perte_acceptee` | au moins `budget_jour_total × jours` (jours = `fin` moins `debut_prevu`) |

Chaque cellule finance son test : `budget_jour × jours >= budget_test_par_crea × nombre de pubs`. Si ce n'est pas le cas, **réduire le nombre de cellules, pas le budget**.

## 3. Structurer

- Une seule variable testée (`variable_testee` : `angle`, `visuel` ou `texte`). Avec `angle`, chaque cellule porte un angle différent ; avec `visuel`, tout le reste est identique d'une pub à l'autre ; avec `texte`, le fichier et l'URL le sont.
- Pub : `fichier` relatif à la niche (`statiques/…`), `sha256` du fichier (recalculé par le vérificateur), `texte`, `titre`, `url` (chemin `/products/…` seulement, sans schéma ni domaine : Cortex ajoute le domaine public de la boutique), `cta` `SHOP_NOW`.
- Textes : aucune fausse urgence ni fausse rareté, aucun avis ou chiffre inventé, aucune femme à l'image, zéro cadratin ; le vérificateur applique `_Scripts/regles_copy.py` et la liste de mots interdits.
- `regles` : valeurs de passage `ctr_bas` 0,8, `duree_min_jours` 4, `achats_min` 3, `stabilisation_jours` 3, `mention` « valeur de passage ».

Méthode et justification : [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Structures_Campagnes_Meta|Structures de campagnes Meta]] et [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Regles_Scaling_et_Budgets|Règles de scaling et budgets]].

## 4. Vérifier

```
python3 _Scripts/verifier_metier.py campagne_meta Niches/<niche>
```

Code 0 et trace sans faute exigés avant que l'Assistant propose la création. Une faute se corrige dans le plan, pas dans la trace : modifier le fichier change son hash et périme la trace.

## 5. Definition of done

- [ ] Toutes les formules recalculées par le vérificateur, zéro faute.
- [ ] Chaque cellule financée sur toute la fenêtre, perte acceptée couvrant le budget.
- [ ] `sha256` de chaque créa égal à celui du fichier sur le disque.
- [ ] Aucune écriture Meta ni Shopify faite pendant la recette.
