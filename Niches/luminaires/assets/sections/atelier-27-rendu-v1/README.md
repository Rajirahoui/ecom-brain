# Atelier 27 — « Le rendu chez vous » v1

Passe de quatre scènes en régime **projection**, générée le 2026-09-27 à partir de quatre autres logements Houzz. Les sources ont guidé l’architecture et les indices de vraie vie ; les PNG sont des interprétations générées et les droits commerciaux des photographies sources ne sont pas démontrés.

| Fichier | Scène | Exemplaires | Coloris |
|---|---|---:|---|
| `rendu-01-chambre-noir-sauge.png` | chevets de chambre | 2, même hauteur | Noir · Vert sauge |
| `rendu-02-coin-repas-jaune-blanc.png` | coin repas | 2 | Jaune moutarde · Blanc |
| `rendu-03-cuisine-bleu-rose-sauge.png` | péninsule de cuisine ouverte | 3 | Bleu ciel · Rose · Vert sauge |
| `rendu-04-bureau-noir-jaune.png` | bureau dans la pièce de vie | 2 | Noir · Jaune moutarde |

## Verrou appliqué

Rosace ronde noire, cordon textile torsadé brun, douille laiton brossé avec molette, cloche métal de 26 × 20 cm à couronne ajourée et ampoule à filament allumée sur chaque exemplaire. Les suspensions de chevet restent symétriques ; toutes les autres paires ou trios ont des hauteurs décalées. Le premier rendu validé du carrousel a servi de verrou visuel de la suspension, jamais de modèle de décor.

## QC final

- [x] 4 PNG uniques, carrés, 1254 × 1254 px
- [x] comptes, hauteurs décalées et symétrie de chevet conformes
- [x] cordon torsadé brun sur chaque exemplaire ; aucun cordon noir ou lisse
- [x] rosaces noires, douilles laiton, couronnes ajourées et ampoules à filament allumées
- [x] uniquement les six coloris vendus
- [x] produit proche et lisible dans quatre logements quotidiens habillés
- [x] quatre logements distincts du carrousel et absents de l’inventaire antérieur
- [x] aucun extérieur, personne, main, texte, logo ou filigrane
- [x] contrôle en taille réelle à côté de `Niches/luminaires/refs/ae-1005005467227694/description/11.jpg`

Le premier rendu 02 avait conservé un globe lumineux dans la pièce voisine : il a été supprimé. Le bureau 04 a été repris deux fois afin que la suspension la plus proche atteigne la présence demandée sans modifier le logement ni le verrou produit.

## Retouche ciblée du 2026-09-27

Dans le rendu 03, la statuette blanche ressemblant à un buste sur l’étagère gauche a été remplacée par un vase simple en céramique blanc cassé. La retouche est limitée à la zone de cet objet : cadrage, lumière, cuisine et trois suspensions — cordons torsadés bruns, rosaces, douilles, abat-jour et ampoules — sont inchangés. Le contrôle comparatif de la zone des suspensions donne une identité pixel à pixel (`PSNR = inf`).

## Mise en ligne — 2026-09-27

Les quatre images sont branchées sur `custom.photos_design` de `atelier-27-abat-jour-metal` par `poser_sections.py`. Elles remplacent les « décors Atelier 27 » de `carrousels/atelier-27-decors-v2/`. Retour arrière : reposer `gid://shopify/MediaImage/71808143196490`, `…143229258`, `…143262026`, `…143294794`. La section installation n'a pas été touchée.
