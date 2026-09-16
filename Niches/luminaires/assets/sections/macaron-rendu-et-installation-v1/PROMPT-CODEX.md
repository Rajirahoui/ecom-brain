# Brief Codex — Macaron : « Le rendu, chez vous » + « L'installation »

> Produit AliExpress `1005005422092584`, aspiré dans `Niches/luminaires/refs/ae-1005005422092584/`.
> Fiche Estrora : « Macaron », handle `macaron-suspension-deux-coques`, créée en **brouillon** le 2026-09-16.
> Le carrousel du produit est produit en parallèle dans `Niches/luminaires/assets/carrousels/macaron-v1/`. **Ne pas y toucher, et ne pas réutiliser ses décors.**
> Format constant des passes précédentes : 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## OBJECTIF

Produire **7 images carrées 1254 × 1254 px** dans `Niches/luminaires/assets/sections/macaron-rendu-et-installation-v1/` :

```
rendu-01-<slug>.png   rendu-02-<slug>.png   rendu-03-<slug>.png   rendu-04-<slug>.png
inst-01-coupez-le-courant.png
inst-02-fixez-et-raccordez.png
inst-03-posez-l-ampoule.png
```

Plus un `alts.json` au format de `epingle-55-rendu-et-installation-v1/alts.json`.

## ÉTAPE 1 — LIRE AVANT TOUT

- `Niches/luminaires/refs/ae-1005005422092584/galerie/` et `variantes/` — **le verrou produit**
- `Niches/luminaires/assets/carrousels/macaron-v1/PROMPT-CODEX.md` — les six modèles, leurs cotes, et les décors déjà pris par le carrousel
- `Niches/luminaires/assets/sections/epingle-55-rendu-et-installation-v1/` — le gabarit à transposer, `PROMPTS.md` et `alts.json`
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 13**
- `raw/decors-reels/projection/` et `wiki/concepts/decors-reels-generation-images-produit.md`

## LE PRODUIT — verrou

Suspension à **deux coques empilées**, séparées par un **disque intercalaire clair**, fin, un peu plus large que la coque haute. Coque basse toujours **évasée, ouverte vers le bas**, intérieur clair. **Câble textile noir fin**, rosace noire. Finitions **mates**.

Les six modèles vendus, et aucun autre :

| Nom Estrora | Coque haute | Coque basse | Cotes |
|---|---|---|---|
| Moutarde et rose | cylindre jaune moutarde | bol rose poudré | 18 × 24 cm |
| Rose et marine | cylindre rose poudré | bol bleu marine | 18 × 24 cm |
| Anthracite et marine | bol gris anthracite | bol bleu marine | 22 × 22 cm |
| Rose et vert menthe | bol rose poudré | bol vert menthe | 22 × 22 cm |
| Bleu ciel et jaune | bol bleu ciel | bol jaune moutarde | 29 × 28 cm |
| Bleu ciel et orange | bol bleu ciel | bol orange terracotta | 29 × 28 cm |

Fil de **150 cm**, cache-fil de **14 cm**, douille **E27**, **ampoule non fournie**, tension 90-260 V. Aucune cote ne s'affiche sur ces sept images.

## A — « Le rendu, chez vous », 4 images

Régime **PROJECTION** : logement français ordinaire, en plus soigné. Plinthes, interrupteurs, prises, parquet stratifié ou carrelage courant, mobilier de grande surface sans marque, **un** objet du quotidien laissé en place. Test : « une famille au salaire médian vit-elle ici ? »

Une suspension se pose **au-dessus d'un plan** : table, îlot, plan de travail, console. Jamais au milieu du vide.

| # | Scène | Modèle | Exemplaires |
|---|---|---|---|
| `01` | table de repas d'un séjour de T3 | Moutarde et rose | 3 en ligne |
| `02` | îlot ou plan de travail de cuisine | Bleu ciel et jaune | 2 |
| `03` | coin repas d'une pièce de vie | Rose et marine | 2 |
| `04` | salle à manger à mur foncé | Anthracite et marine | 3 en ligne |

**Quatre logements différents**, aucun de ceux du carrousel `macaron-v1`, aucun déjà brûlé dans la niche.

**L'accord produit / décor est la contrainte n°1.** Le décor est choisi pour que ses matières reprennent les deux couleurs du modèle : moutarde et rose sur chêne clair et terre cuite ; bleu ciel et jaune dans une cuisine claire en bois naturel ; rose et marine sur bois moyen et textile bleu ; anthracite et marine dans une pièce du soir, mur foncé et bois sombre. Une scène où le modèle jure avec la palette est rejetée.

**Cadrage** : la suspension la plus proche occupe **20 à 35 % de la hauteur**, caméra à 1,5-2,5 m, décor en fragments, suspensions **allumées**, halo chaud contenu. Bas de la coque à **60-80 cm au-dessus de la table**.

**La pièce doit être habillée** : vaisselle posée, planche, torchon, une tasse, une chaise légèrement décalée. Un objet oublié fait vrai, cinq font négligé.

## B — « L'installation », 3 images — gabarit raccordement au plafond

Cette suspension **se raccorde**, elle ne se branche pas. On reprend le gabarit d'Épingle 55, adapté à une suspension de plafond.

1. `inst-01-coupez-le-courant.png` — tableau électrique résidentiel français, le disjoncteur d'éclairage **abaissé**. Aucune main, aucun visage.
2. `inst-02-fixez-et-raccordez.png` — la **rosace noire vissée au plafond**, les conducteurs **entièrement isolés dans deux connecteurs**, le câble textile noir qui descend. Suspension éteinte. Aucune main, aucun fil nu visible.
3. `inst-03-posez-l-ampoule.png` — résultat : la suspension montée droite au-dessus d'une table, **allumée**, coque basse ouverte vers le plan. Modèle **Moutarde et rose**. Aucun outil, aucune main.

## CONTRAINTES NON NÉGOCIABLES

- Géométrie identique aux photos fournisseur sur les sept images : deux coques, disque intercalaire, câble noir fin, finitions mates.
- Un seul modèle par image ; le nombre d'exemplaires de la table, jamais un autre.
- **Aucun extérieur visible**, ni direct ni en reflet — § 13 de la recette.
- Aucune personne, **aucune main**, aucun visage, aucune femme.
- Aucun texte, logo, filigrane, cote, prix.
- Aucun fil dénudé apparent sur l'étape 2 : c'est une image d'électricité, elle doit être juste.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/sections/macaron-rendu-et-installation-v1/*.png
md5 -q Niches/luminaires/assets/sections/macaron-rendu-et-installation-v1/*.png | sort | uniq -d
python3 _Scripts/decors_utilises.py luminaires
```

- [ ] sept PNG carrés 1254 × 1254, hashes uniques
- [ ] même silhouette partout, disque intercalaire visible
- [ ] compte d'exemplaires conforme, un seul modèle par image
- [ ] décor accordé aux deux couleurs du modèle
- [ ] produit à 20-35 % de la hauteur, pièce habillée, indices de vraie vie
- [ ] étape 2 : connecteurs fermés, aucun conducteur nu
- [ ] aucun extérieur, aucune personne, aucune main, aucun texte
- [ ] quatre logements distincts, aucun repris du carrousel ni déjà brûlé

Écris `README.md`, `RECHERCHE-DECORS.md`, `PROMPTS.md` et `alts.json`, puis enrichis `wiki/concepts/decors-reels-generation-images-produit.md` d'un retour de passe daté.

**Ne touche pas à Shopify.**
