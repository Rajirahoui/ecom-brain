# Brief Codex — Estrora : l'image de la page « Notre histoire »

> Marque Estrora, niche luminaires, marché France. Page publiée : `https://estrora.com/pages/notre-histoire`.
> Produit mis en scène : **Silex 30 — Applique murale en pierre et noyer**, handle `silex-30-applique-murale-pierre-noyer`.
> Série existante : `Niches/luminaires/assets/carrousels/silex-30-v1/`. **On n'y touche pas.**

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain`.

## CE QUE L'IMAGE DOIT DIRE

La page raconte une seule idée : **une pièce vit par la lumière qui l'éclaire**. Le même mur, le même enduit, le même soir — changez la source et vous changez la pièce.

L'image doit montrer cette idée, pas la décrire. C'est pour ça que Silex 30 est choisi : son disque de travertin à cavités et son disque de noyer ne se révèlent qu'en **lumière rasante**. La matière apparaît parce que la lumière la frôle. C'est l'argument de la marque, rendu visible.

## OBJECTIF

**Un PNG paysage 2000 × 1200 px**, nommé `histoire-silex-30-lumiere-rasante.png`, dans `Niches/luminaires/assets/sections/notre-histoire-v1/`.

## LA RÉFÉRENCE

`Niches/luminaires/assets/carrousels/silex-30-v1/01-cover-fond-blanc.png` — le packshot validé. **Joins-le à la génération** : il verrouille la pièce.

Vérifie la série `silex-30-v1/` et `assets/sections/silex-30-rendu-et-installation-v1/` avant de générer, pour ne pas refaire un décor déjà utilisé.

## LA SCÈNE

- un **mur intérieur** en enduit minéral clair, texturé, qui prend la lumière ;
- **une seule applique Silex 30**, posée à hauteur de regard, allumée ;
- la lumière **frôle le mur** : le grain de l'enduit se lit, les cavités du travertin projettent leurs propres micro-ombres, le noyer prend un reflet chaud ;
- autour, une **pièce habillée** et calme : un banc bas ou une console en bois, un objet ou deux, une plante. Assez pour qu'on sente une maison, pas assez pour détourner le regard ;
- ambiance **fin de journée**, lumière artificielle chaude, contraste doux ;
- cadrage **paysage**, l'applique décentrée selon la règle des tiers, de l'espace calme à côté pour que du texte puisse venir se poser.

## VERROUS PRODUIT

- Deux disques qui se chevauchent : l'un en **travertin** beige à cavités visibles, l'autre en **bois de noyer** ; une **sphère lumineuse** opale à leur jonction.
- Proportions, matières et finitions identiques au packshot de référence. Pas de redessin, pas de chrome, pas de laiton.
- Une seule applique. Aucun autre luminaire Estrora dans le cadre.

## CONTRAINTES NON NÉGOCIABLES

- **Aucune fenêtre sur l'extérieur, aucun balcon, aucun ciel** : intérieur seul.
- **Aucune personne, aucune main, aucun visage.**
- Aucun texte, aucun logo, aucune marque, aucun filigrane.
- Pièce habillée, jamais vide.
- Photoréaliste, pas d'illustration, pas de rendu 3D visible.

## QC

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/sections/notre-histoire-v1/histoire-silex-30-lumiere-rasante.png
```

- [ ] PNG 2000 × 1200
- [ ] une seule applique Silex 30, conforme au packshot : travertin, noyer, sphère opale
- [ ] lumière rasante : le grain du mur et les cavités de la pierre se lisent
- [ ] pièce habillée, aucun extérieur, aucune personne, aucun texte
- [ ] zone calme à côté de la pièce, où du texte pourrait tenir
- [ ] décor différent de ceux déjà utilisés dans `silex-30-v1/`

Écris `PROMPTS.md` et `README.md` dans le même dossier, sur le modèle de `Niches/luminaires/assets/carrousels/macaron-ampoule-v1/`. **Ne touche pas à Shopify** — la pose dans la page se fait ensuite par script.
