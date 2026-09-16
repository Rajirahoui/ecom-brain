# Galet — quatre décors projection v2

> Statut : **QC passé le 2026-09-14**. Aucun branchement Shopify ; asset conservé en brouillon.

## Sommaire prévu

1. `01-coin-repas-buffet-la-rochelle-strie-ambre-x3.png`
2. `02-piece-vie-cadres-perreux-strie-clair-x2.png`
3. `03-repas-terracotta-montreuil-anneau-fume-x2.png`
4. `04-mur-tv-parement-chennevieres-anneau-clair-x3.png`

Traçabilité : `RECHERCHE-DECORS.md`. Prompts reproductibles : `PROMPTS.md`.

## QC

- [x] quatre PNG carrés 1254 × 1254 px
- [x] hashes uniques
- [x] compte 3 / 2 / 2 / 3 conforme
- [x] une seule finition par scène
- [x] faces circulaires frontales et concentriques
- [x] aucun dessous, pivot, bras ou inclinaison
- [x] indices de vraie vie visibles
- [x] aucune personne, main, femme, texte, logo ou filigrane
- [x] source de lumière visible et cohérente

Contrôle exécuté : ouverture des quatre fichiers en taille originale, `sips` pour les dimensions et `md5 -q *.png | sort | uniq -d` sans doublon retourné.
