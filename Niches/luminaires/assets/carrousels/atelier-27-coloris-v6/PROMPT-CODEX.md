# Brief Codex — Atelier 27 : la cover et quatre décors, sans les coloris retirés

> Produit AliExpress `1005005467227694`, aspiré dans `Niches/luminaires/refs/ae-1005005467227694/`.
> Fiche Estrora : handle `atelier-27-abat-jour-metal`, **ACTIVE**, visible du public.
> Séries existantes : `atelier-27-v1/`, `atelier-27-v3/`, `atelier-27-decors-v5/`, `atelier-27-remplacements-v4/`. **On n'y touche pas.** Les remplaçants vont dans le dossier de ce brief.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## CE QUI CHANGE, ET POURQUOI

Le catalogue est passé de neuf coloris à **six**, le 2026-09-16. Sont retirés de la vente : **gris**, **kaki**, **noir à intérieur blanc**. Le **bordeaux** n'a jamais été vendu.

Cinq images en ligne montrent encore ces coloris, dont **l'image principale**. Montrer une couleur qu'on ne vend pas, c'est une description fausse : le gate HALAL la refuse, et Google Merchant Center suspend pour ce motif. La fiche est publique, donc c'est vrai dès maintenant.

## LES SIX COLORIS VENDUS, ET EUX SEULS

`jaune moutarde` · `rose` · `blanc` · `bleu ciel` · `vert sauge` · `noir` (intérieur noir).

Aucune autre teinte n'apparaît sur ces images, même en arrière-plan, même floue.

## OBJECTIF

Cinq PNG carrés **1254 × 1254 px** dans `Niches/luminaires/assets/carrousels/atelier-27-coloris-v6/` :

| fichier de sortie | source à reprendre | ce qui change |
|---|---|---|
| `01-cover-fond-blanc.png` | `atelier-27-v1/01-cover-fond-blanc.png` | le **gris** du milieu devient **bleu ciel** |
| `02-bauhaus-parisien.png` | `atelier-27-v3/02-bauhaus-parisien-jaune-gris-bleu.png` | le **gris** devient **blanc** |
| `03-repas-maison-lyon.png` | `atelier-27-decors-v5/02-repas-maison-lyon-jaune-gris-kaki-x3.png` | **gris** → **blanc**, **kaki** → **vert sauge** |
| `04-escalier-georgien.png` | `atelier-27-remplacements-v4/03-escalier-georgien-blanc-gris-noir-x3.png` | **gris** → **bleu ciel** ; le noir reste, il est vendu |
| `05-salle-manger-new-forest.png` | `atelier-27-remplacements-v4/01-salle-manger-new-forest-gris-bordeaux-kaki-x3.png` | **gris** → **jaune moutarde**, **bordeaux** → **rose**, **kaki** → **vert sauge** |

**Joins l'image source à chaque génération.** C'est une retouche de teinte, rien d'autre.

## LA MÉTHODE

Pour chaque ligne : la scène, le cadrage, la lumière, les meubles, les ombres, la position et la taille de chaque abat-jour restent **identiques à la source**. Seul l'émail d'un ou deux abat-jour change de couleur.

- la teinte posée doit être celle du coloris vendu, calée sur `Niches/luminaires/assets/coloris/atelier-27/` — un packshot par coloris, fond blanc, c'est la référence de couleur ;
- finition **mate**, jamais brillante, comme sur la source ;
- la lumière émise par la pièce ne change pas : mêmes reflets sur les murs et les plans de travail, même chaleur ;
- l'intérieur de l'abat-jour reste **crème**, sauf pour le noir dont l'intérieur est noir.

Si un rendu déplace un meuble, change un cadrage, modifie une ombre ou redessine la forme de l'abat-jour, il est refusé : ces images voisinent avec les autres décors de la même série.

## CONTRAINTE PARTICULIÈRE À LA COVER

`01-cover-fond-blanc.png` est la **première image de la fiche**. Elle montre trois abat-jour suspendus côte à côte sur fond blanc pur. Elle garde cette composition : rose à gauche, **bleu ciel** au milieu, jaune moutarde à droite. Fond **blanc pur `#FFFFFF`**, aucune ombre lourde, aucun décor.

## CONTRAINTES NON NÉGOCIABLES

- Aucun gris, aucun kaki, aucun bordeaux, aucun abat-jour noir à intérieur blanc, nulle part.
- Aucun texte, aucun logo, aucune marque, aucun filigrane.
- Aucune personne, aucune main, aucun visage.
- Aucune fenêtre sur l'extérieur, aucun balcon, aucun ciel : intérieur seul.
- Pièce habillée, jamais vide.

## QC

```
for f in Niches/luminaires/assets/carrousels/atelier-27-coloris-v6/0*.png; do sips -g pixelWidth -g pixelHeight "$f"; done
```

- [ ] cinq PNG carrés 1254 × 1254
- [ ] aucun gris, kaki, bordeaux ni noir à intérieur blanc sur aucune des cinq
- [ ] décor, cadrage, lumière et ombres identiques à la source, ligne par ligne
- [ ] teintes calées sur les packshots de `assets/coloris/atelier-27/`
- [ ] cover : fond blanc pur, trois pièces, rose / bleu ciel / jaune moutarde
- [ ] aucun texte, aucune main, aucun extérieur

Écris `PROMPTS.md` et `README.md` dans le même dossier, sur le modèle de `Niches/luminaires/assets/carrousels/macaron-ampoule-v1/`. **Ne touche pas à Shopify** — le remplacement des médias se fait ensuite par script.
