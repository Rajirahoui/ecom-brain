# Brief Codex — Colonne 183 : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005009580354246`. Fiche Shopify : `colonne-183-lampadaire-led-variation`.
> Passes livrées : silex-30, liseuse-30, anneau, palet, coupole. Format constant : 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

⚠️ LAMPADAIRE QUI SE BRANCHE — gabarit d'installation « lampe à poser », inauguré sur Coupole : ni tableau électrique, ni platine, ni raccordement de fils.

ÉTAPE 1 — LIRE ET CONTRÔLER AVANT TOUT
- `raw/decors-reels/projection/` — photos réelles déjà qualifiées
- `wiki/concepts/decors-reels-generation-images-produit.md`
- **`python3 _Scripts/decors_utilises.py luminaires --exclure`** puis, avant de générer, **`python3 _Scripts/decors_utilises.py luminaires`** → **zéro photo réutilisée**
- `Niches/luminaires/assets/carrousels/colonne-183-v1/RECHERCHE-DECORS.md` — les 8 décors du carrousel, interdits ici
- `Niches/luminaires/assets/sections/coupole-rendu-et-installation-v1/PROMPTS.md` — le gabarit d'installation à transposer
- `Niches/luminaires/assets/products/ae-1005009580354246/` — photos fournisseur, verrou produit

LE PRODUIT, VERROU
Colonne 183 : lampadaire **noir**, base ronde plate et fine, tige droite, terminée par un **col de cygne** portant une tête plate ovale orientable qui éclaire vers le haut. 183 cm de haut, base 25 cm, tige 3,5 cm.
Pièges des photos fournisseur : la 05 montre des personnes, la 01 une main tenant une télécommande. **Aucune personne, aucune main, aucune télécommande** dans les rendus.
**UN SEUL lampadaire par image.**

HABILLAGE — RÈGLE DU 2026-09-14
Ordinaire oui, VIDE NON. Salon : coussins, plaid, tapis, un objet posé. Chambre : lit **fait**, couette qui retombe, 2 à 4 oreillers. Bureau : carnet, tasse, plante. UN objet oublié fait vrai, cinq font négligé.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION**, quatre logements DIFFÉRENTS. Un lampadaire de 183 cm se pose **à côté d'une assise**, jamais au milieu d'une pièce.
1. **angle de canapé** d'un salon de T3
2. **coin lecture** avec fauteuil, dans un séjour ou une chambre
3. **coin bureau** d'une pièce de vie
4. **chambre** à côté d'un lit fait ou d'une commode

Télécharge chaque nouvelle photo réelle dans `raw/decors-reels/projection/`, nommée `colonne-183--<slug>.jpg`.
Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images — gabarit lampe à poser

1. `inst-01-deballez.png` — le lampadaire sorti de son carton : base, tige en deux sections et tête posées côte à côte sur un parquet ou un tapis, carton brun neutre ouvert, sans texte ni logo.
2. `inst-02-assemblez-et-branchez.png` — la tige vissée dans la base, le lampadaire debout, et la fiche engagée dans une **prise murale française standard**, cordon le long de la plinthe, lampadaire éteint. Aucune main.
3. `inst-03-orientez-et-allumez.png` — résultat : le lampadaire debout à côté d'une assise, **allumé**, tête orientée vers le plafond, halo large. Aucun outil, aucune télécommande.

**1254 × 1254 px**.

CONTRAINTES NON NÉGOCIABLES
- Géométrie identique aux photos fournisseur, noir uniquement, col de cygne et tête ovale respectés.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix. Texte allemand gravé sur cinq photos fournisseur — n'en reprendre aucun.
- Cotes sourcées : 183 cm, base 25 cm, tige 3,5 cm. Aucune valeur inventée.
- Ni tableau électrique, ni platine, ni fils : ce produit se branche.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` complet, `PROMPTS.md` avec les 7 prompts, **versement** dans `wiki/concepts/decors-reels-generation-images-produit.md`.

CONTRÔLE FINAL
7 PNG en 1254 × 1254, hashes uniques, `decors_utilises.py` à zéro réutilisation, un seul lampadaire par image, pièces habillées, aucune main, aucun texte.
