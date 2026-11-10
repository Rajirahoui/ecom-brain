# Colonne 183 — « Le rendu chez vous » v3

Livraison locale du 2026-09-27. Quatre interprétations photoréalistes carrées ont été générées à partir de quatre photographies de logements réels distincts. Les sources, critères de sélection, adaptations et limites de droits sont consignés dans `RECHERCHE-DECORS.md`; les requêtes exactes sont consignées dans `PROMPTS.md`.

Sélection finale de Raji : les fichiers `01` et `03` sont les images qu'il a fournies précédemment. Le 2026-09-27, il a ensuite validé et fourni les remplacements définitifs de `02` et `04` : nouveau coin lecture bordelais, puis bureau à chaise rouge avec support prolongé sous le disque et pivot conforme aux références fournisseur.

| Fichier | Pièce | Orientation | Effet lumineux contrôlé |
|---|---|---|---|
| `rendu-01-salon-canut-lyon.png` | salon | tête en haut | halo sur plafond entre solives |
| `rendu-02-coin-lecture-bordeaux.png` | coin lecture | tête en bas | faisceau sur livre, fauteuil et parquet |
| `rendu-03-chambre-toulouse.png` | chambre | tête en haut | halo sur haut du mur et plafond |
| `rendu-04-bureau-nantes.png` | bureau | tête en bas | faisceau sur carnet, plateau et parquet |

## Verrou produit appliqué

Chaque génération a reçu la couverture validée, la macro de tête et la vue validée correspondant à l’orientation. Après validation du premier rendu, celui-ci a aussi servi de verrou visuel aux trois suivants. Le contrôle a porté sur le socle disque noir, le mât droit, la boule supérieure, le petit bras distinct en S, la charnière et la tête disque noire à diffuseur opale.

## QC final

- un seul lampadaire, entier, allumé et raccordé par un câble discret ;
- proportions cohérentes d’une image à l’autre, produit occupant environ 61 à 71 % de la hauteur ;
- deux orientations haut et deux orientations bas, avec lumière tombant sur la surface d’usage annoncée ;
- aucun autre luminaire allumé, aucune personne, aucun texte, aucun logo, aucune télécommande et aucune vue extérieure ;
- quatre PNG de 1254 × 1254 px et quatre contenus uniques ;
- sélection finale enregistrée sous les quatre noms attendus de la section ;
- métachamp Shopify `custom.photos_design` remis à jour avec les quatre fichiers finaux ; `custom.photos_installation` inchangé.

Les photographies Houzz utilisées comme bases n’ont pas de droit commercial démontré.

## Mise en ligne — 2026-09-27

Sur le « c'est bon » de Raji dans le chat Codex, les quatre fichiers ont été branchés sur la fiche `colonne-183-lampadaire-led-variation`, métachamp `custom.photos_design`. Après validation des remplacements définitifs de `02` et `04`, les quatre fichiers finaux ont été téléversés de nouveau et le métachamp reposé :

```
python3 Niches/luminaires/build-media/poser_sections.py colonne-183-lampadaire-led-variation Niches/luminaires/assets/sections/colonne-183-rendu-v3
```

La section installation n'a pas été touchée. Contrôle sur la page publique : 4 vues `estrora-rendu__vue` servant les quatre fichiers v3, 3 étapes `estrora-inst__etape`.

Reprise de la 02 : après cette première mise en ligne, Raji a fait régénérer la 02 dans Codex, à partir de la même photo réelle. La nouvelle version a été mise en ligne à sa place le même jour (`gid://shopify/MediaImage/72122135773514`). Elle remplace la 02 retouchée (`gid://shopify/MediaImage/72121773031754`), qui reste dans les Fichiers.

Retour arrière : les quatre images v1 remplacées restent dans les Fichiers Shopify. Reposer ces identifiants dans `custom.photos_design` suffit à les rétablir :

```
gid://shopify/MediaImage/71885879017802
gid://shopify/MediaImage/71885879804234
gid://shopify/MediaImage/71885881803082
gid://shopify/MediaImage/71885882786122
```
