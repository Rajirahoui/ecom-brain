# Brief Codex — Bille : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005006977136178`. Fiche Shopify : `bille-veilleuse-usb-tactile`.
> Passes livrées : silex-30, liseuse-30, anneau, palet, coupole, colonne-183. Format constant : 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

⚠️ VEILLEUSE USB SANS FIL — gabarit « lampe à poser », adapté : ni tableau électrique, ni platine, ni prise secteur. **Elle se recharge en USB.**

ÉTAPE 1 — LIRE ET CONTRÔLER AVANT TOUT
- `raw/decors-reels/projection/` — photos réelles déjà qualifiées
- `wiki/concepts/decors-reels-generation-images-produit.md`
- **`python3 _Scripts/decors_utilises.py luminaires --exclure`** puis, avant de générer, **`python3 _Scripts/decors_utilises.py luminaires`** → **zéro photo réutilisée**
- `Niches/luminaires/assets/carrousels/bille-v1/RECHERCHE-DECORS.md` — décors du carrousel, interdits ici
- `Niches/luminaires/assets/sections/coupole-rendu-et-installation-v1/PROMPTS.md` — gabarit lampe à poser
- `Niches/luminaires/assets/products/ae-1005006977136178/` — photos fournisseur, verrou produit

LE PRODUIT, VERROU
Bille : petite veilleuse, dôme laiteux posé sur une embase claire, **allumage tactile**, recharge par **câble USB**. Objet de chevet, tenant dans une main.
**UNE SEULE veilleuse par image.**

HABILLAGE — RÈGLE DU 2026-09-14
Ordinaire oui, VIDE NON. Chambre : lit **fait**, couette qui retombe des deux côtés, 2 à 4 oreillers, plaid. Salon : coussins, plaid, tapis. Chambre d'enfant : lit fait, peluche, tapis. UN objet oublié fait vrai, cinq font négligé.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION**, quatre logements DIFFÉRENTS. Cadrages **rapprochés** : l'objet est petit, il doit rester lisible en vignette mobile.
1. **table de chevet** d'une chambre d'adulte, lit fait
2. **chevet d'une chambre d'enfant**, peluche à côté — aucune personne
3. **étagère ou bibliothèque** de salon, à hauteur d'œil
4. **coin bureau ou table de nuit d'appoint**, veilleuse allumée dans une pièce sombre

Télécharge chaque nouvelle photo réelle dans `raw/decors-reels/projection/`, nommée `bille--<slug>.jpg`.
Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images — version veilleuse USB

1. `inst-01-deballez.png` — la veilleuse sortie de son carton, posée sur un chevet, câble USB lové à côté. Carton brun neutre, sans texte ni logo.
2. `inst-02-rechargez.png` — le câble USB branché dans le port de l'embase, l'autre extrémité vers un petit chargeur mural ou une prise USB, veilleuse éteinte. Aucune main.
3. `inst-03-touchez-et-allumez.png` — résultat : la veilleuse **allumée** sur le chevet, dôme lumineux, halo doux dans une chambre en fin de journée. Sans câble apparent, puisqu'elle fonctionne sans fil une fois chargée.

**1254 × 1254 px**.

CONTRAINTES NON NÉGOCIABLES
- Géométrie et finition identiques aux photos fournisseur.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix.
- Aucune valeur chiffrée inventée : ni autonomie, ni puissance, ni capacité de batterie.
- Ni tableau électrique, ni platine, ni raccordement de fils.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` complet, `PROMPTS.md` avec les 7 prompts, **versement** dans `wiki/concepts/decors-reels-generation-images-produit.md`.

CONTRÔLE FINAL
7 PNG en 1254 × 1254, hashes uniques, `decors_utilises.py` à zéro réutilisation, une seule veilleuse par image, pièces habillées, échelle crédible d'un objet de chevet, aucune main, aucun texte.
