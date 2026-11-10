---
type: recherche
niche: stickers-carrelage
date: 2026-10-27
source: SEMrush Keyword Magic Tool, base France, API interne ideas.GetKeywords
tags: [mots-cles, semrush, carrelage-adhesif]
---

# Carrelage adhésif : export SEMrush complet (2026-10-27)

Suite de [[2026-10-24 — Stickers carrelage (niche retenue)]]. Le 24/10, on avait tiré 300 lignes par graine. Cette fois, on a tout tiré, jusqu'aux mots-clés à 0 recherche. Aucune graine n'a atteint le plafond de 10 000 lignes.

**Graines et nombre de lignes :** `carrelage adhesif` 3 936 · `dalle adhesive` 3 618 · `carreaux adhesifs` 2 395 · `credence adhesive` 1 304 · `sticker carrelage` 679 · `carrelage autocollant` 554 · `faience adhesive` 228.

**Fichiers :**
- `2026-10-27 — Carrelage adhésif — SEMrush FR complet.csv` : un mot-clé par ligne, avec le volume, le CPC, le KD, l'intention, la décision (garder ou non), la raison d'exclusion, le produit, la pièce, le motif et les graines.
- `_donnees-carrelage-2026-10-27/` : les JSON bruts, le script de tirage (`pull.mjs`) et le script de tri (`trier.py`). Relancer le tri : `python3 trier.py sortie.csv sortie.md`.

**Méthode de tri** (la même que pour la table basse, le 18/10) :
- On retire les enseignes et les marques (Leroy Merlin, Action, Brico Dépôt…), l'occasion, la colle et la pose, les recherches d'information (« comment », « peut-on ») et le décollage.
- On range ce qui reste par produit, puis par pièce et par motif.
- La colonne « dédoublonné » regroupe les variantes que Google compte comme une seule recherche : accents, pluriels, ordre des mots. On garde le plus gros volume du groupe. La colonne « brut » additionne SEMrush tel quel, ce qui surestime.
- `a_verifier = colle ?` signale les requêtes du type « adhésif pour/sur carrelage ». Elles peuvent viser de la colle à carrelage : il faut regarder la page de résultats Google avant de les viser.

## Lecture

- **Le cœur de la niche (carreaux adhésifs) fait environ 63 000 recherches par mois une fois les variantes regroupées**, et 133 000 en brut SEMrush. Le CPC moyen est de 0,17 $.
- **La cuisine pèse presque la moitié** (environ 29 600), surtout grâce à « crédence adhésive ». Viennent ensuite la salle de bain (environ 10 000), le mur sans pièce précisée (environ 3 700) et le sol (environ 2 100).
- **Les motifs pèsent peu en recherche.** Carreaux de ciment environ 1 400, imitation environ 570, métro 200, zellige 140, marbre 140. On achète sur photo (voir la note du 24/10) : les motifs servent sur la fiche et dans les créas, pas comme mots-clés.
- **Les dalles de sol (environ 16 000) sont un autre produit.** Ce sont des dalles PVC ou vinyle, souvent posées sur un ancien carrelage. On peut en faire une extension plus tard, mais ce n'est pas le cœur.
- **Les enseignes représentent 1 554 mots-clés et 12 450 recherches par mois.** Leroy Merlin, Action et Brico Dépôt dominent : une partie du marché passe par la grande surface de bricolage.


Retirés par motif :
- enseigne / marque : 1554 mots, 12450 recherches/mois
- colle / pose (pas le produit) : 311 mots, 470 recherches/mois
- information : 290 mots, 430 recherches/mois
- hors sujet : 29 mots, 50 recherches/mois
- retrait / nettoyage : 27 mots, 180 recherches/mois
- occasion / gratuit : 3 mots, 0 recherches/mois

## Par produit
| Groupe | Mots | Recherches/mois (dédoublonné) | Brut SEMrush | Têtes | CPC moyen |
|---|---|---|---|---|---|
| carreaux adhesifs (coeur) | 6634 | 62970 | 133420 | `credence adhesive` 9900 · `credence cuisine adhesive` 4400 · `adhesif pour carrelage` 3600 | 0.17 $ |
| sol / dalles (autre produit) | 2927 | 16020 | 42110 | `dalle pvc adhesive` 2400 · `dalle adhesive sol` 1300 · `dalle pvc adhesif` 1300 | 0.18 $ |
| credence en panneau (autre produit) | 88 | 500 | 730 | `credence adhesive effet bois` 110 · `plaque adhesive credence` 110 · `credence inox adhesive` 90 | 0.18 $ |

## Coeur de niche, par pièce
| Groupe | Mots | Recherches/mois (dédoublonné) | Brut SEMrush | Têtes | CPC moyen |
|---|---|---|---|---|---|
| cuisine | 1673 | 29600 | 57990 | `credence adhesive` 9900 · `credence cuisine adhesive` 4400 · `adhesif pour credence cuisine` 2900 | 0.18 $ |
| - | 3153 | 17460 | 34910 | `adhesif pour carrelage` 3600 · `carrelage adhesif` 3600 · `adhesif carreau` 2900 | 0.17 $ |
| salle de bain | 862 | 9960 | 26780 | `adhésif salle de bain carrelage` 1600 · `carreaux adhesif pour salle de bain` 1600 · `carrelage adhesive salle de bain` 1300 | 0.15 $ |
| mur (sans piece) | 512 | 3690 | 7910 | `carrelage adhésif mural` 880 · `adhésif pour carrelage mural` 720 · `carrelage adhesif mur` 390 | 0.15 $ |
| sol / escalier | 323 | 2090 | 5540 | `carrelage adhesif pour sol` 590 · `sol adhesif sur carrelage` 590 · `sticker carrelage sol` 320 | 0.15 $ |
| wc | 58 | 170 | 270 | `carrelage adhesif wc` 30 · `carrelage adhésif mural wc` 30 · `carrelage adhésif toilette` 30 | 0.16 $ |
| meuble / lave-mains | 53 | 20 | 20 | `adhesif meuble carreau de ciment` 20 · `carrelage autocollant meubles` 0 · `dessus meuble carrelage autocollant` 0 | - |

## Coeur de niche, par motif
| Groupe | Mots | Recherches/mois (dédoublonné) | Brut SEMrush | Têtes | CPC moyen |
|---|---|---|---|---|---|
| - | 4603 | 60100 | 128110 | `credence adhesive` 9900 · `credence cuisine adhesive` 4400 · `adhesif pour carrelage` 3600 | 0.16 $ |
| carreaux de ciment | 1328 | 1250 | 3250 | `adhesif carreau de ciment` 170 · `credence adhesive carreau de ciment` 90 · `crédence carreaux de ciment adhesif` 90 | 0.19 $ |
| imitation (bois, pierre, carrelage) | 189 | 550 | 770 | `autocollant imitation carrelage` 90 · `adhesif imitation carrelage` 90 · `sticker effet carrelage` 70 | 0.16 $ |
| couleur noir / blanc, damier | 162 | 290 | 320 | `credence adhesive blanc` 70 · `carrelage adhesif blanc` 50 · `carrelage autocollant blanc` 20 | 0.20 $ |
| metro | 137 | 200 | 340 | `carrelage metro autocollant` 20 · `adhesif carrelage metro` 20 · `adhesif imitation carrelage metro` 20 | 0.15 $ |
| 3d / relief | 51 | 180 | 200 | `sticker 3d carrelage` 70 · `sticker 3d vert carrelage` 30 · `autocollant de carrelage mural 3d` 20 | 0.18 $ |
| zellige | 8 | 140 | 160 | `credence adhesive effet zellige` 50 · `carrelage adhesif zellige` 30 · `credence adhesive zellige` 30 | 0.21 $ |
| marbre | 31 | 140 | 150 | `carrelage adhesif marbre` 20 · `carrelage adhésif effet marbre` 20 · `sticker carrelage marbre` 20 | 0.18 $ |
| tomette / hexagonal | 11 | 60 | 60 | `carrelage adhesif tomette` 20 · `credence adhesive hexagonale` 20 · `credence adhesive hexagone` 20 | 0.25 $ |
| mosaique | 44 | 40 | 40 | `carrelage adhesif mosaique salle de bain` 20 · `carreaux de mosaique adhesive` 20 · `autocollant imitation carrelage mosaique` 0 | - |
| ancien / vintage / retro | 52 | 20 | 20 | `carrelage adhesif vintage` 20 · `autocollant carrelage décoratif vintage bleu gris` 0 · `adhesif carrelage ancien` 0 | - |
| azulejos / portugais / marocain | 18 | 0 | 0 | `carrelage autocollant mexicain a` 0 · `carrelage autocollant mexicain pas cher` 0 · `carrelage adhesif azulejos` 0 | - |

## Top 60 du coeur de niche (dédoublonné)
| Mot-clé | Vol./mois | CPC | KD | Pièce | Motif | À vérifier |
|---|---|---|---|---|---|---|
| `credence adhesive` | 9900 | 0.18 | 22 | cuisine | - |  |
| `credence cuisine adhesive` | 4400 | 0.22 | 26 | cuisine | - |  |
| `adhesif pour carrelage` | 3600 | 0.18 | 14 | - | - | colle ? |
| `carrelage adhesif` | 3600 | 0.18 | 24 | - | - |  |
| `adhesif carreau` | 2900 | 0.18 | 22 | - | - |  |
| `adhesif pour credence cuisine` | 2900 | 0.18 | 21 | cuisine | - |  |
| `carrelage adhésif pour cuisine` | 1900 | 0.14 | 17 | cuisine | - |  |
| `adhesif sur carrelage cuisine` | 1600 | 0.18 | 25 | cuisine | - | colle ? |
| `adhésif salle de bain carrelage` | 1600 | 0.14 | 23 | salle de bain | - |  |
| `carreau adhesif cuisine` | 1600 | 0.14 | 16 | cuisine | - |  |
| `carreaux adhesif pour salle de bain` | 1600 | 0.13 | 14 | salle de bain | - |  |
| `carrelage autocollant` | 1300 | 0.13 | 23 | - | - |  |
| `carrelage adhesive salle de bain` | 1300 | 0.12 | 16 | salle de bain | - |  |
| `sticker carrelage` | 1000 | 0.21 | 18 | - | - |  |
| `adhésif pour carrelage salle de bain` | 880 | 0.13 | 25 | salle de bain | - | colle ? |
| `carrelage adhésif mural` | 880 | 0.14 | 19 | mur (sans piece) | - |  |
| `carrelage autocollant cuisine` | 720 | 0.18 | 26 | cuisine | - |  |
| `adhésif pour carrelage mural` | 720 | 0.14 | 11 | mur (sans piece) | - | colle ? |
| `sticker carrelage salle de bain` | 720 | 0.14 | 18 | salle de bain | - |  |
| `carrelage adhesif pour sol` | 590 | 0.13 | 25 | sol / escalier | - |  |
| `carrelage mural adhésif salle de bain` | 590 | 0.13 | 10 | salle de bain | - |  |
| `sol adhesif sur carrelage` | 590 | 0.11 | 26 | sol / escalier | - | colle ? |
| `adhesif pour credence` | 590 | 0.21 | 21 | cuisine | - |  |
| `credence adhesive pour salle de bain` | 590 | 0.14 | 11 | salle de bain | - |  |
| `autocollant carrelage salle de bain` | 480 | 0.15 | 11 | salle de bain | - |  |
| `carrelage adhesif douche` | 480 | 0.11 | 23 | salle de bain | - |  |
| `carrelage adhesive cuisine` | 480 | 0.18 | 26 | cuisine | - |  |
| `faience adhesive` | 390 | 0.15 | 20 | - | - |  |
| `carrelage adhesif mur` | 390 | 0.14 | 16 | mur (sans piece) | - |  |
| `carrelage mural adhésif cuisine` | 390 | 0.14 | 30 | cuisine | - |  |
| `carreau mural adhesif` | 390 | 0.14 | 17 | mur (sans piece) | - |  |
| `sticker carrelage cuisine` | 390 | 0.15 | 14 | cuisine | - |  |
| `faience adhesif` | 320 | 0.17 | 19 | - | - |  |
| `sticker carrelage sol` | 320 | 0.13 | 11 | sol / escalier | - |  |
| `adhesif faience cuisine` | 260 | 0.17 | 14 | cuisine | - |  |
| `faience adhesive cuisine` | 260 | 0.17 | 18 | cuisine | - |  |
| `autocollant carrelage mural` | 260 | 0.14 | 16 | mur (sans piece) | - |  |
| `carrelage adhésif murale` | 260 | 0.14 | 17 | mur (sans piece) | - |  |
| `autocollant carrelage sol` | 210 | 0.12 | 11 | sol / escalier | - |  |
| `adhésif pour carrelage mural cuisine` | 210 | 0.14 | 13 | cuisine | - | colle ? |
| `sticker carrelage mural` | 210 | 0.18 | 14 | mur (sans piece) | - |  |
| `credence adhesive beige` | 210 | 0.49 | 12 | cuisine | - |  |
| `adhesif carreau de ciment` | 170 | 0.15 | 8 | - | carreaux de ciment |  |
| `credence salle de bain adhesif` | 170 | 0.15 | 11 | salle de bain | - |  |
| `carrelage adhesif resistant a l eau` | 140 | 0.34 | 16 | - | - |  |
| `carrelage adhésif résistant al eau` | 140 | 0.13 | 13 | - | - |  |
| `faux carrelage adhésif` | 140 | 0.22 | 18 | - | - |  |
| `sticker carrelage cuisine 10x10` | 140 | 0.21 | 22 | cuisine | - |  |
| `faience adhesive salle de bain` | 110 | 0.13 | 16 | salle de bain | - |  |
| `carreaux muraux adhesifs` | 110 | 0.11 | 13 | mur (sans piece) | - |  |
| `autocollant imitation carrelage` | 90 | 0.13 | 16 | - | imitation (bois, pierre, carrelage) |  |
| `carrelage mural autocollant salle de bain` | 90 | 0.14 | 16 | salle de bain | - |  |
| `adhesif imitation carrelage` | 90 | 0.17 | 17 | - | imitation (bois, pierre, carrelage) |  |
| `carrelage adhesif dans une douche` | 90 | 0.11 | 20 | salle de bain | - |  |
| `carreaux adhesif sol` | 90 | 0.23 | 19 | sol / escalier | - |  |
| `credence adhesive carreau de ciment` | 90 | 0.19 | 6 | cuisine | carreaux de ciment |  |
| `crédence carreaux de ciment adhesif` | 90 | 0.19 | 8 | cuisine | carreaux de ciment |  |
| `credence adhesive carrelage` | 90 | 0.18 | 19 | cuisine | - |  |
| `credence adhesive douceur d intérieur` | 90 | 0.43 | 16 | cuisine | - |  |
| `credence pvc adhesive` | 90 | 0.18 | 8 | cuisine | - |  |
