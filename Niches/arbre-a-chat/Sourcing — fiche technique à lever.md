---
type: tache
title: Sourcing — la fiche technique à lever avant toute copy
niche: arbre-a-chat
statut: levé — 28/08 ; matière tranchée (aggloméré) → arbitrage produit chez Raji
updated: 2026-08-28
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

## ✅ Relevé du 28/08 — PAWZ Road sur Amazon FR (ASIN B0CQXKC4FD, même modèle)

> Croisement légitime : même marque, même famille 136/164/184 cm, même configuration
> (7 poteaux sisal + 2 condos + 2 perchoirs + 1 hamac). Consigné dans `source/1005009660693142.json`.

| Donnée | Relevé | Statut |
|---|---|---|
| **Matière structure** | **« solid particle board » = PANNEAU DE PARTICULES (aggloméré)** + peluche + sisal 100 % naturel | ✅ **tranché** |
| **Poids du produit** | **10 kg** (pas les 15-20 kg supposés en c11) | ✅ |
| **Dimensions** | 53 L × 43 l × 184 H cm · 8 niveaux · condo 53 × 30 × 25 | ✅ |
| **Poids supporté annoncé** | **aucun chiffre fabricant** — seulement « 4-5 grands chats », « Maine Coon 15-22 lbs » | ✅ (constat : non publié) |
| **Diamètre des poteaux** | non publié nulle part | ❌ commande test seulement |
| **Prix public du même produit** | Amazon FR **109,99 → 162,25 €** selon variante (combo L/gris indispo au 28/08) · AliExpress **70,39 € livré** | ✅ |
| Entretien | « Spot Clean Only » — housses **non** déhoussables | ✅ |

### Le verdict que ce relevé impose

**L'issue 1 (« justifier 239 € ») est morte sur CE produit.** Trois raisons cumulées :
1. **Aggloméré-peluche** — exactement le cas que le BRIEF § 0 nommait tueur du prix ;
2. **10 kg** — plus léger encore que supposé, à l'opposé du positionnement « massif » ;
3. **Produit brandé PAWZ Road, trouvable partout** : 70 € AliExpress, 109-162 € Amazon — une
   recherche d'image inversée nous met à **+120 % sur le même objet identifiable**. Ce n'est plus
   un écart à la médiane de marché, c'est un écart au prix affiché du même produit.

Corollaire gate : « poids supporté » n'étant publié par personne, **aucune fiche ne l'affichera
sans mesure réelle** — et la promesse « stable/massif » exige un produit qui l'incarne.

### Les 2 issues restantes (issue 1 éliminée)

| Issue | Ce qu'elle implique | État |
|---|---|---|
| **Re-sourcer vers un produit qui incarne « meuble »** (bois véritable, design salon, non brandé/OEM) | c'est le positionnement CHATELIER déjà acté (§ 0) et la direction visuelle de la maquette design ; sourcing plus cher accepté si ×4 tient sur une bande 249-329 € | **RECO** |
| Descendre la bande de prix | ×4 impose sourcing < 50 € → produit encore plus bas de gamme, et chezchat prouve le CAC impayable à 125-129 € | déconseillé |

## Prochaine action

1. **Arbitrage Raji** entre les 2 issues (reco : re-sourcer).
2. Si re-sourcing : chercher arbre **bois véritable / design salon, non brandé** (1688/OEM, fabricants
   EU, gammes « wood cat tree ») — l'analyse marché internationale (étape 3 de la séquence du 28/08)
   nourrit directement ce choix : on regarde ce que les gagnants US/DE/NL vendent et à quel prix.
3. Puis § 4 Offre du BRIEF avec le produit arbitré.

## Vidéos fournisseur — à récolter (ajouté le 2026-08-29)

État au 29/08 : **aucun fichier vidéo au vault**. `source/1005009660693142.json` est un extrait de 2,8 ko
sans média ; `refs/le-massif/` ne contient que 12 images fixes. Les emplacements sont dessinés dans la
maquette, ils attendent les rushes.

À télécharger dans `refs/le-massif/video/` en même temps que la commande test :

| Source | Ce qu'on cherche | Sert à |
|---|---|---|
| Fiche AliExpress **S1** `1005012878396263` | plan produit tournant, montage, chat en usage | galerie fiche (« Le montage ») |
| Fiche AliExpress **ancre murale** `1005009545492920` | pose du parcours, chat qui grimpe | fiche parcours + hero accueil |
| **Commande test**, filmée par nous | le carton qui s'ouvre, le montage réel, le chat qui saute | « Il saute » — la seule preuve que personne ne peut copier |

**Gate sur toute vidéo fournisseur** (rappel `00_CERVEAU_MERE/04_Conformité HALAL`) : aucune femme à
l'image, aucun visage d'homme visible. Beaucoup de rushes arbre à chat sont chat-seul et passent tels
quels ; les autres se recadrent (mains, plan large de dos) ou se jettent. Une vidéo ne bénéficie
d'aucune tolérance que l'image fixe n'aurait pas.

**Règle d'usage retenue après le teardown svato** : une vidéo n'est pas un habillage, elle sert à
prouver le mécanisme au moment du doute. Si elle ne lève pas une objection identifiée au mining, elle
ne va pas sur la fiche.
