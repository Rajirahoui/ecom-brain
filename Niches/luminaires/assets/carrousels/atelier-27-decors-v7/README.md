# Atelier 27 — décors v7

Passe carrousel en régime **projection**, générée le 2026-09-27 à partir de cinq photographies de logements Houzz distincts. Les photographies sources restent des références de composition sans droit commercial démontré ; les PNG livrés sont des interprétations générées, pas des photographies documentaires des lieux.

| Fichier | Scène | Exemplaires | Coloris |
|---|---|---:|---|
| `01-cuisine-ilot-jaune-bleu-rose.png` | îlot de cuisine ouverte | 3 | Jaune moutarde · Bleu ciel · Rose |
| `02-table-cuisine-sauge-blanc.png` | table de cuisine familiale | 2 | Vert sauge · Blanc |
| `03-table-sejour-noir-jaune.png` | table de séjour | 2 | Noir · Jaune moutarde |
| `04-comptoir-cuisine-bleu-blanc.png` | comptoir avec tabourets | 3 | Bleu ciel ×2 · Blanc |
| `05-coin-repas-t2-rose-sauge.png` | coin repas de T2 | 2 | Rose · Vert sauge |

## Verrou appliqué

Chaque exemplaire reprend la rosace ronde noire, le cordon textile torsadé brun, la douille en laiton brossé avec molette latérale, l’abat-jour métal de 26 × 20 cm à couronne supérieure ajourée et l’ampoule à filament allumée. Les suspensions côte à côte sont volontairement décalées. Le premier rendu validé a ensuite servi de verrou de suspension seulement ; le décor a toujours été imposé par une nouvelle photographie réelle.

## QC final

- [x] 5 PNG uniques, carrés, 1254 × 1254 px
- [x] 2 ou 3 exemplaires par scène ; compte et hauteurs conformes
- [x] cordon torsadé brun sur chaque exemplaire ; aucun cordon noir ou lisse
- [x] rosaces noires, douilles laiton, couronnes ajourées et ampoules à filament allumées
- [x] uniquement les six coloris vendus ; trois coloris sur l’image 01
- [x] produit rapproché et lisible, décor quotidien habillé
- [x] cinq logements distincts et absents de l’inventaire antérieur
- [x] aucun extérieur, personne, main, texte, logo ou filigrane
- [x] contrôle en taille réelle à côté de `Niches/luminaires/refs/ae-1005005467227694/description/11.jpg`

Une première version de l’image 04 conservait un éclairage sous meuble concurrent. Elle a été régénérée ; le fichier livré est la correction sans autre lampe allumée.

## Retouche ciblée du 2026-09-27

Dans l’image 01, le dessin figuratif encadré a été remplacé par une estampe abstraite sans figure et les deux bouteilles sombres à étiquette par une seule bouteille d’huile d’olive en verre clair, sans étiquette. La retouche a été composée uniquement dans ces deux zones : cadrage, lumière, cuisine et trois suspensions — cordons torsadés bruns, rosaces, douilles, abat-jour et ampoules — sont inchangés. Le contrôle comparatif de la zone des suspensions donne une identité pixel à pixel (`PSNR = inf`).

## Mise en ligne — 2026-09-27

Les cinq images sont en positions 2 à 6 du carrousel de `atelier-27-abat-jour-metal`, entre la cover et la planche du colis, par `ajouter_media.py --ordre …`. Textes alternatifs posés depuis `alts.json`. Les trois anciens décors ont été retirés de la fiche par `retirer_media.py` : `03-cuisine-paris-meslay-rose-bleu-ciel-x2` et `05-cuisine-table-nantes-jaune-moutarde-vert-sauge-x2` (originaux dans `atelier-27-decors-v5/`), `07-bistrot-fifties-vert-rose-jaune` (original dans `atelier-27-v3/`). Aucune variante ne pointait sur eux : les variantes restent liées aux packshots de coloris. Les 7 packshots gardent leur cordon noir, sur décision de Raji du même jour.
