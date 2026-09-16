# Brief Codex — Palet : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005008554761179`. Fiche Shopify : `palet-suspension-disque-led`.
> Passes de référence livrées : `silex-30-`, `liseuse-30-` et `anneau-rendu-et-installation-v1`. Même format : 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

ÉTAPE 1 — LIRE ET CONTRÔLER AVANT TOUT
- `raw/decors-reels/projection/` — photos réelles déjà qualifiées, **à regarder avant de chercher du neuf**
- `wiki/concepts/decors-reels-generation-images-produit.md`
- **`python3 _Scripts/decors_utilises.py luminaires --exclure`** — sort la liste de TOUS les décors déjà publiés dans la niche. Aucun ne peut resservir.
- **`python3 _Scripts/decors_utilises.py luminaires`** — à relancer avant de générer : il doit afficher **zéro photo réutilisée**.
- `Niches/luminaires/assets/carrousels/palet-v1/RECHERCHE-DECORS.md` — les 7 décors du carrousel, interdits ici
- `Niches/luminaires/assets/products/ae-1005008554761179/` — photos fournisseur, verrou produit

LE PRODUIT, VERROU
Palet : **suspension** en disque plat, câble fin depuis une rosace au plafond, lumière diffusée vers le bas. Diamètres sourcés : 30 ou 40 cm.
**UNE SEULE suspension par image** — décision tranchée pour ce produit.

HABILLAGE DE LA PIÈCE — RÈGLE DU 2026-09-14
Ordinaire oui, VIDE NON. Les annonces immobilières montrent des logements en état des lieux. On garde le lieu et on habille la pièce :
- salle à manger : nappe ou sets, quelques pièces de vaisselle, un bouquet simple ;
- cuisine : deux ou trois objets en place, plan ni vide ni encombré ;
- salon : coussins, plaid, tapis, un objet posé ;
- chambre : lit **fait**, couette qui retombe des deux côtés, 2 à 4 oreillers.
Dosage : UN objet oublié fait vrai, cinq font négligé.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION** : T2/T3 ou maison de lotissement français. Plinthes, interrupteurs, prises, radiateur, fenêtre standard, mobilier de grande surface sans marque.

Une suspension se pose **au-dessus d'un plan**, jamais au milieu du vide. Quatre scènes :
1. **table de salle à manger** d'un appartement ordinaire, suspension centrée
2. **îlot ou plan de travail** d'une cuisine courante
3. **table de cuisine ronde** d'un coin repas, plafond bas
4. **bureau ou coin travail** d'une chambre ou d'un séjour

Les décors doivent être des logements **différents les uns des autres** : quatre annonces distinctes, quatre villes si possible. Télécharge chaque nouvelle photo réelle dans `raw/decors-reels/projection/`, nommée `palet--<slug>.jpg`.

Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images

Pose **au plafond**, suspension sur câble.

1. `inst-01-coupez-le-courant.png` — tableau électrique résidentiel français, disjoncteur du circuit éclairage abaissé sur `0`.
2. `inst-02-fixez-et-raccordez.png` — pose au plafond hors tension : platine vissée à plat, conducteurs dans des connecteurs **entièrement isolés, aucun cuivre apparent**, rosace et câble du Palet approchés, disque éteint. Aucun outil flottant.
3. `inst-03-reposez-et-verifiez.png` — résultat : la suspension pendue droite au-dessus d'une table, rosace plaquée au plafond, câble parfaitement vertical, disque allumé. Aucun outil, aucun niveau à bulle.

**1254 × 1254 px**.

CONTRAINTES NON NÉGOCIABLES
- Géométrie et finition identiques aux photos fournisseur.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix. Les filigranes d'annonces se retirent au compositing.
- Aucune valeur chiffrée inventée. Cotes sourcées : 30 ou 40 cm.
- Raccordement **illustratif** : notice du fabricant et intervention hors tension par une personne qualifiée font foi.
- Lumière avec source visible et cohérente.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` : par scène, URL de l'article, URL de la photo réelle, indices de vraie vie, objet quotidien, réponse à « une famille française au salaire médian vit-elle ici ? ».
- `PROMPTS.md` : les 7 prompts exacts.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md`.

CONTRÔLE FINAL
7 PNG en 1254 × 1254, hashes uniques, `python3 _Scripts/decors_utilises.py luminaires` à zéro photo réutilisée, ouverture visuelle de chacun, vérification d'une seule suspension par image, des pièces habillées, et de l'absence de main et de texte.
