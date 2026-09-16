# Brief Codex — Épingle 55 : image « Ampoules G9 incluses »

> Produit AliExpress `1005007029906536`, aspiré dans `Niches/luminaires/refs/ae-1005007029906536/`.
> Fiche Estrora : « Épingle 55 — Applique murale double tube, 55 cm », handle `epingle-55-applique-murale-double-tube-55-cm`, **ACTIVE**.
> Série existante : `Niches/luminaires/assets/carrousels/epingle-55-v1/`. **On n'y touche pas.** Cette image vient en plus.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## CE QUI CHANGE, ET POURQUOI

Le fournisseur ne livre pas les ampoules. **Estrora les ajoute au colis** — décision de Raji du 2026-09-16. La fiche peut donc annoncer les ampoules comme incluses, et c'est la seule raison pour laquelle cette image existe.

L'applique porte **deux tubes de verre dépoli**, donc **deux ampoules G9**.

## OBJECTIF

Produire **une image carrée 1254 × 1254 px**, nommée `ampoules-g9-incluses.png`, dans `Niches/luminaires/assets/carrousels/epingle-55-ampoules-v1/`.

## L'IMAGE

- **fond blanc pur**, lumière studio neutre, aucune pièce, aucun meuble, **aucun extérieur** ;
- **à gauche, l'applique Épingle 55** de trois quarts, entière : platine ronde dorée, tige fine repliée en épingle, deux tubes de verre dépoli à deux hauteurs, l'un tourné vers le haut, l'autre vers le bas ;
- **à droite, deux ampoules G9**, posées côte à côte, nettement séparées de l'applique par du vide ;
- une **G9 est très petite** : capsule de verre d'environ 4,5 cm de haut sur 1,5 cm de large, **deux broches parallèles** en dessous, écartées de 9 mm, jamais un culot à vis, jamais une baïonnette, jamais un gros bulbe. Elles doivent lire comme deux petites capsules, pas comme des ampoules de chevet ;
- les ampoules sont **éteintes** ;
- **un libellé** sous les ampoules, sans chiffre : un acheteur qui prend deux appliques en recevrait quatre, un compte écrit deviendrait faux, serif à empattements francs, brun d'encre, ligne à environ 8 % de la hauteur de l'image : `Ampoules G9 incluses` ;
- rien d'autre : aucun logo, aucune marque, aucun prix, aucune cote, aucune flèche, aucune autre mention.

## VERROUS PRODUIT

Références : `refs/ae-1005007029906536/`.

- platine murale **ronde**, finition **fer plaqué doré**, mate ;
- **une seule tige fine** qui part de la platine et se replie en épingle ;
- **deux tubes de verre dépoli**, chacun environ 7 cm de haut sur 3 cm de large, montés à deux hauteurs différentes ;
- ensemble de **55 cm de haut sur 10 cm de large** vu de face ;
- une seule applique dans l'image, aucun exemplaire en double.

## CONTRAINTES NON NÉGOCIABLES

- Le culot G9 doit être lisible comme **deux broches**, c'est tout l'objet de l'image.
- Aucune personne, aucune main, aucun visage.
- Aucun texte hors le libellé exact `Ampoules G9 incluses`.
- Aucun extérieur, aucun décor.

## QC

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/epingle-55-ampoules-v1/ampoules-g9-incluses.png
```

- [ ] PNG carré 1254 × 1254
- [ ] applique conforme : platine ronde dorée, tige en épingle, deux tubes dépolis
- [ ] deux ampoules, **culot à deux broches**, taille de capsule crédible face à l'applique
- [ ] ampoules nettement séparées de l'applique
- [ ] libellé exact `Ampoules G9 incluses`
- [ ] fond blanc pur, aucun décor, aucun extérieur, aucune main

Mets à jour `README.md` et `PROMPTS.md`. **Ne touche pas à Shopify.**
