# Brief Codex — Coupole : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005009819402347`. Fiche Shopify : `coupole-lampe-a-poser-verre-laiton`.
> Passes livrées : `silex-30-`, `liseuse-30-`, `anneau-` et `palet-rendu-et-installation-v1`. Même format : 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

⚠️ CE PRODUIT N'EST PAS CÂBLÉ — C'EST UNE LAMPE À POSER
Coupole se branche sur une prise. **Les trois images d'installation ne montrent donc NI tableau électrique, NI platine, NI raccordement de fils.** On montre la mise en service réelle d'une lampe à poser. C'est la première passe de ce type : elle servira de gabarit aux quatre lampes suivantes (Colonne 183, Bille, Halo, Fuseau).

ÉTAPE 1 — LIRE ET CONTRÔLER AVANT TOUT
- `raw/decors-reels/projection/` — photos réelles déjà qualifiées, à regarder avant de chercher du neuf
- `wiki/concepts/decors-reels-generation-images-produit.md`
- **`python3 _Scripts/decors_utilises.py luminaires --exclure`** — la liste de TOUS les décors déjà publiés. Aucun ne peut resservir.
- **`python3 _Scripts/decors_utilises.py luminaires`** — à relancer avant de générer : **zéro photo réutilisée**.
- `Niches/luminaires/assets/carrousels/coupole-v1/RECHERCHE-DECORS.md` — les 8 décors du carrousel, interdits ici
- `Niches/luminaires/assets/products/ae-1005009819402347/` — photos fournisseur, verrou produit

LE PRODUIT, VERROU
Coupole : **lampe à poser**, abat-jour en dôme de verre nervuré, piètement et embase laiton, interrupteur sur le cordon, fiche secteur. Cotes sourcées : abat-jour 30 cm, hauteur totale 40 cm, base 17,5 cm.
**UNE SEULE lampe par image.**

HABILLAGE DE LA PIÈCE — RÈGLE DU 2026-09-14
Ordinaire oui, VIDE NON. Les annonces immobilières montrent des logements en état des lieux : on garde le lieu, on habille la pièce. Chambre : lit **fait**, couette qui retombe des deux côtés, 2 à 4 oreillers, plaid. Salon : coussins, plaid, tapis, un objet posé. Bureau : carnet, tasse, une plante. Dosage : UN objet oublié fait vrai, cinq font négligé.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION** : T2/T3 ou maison de lotissement. Plinthes, interrupteurs, **prises visibles** — utile ici, la lampe se branche.

Quatre scènes, quatre logements DIFFÉRENTS :
1. **table de chevet** d'une chambre ordinaire, lit fait
2. **console d'entrée** ou meuble bas de couloir
3. **bureau** de coin travail, dans une chambre ou un séjour
4. **bout de buffet ou d'étagère** de salon, à côté d'un canapé

Télécharge chaque nouvelle photo réelle dans `raw/decors-reels/projection/`, nommée `coupole--<slug>.jpg`.

Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images — VERSION LAMPE À POSER

1. `inst-01-deballez.png` — la lampe sortie de son carton, posée sur un meuble : dôme de verre, piètement laiton, cordon encore lové. Carton brun neutre ouvert à côté, sans aucun texte ni logo imprimé dessus.
2. `inst-02-posez-et-branchez.png` — gros plan de la fiche secteur engagée dans une **prise murale française standard**, cordon qui descend le long du meuble, lampe éteinte au second plan. Prise et plinthe nettes. Aucune main.
3. `inst-03-allumez.png` — résultat : la lampe posée, **allumée**, halo chaud sur le meuble et le mur, interrupteur du cordon visible au premier plan, flou léger.

**1254 × 1254 px**.

CONTRAINTES NON NÉGOCIABLES
- Géométrie et finition identiques aux photos fournisseur.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, mention d'urgence. Les filigranes d'annonces se retirent au compositing.
- Aucune valeur chiffrée inventée. Cotes sourcées : 30 cm d'abat-jour, 40 cm de hauteur, 17,5 cm de base.
- Aucune référence à un tableau électrique, à une platine ou à un raccordement : ce produit se branche.
- Lumière avec source visible et cohérente.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` : par scène, URL de l'article, URL de la photo réelle, indices de vraie vie, objet quotidien, réponse à « une famille française au salaire médian vit-elle ici ? ».
- `PROMPTS.md` : les 7 prompts exacts.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md`, en notant que ce brief inaugure le gabarit d'installation « lampe à poser ».

CONTRÔLE FINAL
7 PNG en 1254 × 1254, hashes uniques, `decors_utilises.py` à zéro réutilisation, ouverture visuelle de chacun, vérification d'une seule lampe par image, des pièces habillées, de la prise française sur l'image 2, et de l'absence de main et de texte.
