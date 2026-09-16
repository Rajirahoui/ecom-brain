# Contrôle final — Linéa v1

Contrôle effectué après génération et après deux corrections ciblées : extinction des deux décors de jour et alignement côte à côte des deux barres de la cour urbaine.

## Contrôles automatiques

- Nombre de PNG au niveau racine du dossier : **10**.
- Dimensions : **1254 × 1254 px** pour les dix fichiers.
- Unicité : `md5 -q *.png | sort | uniq -d` ne renvoie rien.
- Nommage : séquence complète de `01` à `10`, sans trou ni PNG supplémentaire.

## Contrôle visuel fichier par fichier

| Fichier | Contrôle visuel | Résultat |
|---|---|---|
| `01-cover-fond-blanc.png` | un produit, fond blanc pur, trois-quarts, sans texte | conforme |
| `02-cour-corten-noir.png` | extérieur jour, deux barres éteintes, identiques et alignées | conforme |
| `03-patio-piscine-noir.png` | extérieur jour, deux barres éteintes, identiques et alignées | conforme |
| `04-toit-terrasse-noir.png` | extérieur heure bleue, deux barres allumées, identiques et alignées | conforme |
| `05-terrasse-piscine-noir.png` | extérieur heure bleue, deux barres allumées, identiques et alignées | conforme |
| `06-pergola-mediterraneenne-noir.png` | extérieur crépuscule, deux barres allumées, identiques et alignées | conforme |
| `07-cour-urbaine-noir.png` | cour extérieure nuit, deux barres horizontales côte à côte sur le même axe | conforme après correction |
| `08-facade-alpine-noir.png` | extérieur hiver/heure bleue, deux barres identiques et alignées | conforme |
| `09-dimensions-longueurs.png` | cinq longueurs et seuls textes `55 cm`, `80 cm`, `100 cm`, `120 cm`, `145 cm` | conforme |
| `10-dimensions-section.png` | un gros plan et seuls textes `3,7 cm`, `2,6 cm`, sans symbole diamètre | conforme |

## Contraintes transverses vérifiées

- Noir mat et diffuseur frontal blanc sur tous les produits.
- Aucun décor intérieur parmi les sept scènes.
- Aucun personnage, visage, texte de décor, logo, filigrane, prix, avis ou urgence.
- Aucun wattage, aucune mention IP65 et aucun symbole `Ø`.
- Pas de néon rond, de ruban souple ni de barre épaisse.
