---
type: recherche
title: "Campagne 18 : familles déco à mots-clés précis, pour une campagne Search"
cerveau: NICHE
date: 2026-10-18
tags: [recherche, google-ads, search, mots-cles, deco, campagne-18]
---

# Familles déco à mots-clés précis (Search)

Demande de Raji, le 2026-10-18 : la table basse n'a pas assez de recherches précises, il faut d'autres objets déco où les recherches détaillées ont du volume. L'objectif est une campagne **Search** avec des mots-clés en correspondance exacte, selon la méthode de Melik Nakhla (`wiki/sources/2026-10-18-meliknakhla-google-ads-search`). Contexte : [[04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-16 — Campagne 18 (déco et jardin × Shopping actif FR)/Synthèse|Synthèse de la campagne 18]] · hub [[00_Cerveau NICHE]].

**Méthode.** Ubersuggest, France (locId 2250), langue fr, relevé du 2026-10-18. Pour chaque tête, on garde les variantes à **200 recherches/mois ou plus**, sans nom d'enseigne (IKEA, Gifi, Leroy Merlin, Maisons du Monde, Action…).

**Limites.**
- Ubersuggest n'est pas Google. Le CPC se revérifie dans Keyword Planner avant toute décision ([[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention|Critères volumes et intention]]).
- Les variantes d'écriture (accents, pluriels) se comptent séparément et ne sont pas additionnées ici.

| Famille | Tête (vol./mois · CPC) | Variantes précises ≥ 200, hors enseignes | Les plus fortes |
|---|---|---|---|
| **Panneau acoustique** | 22 200 · 0,53 € | 34 variantes, 39 190 recherches | en bois 9 900 · bois 8 100 · mur 5 400 · plafond 1 900 · muraux 1 300 · déco 880 |
| **Paravent** | 33 100 · 0,37 € | lecture à l'œil, liste non tronquée | intérieur 22 200 · extérieur 14 800 · en bois 6 600 · bois 5 400 · japon 2 400 · rétractable 2 400 · japonais 1 900 · terrasse 1 900 |
| **Papier peint panoramique** | 49 500 · 0,87 € | 53 variantes, 29 400 recherches | tendance 2 900 · chambre 1 900 · salon 1 600 · forêt 1 000 · sur mesure 1 000 · montagne 880 · jungle 720 |
| **Horloge murale** | 22 200 · 0,28 € | 52 variantes, 36 190 recherches | design 4 400 · grande 2 900 · numérique 2 400 · originale 2 400 · vintage 1 900 · design luxe 880 |
| Miroir sur pied | 22 200 · 0,22 € | peu de variantes précises, beaucoup d'enseignes | grand 1 300 · en bois 1 000 · doré 590 · blanc 480 · LED 390 |
| Tapis berbère | 14 800 · 0,67 € | variantes faibles | maroc 1 000 · beige 1 000 · laine 590 |

## Lecture

- **Panneau acoustique, paravent, papier peint panoramique et horloge murale** passent le plancher de 15 000 sur la tête et ont une longue liste de variantes précises à volume. Ce sont les quatre qui collent à la méthode.
- **Paravent** : les clics les moins chers du lot (0,2 à 0,4 € sur la plupart des variantes). maisonparavent.fr (Synthèse, ligne Déco) est déjà en pub Shopping. ⚠️ « paravent pour baignoire » (14 800) désigne un pare-baignoire en verre, un autre produit.
- **Panneau acoustique** : déjà retenu en GO à la campagne 11 (2026-08-21) sur preuve bymydeco et naturewall. Vendu en lots, donc le panier monte.
- **Papier peint panoramique** : déjà repéré à la campagne 10, avec une réserve « semi-roi Photowall ». Le produit se fabrique à la taille du mur, ce qui complique le dropshipping.
- **Horloge murale** : le signal concurrents le plus fort de la campagne 18, mais le panier est plus bas (médiane Timeora 74 €). ⛔ « horloge murale rolex » (1 000 + 880) = contrefaçon, exclu par le gate HALAL.
- **Tapis berbère** : ⚠️ HALAL, description vraie. Un tapis tissé en usine hors du Maroc ne peut pas être vendu comme « berbère ». La recherche précise elle-même engage l'origine du produit.

## Table basse : export SEMrush complet (2026-10-18, soir)

Raji a connecté son compte SEMrush (essai) dans un Chrome dédié (port 9225, profil `~/.claude/pw-semrush-profile`). Les mots-clés ont été tirés par l'API interne du Keyword Magic Tool (`ideas.GetKeywords`, base `fr`, mode 0 = requête large, tri par volume). Script : `_donnees/semrush_pull_keywords.mjs`.

- **52 904 mots-clés** contiennent « table basse ». Le compte d'essai plafonne à **10 000 lignes**, tirées dans l'ordre du volume : la 10 000e est à 10 recherches/mois. Fichier : `_donnees/semrush-table-basse-2026-10-18.csv`.
- Après retrait des enseignes et de l'occasion (1 576 mots-clés, 210 620 recherches) et des recherches d'information (289, 17 720), il reste **8 135 mots-clés d'acheteurs, 1 244 960 recherches/mois**. **355 dépassent 500 recherches/mois.**
- La conclusion « pas assez de recherches précises » ne tient pas : les sous-familles sont nombreuses et leurs clics coûtent 0,20 à 0,45 $.

| Sous-famille | Recherches/mois (famille) | Tête | CPC moyen |
|---|---|---|---|
| ronde | 128 760 | `table basse ronde` 27 100 | 0,28 $ |
| verre | 98 330 | `table basse en verre` 9 900 + `verre` 9 900 | 0,39 $ |
| relevable | 74 480 | `table basse relevable` 27 100 · `relevable extensible` 4 400 | 0,27 $ |
| marbre | 40 110 | `table basse marbre` 9 900 | 0,44 $ |
| gigogne | 34 940 | `table basse gigogne` 9 900 · `gigogne ronde` 1 900 | 0,33 $ |
| rangement / coffre | 32 340 | `table basse avec rangement` 4 400 · `coffre` 2 400 | 0,22 $ |
| bois massif | 24 120 | `table basse bois massif` 6 600 | 0,44 $ |
| ovale | 15 540 | `table basse ovale` 6 600 | 0,30 $ |

⚠️ **Travertin : SEMrush est aveugle.** Il donne 60 recherches/mois pour toute la famille, alors qu'Ubersuggest donne **14 800** à `table basse travertin` seul (9 900 à 18 100 selon le mois, de 09-2025 à 09-2026). C'est la famille que casakea.fr pousse en pub depuis le 30-11-2025. Keyword Planner tranchera.

## Choix de Raji : table basse relevable extensible (2026-10-18)

Le produit qui se transforme en table à manger. C'est la grappe la plus précise de l'export : un seul produit, une douzaine de façons de le décrire.

Mots-clés retenus, en exact. Les volumes sont des minimums SEMrush : écriture la plus recherchée seule, sans les variantes que Google regroupe.

| Mot-clé | Vol./mois |
|---|---|
| `[table basse relevable extensible]` | 4 400 |
| `[table basse extensible]` | 2 400 |
| `[table basse convertible]` | 1 900 |
| `[table basse transformable]` | 1 600 |
| `[table basse convertible en table à manger]` | 720 |
| `[table basse qui se transforme en table haute]` | 590 |
| `[table basse multifonction]` | 480 |
| `[table basse transformable en table haute]` | 390 |
| `[table basse relevable pour manger]` | 320 |
| `[table basse relevable extensible 8 personnes]` | 260 |
| `[table basse transformable en table à manger]` | 170 |
| `[table basse relevable avec rangement]` | 140 |
| `[table basse 3 en 1]` | 110 |
| `[table basse relevable extensible 10 personnes]` | 90 |
| `[table basse coffre relevable]` · `[table basse relevable coffre]` | 50 + 50 |

Écartés :
- `qui se lève` (1 600) et `qui se relève` (590) : ces recherches visent souvent un simple plateau relevable, moins cher.
- `table basse pour manger` et `à manger` : sens ambigu, peut désigner une table basse japonaise.
- `table haute et basse` : intention navigationnelle.

Le tiroir du modèle repéré par Raji sert d'argument dans l'annonce et sur la fiche, pas de mot-clé : les recherches qui combinent relevable et rangement totalisent 560 recherches/mois. Groupe « rangement » (`avec rangement` 4 400, `coffre` 2 400, `avec tiroir` 1 000) à tester à part, après les premiers résultats.

À vérifier avant lancement :
- volumes dans Keyword Planner ;
- poids du produit (souvent 40 à 60 kg) ;
- délai de 30 jours maximum ;
- coût d'un retour sous 14 jours ;
- tiroir réel, décrit tel quel (gate HALAL).

## Modèle repéré par Raji : Temu 601105158617610

Lien : https://www.temu.com/goods.html?goods_id=601105158617610. Fiche aspirée le 2026-10-18 dans `_donnees/refs/temu-601105158617610/` (8 photos, specs, OCR).

- 110,41 €, 280 vendus, marque MSFE, origine Shanghai. Vendeur et délai non relevés.
- Plateau relevable et **repliable** en deux (charnières dorées), caisson de rangement caché sous le plateau. **Pas de tiroir** : c'est un coffre à compartiments.
- Fermée : 100 × 50 × 48,5 cm. Plateau levé : **61,5 cm**. Poids 27,5 kg. Charge annoncée 100 kg.
- ⚠️ Le vendeur écrit « Dining Table For 8 people » sans donner la taille du plateau ouvert. À 61,5 cm de haut, ce n'est pas une table à manger standard (environ 75 cm), et 8 places ne sont pas crédibles sans la cote ouverte. HALAL, description vraie : rien de tout ça ne se reprend sans mesure.
- Photos : aucune femme, aucun visage. Textes anglais incrustés sur 02, 03, 04, 05 et 08, à refaire en français.

## Prochaine étape

Raji choisit une famille. Ensuite : CPC dans Keyword Planner, page Google réelle (annonces Search présentes ou non), fiche AliExpress, puis grille de validation Google.
