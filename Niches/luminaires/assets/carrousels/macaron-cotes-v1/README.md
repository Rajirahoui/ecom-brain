# Macaron — Packshots de variante cotés

Six images additionnelles pour le carrousel de la fiche Estrora `macaron-suspension-deux-coques`.

## Statut

**Validées le 2026-09-16.**

Ces fichiers ajoutent la largeur et la hauteur du corps du luminaire directement sur chaque packshot de variante. Le cordon est exclu de la hauteur. La série source `Niches/luminaires/assets/carrousels/macaron-v1/` n’a pas été modifiée.

## Fichiers finaux

| fichier | cote fournisseur |
|---|---|
| `packshot-cote-moutarde-et-rose.png` | `18 cm × 24 cm` |
| `packshot-cote-rose-et-marine.png` | `18 cm × 24 cm` |
| `packshot-cote-anthracite-et-marine.png` | `22 cm × 22 cm` |
| `packshot-cote-rose-et-vert-menthe.png` | `22 cm × 22 cm` |
| `packshot-cote-bleu-ciel-et-jaune.png` | `29 cm × 28 cm` |
| `packshot-cote-bleu-ciel-et-orange.png` | `29 cm × 28 cm` |

Première valeur : largeur. Seconde valeur : hauteur du luminaire, cordon exclu.

## Sources et verrous

- produit AliExpress : `1005005422092584` ;
- packshots cibles : les six `packshot-*.png` de `Niches/luminaires/assets/carrousels/macaron-v1/` ;
- grammaire de cotation : `Niches/luminaires/assets/carrousels/macaron-v1/cotes-trois-tailles.png` ;
- fond : blanc pur `#FFFFFF` ;
- flèches : grises, fines, à double pointe ;
- libellé : serif brun d’encre, une seule ligne, signe multiplié `×`.

## QC final

- [x] six PNG carrés 1254 × 1254 px
- [x] une seule suspension par image
- [x] variante, silhouette, cadrage, échelle et ombre du packshot source conservés
- [x] matière mate et câble textile noir conservés
- [x] flèche verticale à droite, du haut de la coque haute au bas de la coque basse
- [x] flèche horizontale sous la pièce, alignée sur la coque la plus large
- [x] libellés exacts : deux `18 cm × 24 cm`, deux `22 cm × 22 cm`, deux `29 cm × 28 cm`
- [x] aucun autre texte, logo, prix, marque, mention de cordon ni filigrane
- [x] aucun décor, meuble, extérieur, personnage, main ou visage
- [x] fond blanc sans scène additionnelle

Contrôles machine exécutés : `sips` confirme le format PNG et les dimensions 1254 × 1254 pour les six fichiers. Tesseract ne détecte aucun texte parasite. Une comparaison SSIM des zones produit hors cotations confirme la forte conservation visuelle des sources (0,957 à 0,985).

## Intégration

Livrables locaux uniquement. Aucune écriture Shopify n’a été effectuée. Le remplacement des médias et leur liaison aux variantes restent à faire par script.
