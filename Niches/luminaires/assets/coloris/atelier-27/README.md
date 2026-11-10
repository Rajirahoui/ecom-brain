# Atelier 27 — packshots des neuf coloris

Packshots de variante pour la fiche Estrora `atelier-27-abat-jour-metal`.

## Statut

**Validés le 2026-09-16.**

Les neuf fichiers sont des PNG carrés de `1254 × 1254 px` :

1. `01-coloris-jaune-moutarde.png`
2. `02-coloris-gris.png`
3. `03-coloris-rose.png`
4. `04-coloris-kaki.png`
5. `05-coloris-noir-interieur-blanc.png`
6. `06-coloris-noir-integral.png`
7. `07-coloris-blanc.png`
8. `08-coloris-bleu-ciel.png`
9. `09-coloris-vert-sauge.png`

Ces images servent aux pastilles du sélecteur de coloris et à la reprise de la variante dans le panier. Elles viennent en plus des séries de carrousel existantes et ne doivent pas y être ajoutées.

## Sources et verrous

- produit AliExpress : `1005005467227694` ;
- packshot et verrou principal : `Niches/luminaires/assets/carrousels/atelier-27-v3/01-cover-fond-blanc.png` ;
- planche fournisseur pour les teintes : `Niches/luminaires/assets/carrousels/atelier-27-v1/11-neuf-coloris.png` ;
- modèle : Atelier 27, abat-jour en métal Ø 27 cm ;
- finition : mate ;
- fond : blanc pur `#FFFFFF` ;
- `09-coloris-vert-sauge.png` est une copie exacte du packshot validé, sans génération.

Les huit autres fichiers ont été produits avec le skill `imagegen` et l'outil intégré, en utilisant le cover comme cible d'édition et la planche fournisseur comme référence de teinte. Aucun recadrage ni redimensionnement bitmap n'a été appliqué après génération : les rendus retenus étaient nativement en `1254 × 1254 px`.

## QC final

- [x] neuf PNG carrés de `1254 × 1254 px`
- [x] `09-coloris-vert-sauge.png` est identique bit à bit au cover validé
- [x] même cadrage, même échelle et même angle sur les neuf
- [x] douille en laiton avec molette latérale sur les neuf
- [x] câble textile noir torsadé jusqu'au bord haut sur les neuf
- [x] ampoule Edison allumée sur les neuf
- [x] finition mate et silhouette Atelier 27 conservées
- [x] `05` a un intérieur blanc franc et `06` un intérieur noir ; la différence est nette
- [x] le blanc reste lisible sur le fond blanc grâce au modelé léger des bords
- [x] fond blanc pur, sans décor ni extérieur
- [x] aucun texte, logo, prix, cote, flèche ou filigrane
- [x] aucune personne, main ou visage
- [x] teintes calées sur la planche fournisseur

## Intégration

Livrables locaux uniquement. `alts.json` n'a pas été modifié et aucune écriture Shopify n'a été effectuée. Le branchement des variantes reste à faire avec `Niches/luminaires/build-media/poser_coloris.py`.
