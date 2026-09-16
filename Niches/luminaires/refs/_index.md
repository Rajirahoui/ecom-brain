---
type: livrable
title: Lot fournisseur du 2026-09-10 — 7 luminaires AliExpress
niche: luminaires
cerveau: TECHNIQUE
etape: 6
tags: [sourcing, aliexpress, ocr, halal, estrora]
updated: 2026-09-10
---

# Lot fournisseur du 2026-09-10 — 7 luminaires

Sept liens donnés par Raji, aspirés au CDP puis passés à l'OCR. **174 images**, un dossier
étanche par produit. Méthode : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette fiche fournisseur (Chrome CDP).md`.

## Ce que contient chaque dossier `ae-<id>/`

`fiche.json` · `fiche.md` · `texte-images.json` (OCR) · `galerie/` · `variantes/` · `description/`

## Le lot

| Fiche Estrora | Source | Type réel | Prix vendeur | Galerie publiable |
|---|---|---|---:|---:|
| `palet-suspension-disque-led` | `ae-1005008554761179` | Suspension | 32,39 € | **6 / 6** |
| `bille-veilleuse-usb-tactile` | `ae-1005006977136178` | Veilleuse USB | 5,99 € | **0 / 6** |
| `liseuse-30-applique-murale-led-spot-lecture` | `ae-1005008174845403` | Applique murale | 21,19 € | **6 / 6** |
| `silex-30-applique-murale-pierre-noyer` | `ae-1005010439287773` | Applique murale | 53,69 € | **4 / 6** |
| `coupole-lampe-a-poser-verre-laiton` | `ae-1005009819402347` | Lampe à poser | 92,39 € | **5 / 6** |
| `colonne-183-lampadaire-led-variation` | `ae-1005009580354246` | Lampadaire | 62,69 € | **2 / 6** |
| `anneau-plafonnier-led-trois-diametres` | `ae-1005009774686158` | Plafonnier | 57,69 € | **3 / 6** |

Les sept fiches sont créées sur Shopify **en brouillon**, conformément à
`00_CERVEAU_MERE/01_Constantes_Operateur`. `plafonnier` et `lampadaire`, jusque-là vides,
ont maintenant un produit chacune.

## Gate HALAL sur les images — 42 photos regardées, une par une

Contrôle fait sur planche-contact (`_Scripts/planche_contact.swift`), pas par sondage.

| Produit | Écarté | Motif |
|---|---|---|
| Veilleuse | **les 6** | une femme sur chacune |
| Lampadaire | `05` | visage d'homme visible et femmes |
| Lampadaire | `03` `04` `06` | textes en **allemand** incrustés |
| Plafonnier | `01` `05` `06` | filigrane **« CASSI Lighting Store »** |
| Applique pierre | `05` `06` | textes en anglais incrustés |
| Lampe à poser | `02` | main au premier plan, genre indéterminé |

La veilleuse est donc publiée **sans aucune photo**. En l'état elle n'est pas vendable.

## Contradictions du fournisseur — relevées, non publiées

**Applique pierre `1005010439287773`.** Son tableau annonce « Matériau : Bois » ; son propre
schéma dit *« creamy white insole stone »* et *« yellow hole stone lamp body »*. C'est de la
**pierre** avec un disque de noyer. La fiche Estrora le dit et signale l'écart.

**Même produit :** le schéma inscrit *« lampshade diameter: d120cm »* sur un corps de 30 cm.
Coquille du vendeur — c'est écrit sur son image, ce n'est pas une erreur de lecture. Non repris.

**Plafonnier `1005009774686158`.** Le titre annonce « bois de noyer », le visuel de détail dit
*« Hardware frosted lamp body »*. Annoncé comme **finition** imitation noyer, pas comme bois massif.

**Lampe à poser `1005009819402347`.** Le fournisseur publie plusieurs jeux de cotes qui ne
concordent pas — 305/406/180/175 mm, H620 mm, ⌀450 mm, puis 55/35/60/40 cm — sur une pièce
vendue en deux formes. **Aucune dimension publiée**, donc pas de `custom.cote`.

**Veilleuse `1005006977136178`.** Le fournisseur annonce des autonomies de 4 à 30 h, mais sa
fiche technique ne mentionne aucune batterie et déclare `Les piles sont-elles incluses : Non`.
Aucune durée d'usage reprise.

## Ce que l'OCR a rendu que les specs taisaient

| Produit | Cotes absentes du tableau, lues dans les images |
|---|---|
| Suspension | D30 / D40 cm · H9 cm · câble 140 cm · fer + résine |
| Applique liseuse | 30 × 12 cm · déport 10 cm · platine Ø 4 cm · 5 W + 3 W |
| Applique pierre | D300 × H250 mm · déport 170 mm · G9 |
| Lampadaire | 183 cm · base 25 cm · 3,5 cm · 2700 à 6500 K · 5,2 kg |
| Plafonnier | D40×H14 / D50×H17 cm · 24 et 36 W · 3000 / 4000 / 6000 K |

**Aucun de ces chiffres n'était dans le tableau de specs.** Sans l'OCR, les sept fiches
partaient sans une seule dimension.

## Reste à faire

- [ ] **Prix.** Les sept sont à 0,00 € comme les sept précédentes. Rien ne se vend.
- [ ] **Trancher la veilleuse** : aucune image publiable, 5,99 €, hors du positionnement
      verre soufflé et laiton. La supprimer ou la reshooter.
- [ ] **Images du lampadaire et du plafonnier** : 2 et 3 visuels exploitables, c'est trop peu
      pour un carrousel. Passer par la recette img2img.
- [ ] **Recouper les matières** de l'applique pierre et du plafonnier sur échantillon.
- [ ] Avis, sections `photos_design` et `photos_installation` : rien n'est renseigné, donc les
      sections correspondantes du gabarit resteront masquées.
