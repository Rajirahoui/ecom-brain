---
type: plan
title: Plan, les cinq longueurs du poteau de rechange
niche: arbre-a-chat
statut: exécuté le 2026-09-27, les quatre fiches sont en ligne
updated: 2026-09-27
tags: [ecom, fiche, prix, variantes, arbre-a-chat]
---

# Plan, les cinq longueurs du poteau de rechange

**But :** vendre le poteau de rechange en **cinq longueurs** (10, 20, 30, 40 et 50 cm, toutes en Ø 6,5),
sur les quatre fiches de fibre, avec un prix par longueur et un schéma coté sur la page.

**Approche :** chaque fiche passe de une option (`Formule`) à deux (`Formule` puis `Longueur`), soit
quinze variantes. Le bloc formules et le palier durable du Massif apparient aujourd'hui la variante par
son **titre** : cet appariement est repris pour viser l'option, sinon il casse dès la deuxième option.

**Décisions de Raji, 27/09 :** coûts d'achat 6, 8, 9, 10 et 20 € · schéma refait au moteur d'image, cotes
gravées par code · la promesse de longueur pour Le Massif est retirée tant qu'elle n'est pas mesurée ·
le bundle du Massif pointe le **30 cm** en attendant.

## Grille de prix

| Longueur | Coût unité | À l'unité | Lot de 2 | Lot de 4 |
|---|---|---|---|---|
| 10 × 6,5 cm | 6 € | 19,90 € | 32,90 € | 54,90 € |
| 20 × 6,5 cm | 8 € | 26,90 € | 44,90 € | 74,90 € |
| 30 × 6,5 cm | 9 € | 29,90 € | 49,90 € | 82,90 € |
| 40 × 6,5 cm | 10 € | 32,90 € | 54,90 € | 89,90 € |
| 50 × 6,5 cm | 20 € | 64,90 € | 106,90 € | 179,90 € |

Ratios conservés de la grille actuelle : lot de 2 à ×1,65 de l'unité, lot de 4 à ×2,76. Coefficient sur
le coût tenu entre ×2,2 et ×3,3 sur les quinze lignes. Le coût d'un lot est le coût unitaire multiplié
par deux ou par quatre.

## Contraintes qui valent pour toutes les tâches

- **Les quatre fiches sont EN LIGNE.** Aucune étape ne laisse une fiche sans moyen de choisir son lot,
  ni un palier du Massif sans variante appariée.
- **Ordre des options : `Formule` d'abord, `Longueur` ensuite.** `option1` reste le lot, ce qui limite la
  reprise côté thème à un seul appariement.
- **Zéro cote inventée.** Seules 10, 20, 30, 40, 50 cm et Ø 6,5 sont publiées par le fournisseur.
- **Le moteur d'image ne grave aucun chiffre.** Il produit la photo des cinq poteaux, les cotes sont
  posées par code par-dessus.
- **Zéro tiret cadratin, zéro astérisque, aucune chaîne de `interdits.py`.**
- La mention « prévu pour Le Massif » comme promesse de longueur disparaît. La compatibilité mécanique
  (insert M8 aux deux extrémités) reste, elle est établie.

## Ce que le contrôle devra attraper

1. Un palier du Massif dont la variante de poteau ne se résout plus, donc un ajout au panier mort.
2. Une fiche où le sélecteur de lot a disparu parce que le thème n'apparie plus par titre.
3. Une variante créée sans coût, qui fausserait toutes les marges du catalogue.
4. Un prix de lot inférieur à son coût, sur la longueur de 50 cm surtout.
5. Un schéma coté dont les chiffres ne sont pas ceux du fournisseur.

---

### Tâche 1 : le schéma des cinq longueurs, un par fibre

**Fichiers :** `build-theme/longueurs_poteau.py`, `assets/chat-p1-poteau-<fibre>/07-longueurs.png`

- [x] **Étape 1 : générer la photo des cinq poteaux** par `carrousel` img2img, référence produit
  `refs/chat-p1-poteau/couleurs/<fibre>.jpg`, fond crème de la marque, **aucun texte demandé au moteur**.
- [x] **Étape 2 : graver les cotes par code** : 10, 20, 30, 40, 50 cm en regard de chaque poteau, Ø 6,5 cm
  sur le plus court, note de source en bas. Police Georgia, encre `#2B1F14`, filets `#E2D7C3`.
- [x] **Étape 3 : contrôler** que les cinq hauteurs dessinées sont proportionnelles entre elles.
- [x] **Étape 4 : dériver en webp sous 250 Ko, téléverser, commit.**

### Tâche 2 : le thème apparie par option, plus par titre

**Fichiers :** `snippets/ch-formules.liquid`, `build-theme/paliers.py`

- [x] **Étape 1 : reprendre l'appariement** `where: 'title', ch_lv` en comparaison sur `option1`, qui
  reste le lot quel que soit le nombre d'options.
- [x] **Étape 2 : porter le défaut de longueur** dans `paliers.py` : le composant poteau du palier
  durable vise la variante `Lot de 2 / 30 cm`.
- [x] **Étape 3 : pousser le snippet** et vérifier sur la fiche du Massif que le palier durable rend un
  identifiant de variante non nul.
- [x] **Étape 4 : commit.**

### Tâche 3 : les quinze variantes par fiche

**Fichiers :** `build-theme/longueurs_poteau.py`

- [x] **Étape 1 : écrire le test de la grille** : quinze lignes par fibre, prix et coûts conformes au
  tableau, aucun prix sous son coût, SKU unique par ligne.
- [x] **Étape 2 : lancer le test, le voir échouer.**
- [x] **Étape 3 : écrire la grille et le `productSet`** par fibre, options `Formule` puis `Longueur`.
- [x] **Étape 4 : poser les coûts** sur les quinze articles d'inventaire de chaque fiche.
- [x] **Étape 5 : relire les quatre fiches** : 15 variantes, 60 coûts, aucun prix nul.
- [x] **Étape 6 : commit.**

### Tâche 4 : la copy des longueurs

**Fichiers :** `build-theme/couleurs_contenu.json`, `build-theme/longueurs_poteau.py`

- [x] **Étape 1 : `specs.dimensions`** devient : longueurs 10, 20, 30, 40 et 50 cm, diamètre 6,5 cm,
  insert M8 à chaque extrémité, visserie fournie.
- [x] **Étape 2 : `specs.matieres`** perd « Compatibilité établie pour Le Massif uniquement » au profit
  de la compatibilité mécanique sans promesse de longueur.
- [x] **Étape 3 : nouvelle bande « Les longueurs »**, type `texte_image`, avec le schéma coté et le
  tableau des cinq longueurs, insérée après la bande des cotes.
- [x] **Étape 4 : reprendre la bande « La compatibilité » et la FAQ** : mesurer son poteau usé avant de
  choisir, la compatibilité mécanique reste, la longueur du Massif n'est pas annoncée.
- [x] **Étape 5 : lancer les gardes de copy, poser les métachamps, commit.**

### Tâche 5 : contrôle en ligne et clôture

- [x] **Étape 1 :** les quinze combinaisons rendent bien dans le sélecteur, contrôlé sur le HTML servi
  de la fiche écrue. **Le rendu mobile n'a pas été regardé**, et les trois autres fibres non plus.
- [x] **Étape 2 :** les douze combinaisons du bundle du Massif résolvent un identifiant de variante non
  nul, toutes sur le 30 cm. **Aucun ajout au panier réel n'a été effectué.**
- [x] **Étape 3 :** écrire le livrable vault, mettre à jour le tableau de sourcing, commit final.
- [x] **Étape 4 :** signaler à Raji ce qui reste manuel : le mapping DSERS des soixante variantes.
