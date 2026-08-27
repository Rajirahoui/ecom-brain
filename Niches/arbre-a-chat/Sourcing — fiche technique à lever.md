---
type: tache
title: Sourcing — la fiche technique à lever avant toute copy
niche: arbre-a-chat
statut: partiellement levé — 26/08 ; reste la matière précise
updated: 2026-08-26
tags: [ecom, sourcing, arbre-a-chat, bloquant]
---

# 🔧 Sourcing — la fiche technique à lever

> **Bloquant.** Tant que ce fichier n'est pas rempli, la bande de prix 199-289 € du [[BRIEF NICHE]] § 0
> n'est pas justifiée, et **aucune fiche produit ni copy ne s'écrit**.

## Les 3 références de la campagne 11

| Réf AliExpress | Prix annoncé c11 | Ventes | État au 24/08 |
|---|---|---|---|
| `1005009660693142` — **le héros** | **59,39 € livré** | 4 000 | ⚠️ « indisponible dans ta localisation » |
| `1005012800706033` — XXL 255 cm | 75,35 € | — | ⚠️ idem |
| `1005009530203939` | 54,39 € | 600 | ⚠️ idem |

**Ce que le test du 24/08 établit, et ce qu'il n'établit pas.** Les trois pages **se chargent** et
rendent un vrai message AliExpress (« Lo sentimos, este artículo actualmente no está disponible en tu
ubicación ») — ce n'est **pas** un CAPTCHA. Mais la session du scraper résout en locale **ES**, donc
le message peut vouloir dire « mort » comme « invisible depuis l'Espagne ». Contrôle passé : une
recherche `coussin chat` depuis la même session rend 32 fiches avec prix — la session fonctionne.
Contrôle non concluant : la recherche se re-bannit (CAPTCHA) au bout de 2-3 requêtes, donc impossible
d'ouvrir une fiche arbre à chat trouvée depuis cette session pour comparer.

**Conclusion honnête : indéterminé.** À trancher depuis un navigateur français.

## ✅ Relevé du 26/08 — Playwright extension, session Chrome FR

> La fiche **est vivante**. Le « indisponible dans ta localisation » du 24/08 était bien un artefact
> de la locale ES du scraper, pas une référence morte. Source brute : `source/1005009660693142.json`.

| Donnée | Relevé | Statut |
|---|---|---|
| **La fiche s'ouvre-t-elle ?** | **oui** — locale FR/EUR, page complète rendue | ✅ |
| **Matière** | tableau AliExpress : « Bois ». **Libellé générique, non qualifié.** | ❌ **non tranché** |
| **Hauteur totale** | 184 cm (libellé de variante ; pas de cote détaillée au tableau) | ⚠️ partiel |
| **Poids du produit** | absent du tableau | ❌ |
| **Diamètre des poteaux** | absent du tableau | ❌ |
| **Poids supporté annoncé** | absent du tableau | ❌ |
| **Prix livré France, variante retenue** | **70,39 €** (184 cm), livraison **gratuite** | ✅ |
| **Délai affiché** | **28 août → 4 sept**, soit **2 à 9 j**, **expédié depuis la France** | ✅ |
| **Ventes + note** | 4,9/5 · 876 avis · +4 000 ventes produit · +3 000 vendeur | ✅ |
| Marque | **PAWZ Road** (marque réelle, pas un no-name) | ✅ |

### Le piège de variante, payé une deuxième fois

| Variante | Prix affiché | Prix barré |
|---|---|---|
| 136 cm (celle de la vignette) | 51,39 € | 61,28 € |
| **184 cm (celle qu'on vendrait)** | **70,39 €** | 83,33 € |

**+37 %.** Le 59,39 € retenu en campagne 11 était la variante d'entrée. Le ×4 se recalcule sur 70,39 €.

### Ce que le relevé change

- **×4 = 281,56 €.** La bande 199-289 € du BRIEF § 0 tient, mais **seulement par son plafond**.
  À 239 € on est à **×3,4**, pas ×4.
- **Expédition depuis la France, 2-9 jours, port gratuit.** C'est le vrai gain du relevé : le délai
  ≤ 30 j du gate HALAL n'est plus un risque, il devient un **argument de vente** face aux 3-6 semaines
  du dropshipping standard. À décomposer honnêtement dans la promesse (V4).
- **La question qui décide reste ouverte.** Un aggloméré-moquette ne se vend pas 239 €, et
  « Bois » ne tranche pas entre aggloméré, contreplaqué et massif. Le module description longue
  d'AliExpress ne se charge pas sans session connectée.

> [!warning] Les 5 champs manquants ne s'inventent pas
> Matière précise, poids, diamètre des poteaux, poids supporté : **ils ne figurent nulle part dans la
> fiche AliExpress**. Aucune copy, aucune fiche produit ne les affirme tant qu'ils ne sont pas relevés
> à la source. Champ vide dans `source/*.json` → champ vide sur le store.

### Comment lever les 5 derniers champs

PAWZ Road est une marque réelle qui vend en direct — les cotes complètes existent côté marque
(Amazon FR, site PAWZ Road), pas côté AliExpress. C'est un croisement légitime : même marque,
même référence produit.

## ⚠️ La contradiction de plancher Shopping à trancher en même temps

Deux relevés du dossier ne mesurent pas la même chose, et le dossier les a traités comme s'ils
étaient interchangeables :

| Relevé | Requête mesurée | Q1 | Médiane | Q3 |
|---|---|---|---|---|
| c11 (21/08) | `arbre à chat **XXL**` | 198 € | **284 €** | 299 € |
| c14 (24/08) | `arbre à chat` | 75 € | **101 €** | 148 € |

**Les deux sont probablement justes** — ce sont deux marchés différents, et c'est précisément ce que
le teardown a démontré (« XXL » désigne un objet à 77 kg vendu 399-729 €).

**Mais c'est le 101 € qui nous concerne**, puisque la tête retenue est `arbre a chat` et que le canal
d'entrée est le **Shopping sur cette requête**. Le ×4,2 de la c11 se comparait à un marché que nous
avons décidé de ne pas viser.

**Conséquence à assumer** : vendre 239 € face à une médiane Shopping de **101 €** sur notre propre
requête, c'est un facteur **2,4× le marché** — pas le confortable « 5 % sous la médiane » que la
stratégie générale recommande. Trois issues possibles, à trancher avec la fiche technique en main :
1. le produit justifie réellement le premium (matière, stabilité) → on tient 239 € et on l'argumente ;
2. le produit ne le justifie pas → **re-sourcer** vers un produit qui le justifie ;
3. on descend la bande de prix → mais alors le ×4 impose un sourcing **sous 50 €**, et le précédent
   chezchat (125-129 €, campagne coupée, trafic −82 %) dit que le CAC n'y est pas payable.

## Prochaine action

1. Relever matière / poids / diamètre poteaux / poids supporté chez **PAWZ Road** (Amazon FR ou site
   de marque), consigner dans `source/1005009660693142.json`.
2. Matière qualifiée → trancher entre les 3 issues ci-dessus, puis écrire le § 4 Offre du BRIEF.
