# Brief Codex — Macaron : image « Ampoule E27 incluse »

> Produit AliExpress `1005005422092584`, aspiré dans `Niches/luminaires/refs/ae-1005005422092584/`.
> Fiche Estrora : « Macaron — Suspension à deux coques, six modèles », handle `macaron-suspension-deux-coques`, **ACTIVE**.
> Série existante : `Niches/luminaires/assets/carrousels/macaron-v1/`. **On n'y touche pas.** Cette image vient en plus.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## CE QUI CHANGE, ET POURQUOI

Le fournisseur ne livre pas l'ampoule — sa spec dit `Les ampoules sont-elles incluses : Non`, et son éclaté (`description/05.jpg`) ne montre qu'une **douille**, pas d'ampoule. **Estrora ajoute l'ampoule au colis**, décision de Raji du 2026-09-16. C'est la seule raison pour laquelle cette image existe.

La douille est une **E27 à vis**.

## OBJECTIF

Produire **une image carrée 1254 × 1254 px**, nommée `ampoule-e27-incluse.png`, dans `Niches/luminaires/assets/carrousels/macaron-ampoule-v1/`.

## L'IMAGE

- **fond blanc pur**, lumière studio neutre, aucune pièce, aucun meuble, **aucun extérieur** ;
- **à gauche, une suspension Macaron** entière, de face, modèle **Moutarde et rose** : cylindre jaune moutarde en haut, disque intercalaire clair, bol rose évasé en bas, câble textile noir montant jusqu'au bord haut du cadre ;
- **à droite, une ampoule E27**, posée seule, nettement séparée de la suspension par du vide ;
- l'ampoule est **à filament apparent**, culot **à vis**, jamais deux broches, jamais une baïonnette. Le pas de vis doit se lire clairement : c'est tout l'objet de l'image ;
- ampoule **éteinte** ;
- **un libellé** sous l'ampoule, **sans chiffre** — un acheteur qui prend deux suspensions en recevrait deux, un compte écrit deviendrait faux — serif à empattements francs, brun d'encre, ligne à environ 8 % de la hauteur de l'image : `Ampoule E27 incluse` ;
- rien d'autre : aucun logo, aucune marque, aucun prix, aucune cote, aucune flèche.

## VERROUS PRODUIT

- **Deux coques** empilées, séparées par un **disque intercalaire clair**, fin, un peu plus large que la coque haute.
- Coque haute : **cylindre à fond arrondi**, jaune moutarde mat.
- Coque basse : **bol évasé**, rose poudré mat, ouvert vers le bas, intérieur clair.
- Cotes de ce modèle : 18 cm de large, 24 cm de haut. Aucune cote ne s'affiche sur l'image.
- **Câble textile noir fin**, rectiligne. Finitions **mates**, jamais brillantes.
- Une seule suspension, aucun exemplaire en double.

## CONTRAINTES NON NÉGOCIABLES

- Le culot doit être lisible comme **un pas de vis**.
- Échelle crédible : une E27 mesure environ 11 cm, la suspension 24 cm de haut. L'ampoule fait donc à peu près la moitié de la hauteur de la suspension, pas un quart, pas autant.
- Aucune personne, aucune main, aucun visage.
- Aucun texte hors le libellé exact `Ampoule E27 incluse`.
- Aucun extérieur, aucun décor.

## QC

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/macaron-ampoule-v1/ampoule-e27-incluse.png
```

- [ ] PNG carré 1254 × 1254
- [ ] suspension conforme : cylindre moutarde, disque clair, bol rose évasé, câble noir
- [ ] ampoule à **culot à vis**, filament apparent, taille crédible
- [ ] ampoule nettement séparée de la suspension
- [ ] libellé exact `Ampoule E27 incluse`, sans chiffre
- [ ] fond blanc pur, aucun décor, aucun extérieur, aucune main

Mets à jour `README.md` et `PROMPTS.md`. **Ne touche pas à Shopify.**
