# Brief Codex — Anneau : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005009774686158`. Fiche Shopify : `anneau-plafonnier-led-trois-diametres`.
> Passes de référence livrées : `silex-30-rendu-et-installation-v1` et `liseuse-30-rendu-et-installation-v1`. Même format : 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

ÉTAPE 1 — LIRE AVANT TOUT
- `raw/decors-reels/projection/` — photos réelles déjà qualifiées (annonces meublées PAP), **à regarder avant de chercher du neuf**
- `wiki/concepts/decors-reels-generation-images-produit.md`
- `Niches/luminaires/assets/carrousels/anneau-v1/RECHERCHE-DECORS.md` — **les 6 décors déjà publiés, interdits ici**
- `Niches/luminaires/assets/sections/liseuse-30-rendu-et-installation-v1/PROMPTS.md` — la passe précédente
- `Niches/luminaires/assets/products/ae-1005009774686158/` — photos fournisseur, verrou produit
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

LE PRODUIT, VERROU
Anneau : plafonnier rond **monté en surface**, double cercle — anneau extérieur en **BOIS BRUN (noyer)**, disque diffusant blanc au centre. Finition des photos fournisseur 01, 05 et 06. Les versions blanche (02, 03) et noire (04) **n'apparaissent nulle part**.
Cotes sourcées : 40, 50 ou 60 cm de diamètre, 14 cm de hauteur.
**UN SEUL plafonnier par image**, sans exception — décision tranchée pour ce produit.

HABILLAGE DE LA PIÈCE — RÈGLE AJOUTÉE LE 2026-09-14
Ordinaire oui, VIDE NON. Les annonces immobilières photographient des logements en état des lieux : matelas nu, table sans rien, étagères vides. On garde le lieu, on habille la pièce.
- Chambre : lit FAIT — drap housse tendu, couette retombant des deux côtés, 2 à 4 oreillers, plaid en pied de lit, un livre ou une lampe sur le chevet.
- Salon : coussins sur le canapé, plaid sur un accoudoir, tapis, un objet posé.
- Entrée, couloir : tapis de passage, patère avec un manteau, panier ou paire de chaussures rangée.
Dosage : UN objet oublié fait vrai, cinq font négligé. Une chambre au matelas nu est refusée.


## A — « Le rendu chez vous », 4 images

Régime **PROJECTION** : appartement T2/T3 ou maison de lotissement français. Plinthes, interrupteurs, prises, radiateur, fenêtre standard, mobilier de grande surface sans marque, un objet du quotidien laissé en place. Plafond **bas**, vu d'en dessous, comme dans un vrai logement.

Commence par `raw/decors-reels/projection/`. Complète par des recherches neuves (annonces immobilières meublées, Houzz projets de particuliers). Télécharge chaque nouvelle photo réelle dans `raw/decors-reels/projection/`, nommée `anneau--<slug>.jpg`.

**Aucun des 6 décors du carrousel ne revient** : ni la chambre mansardée, ni le couloir de château, ni le salon soft-brutaliste, ni la cuisine en chêne teinté, ni le passage en palissandre, ni la cuisine graphique.

Quatre scènes, un plafonnier chacune :
1. **couloir de distribution** d'appartement, portes de chambres
2. **chambre parentale** ordinaire, plafonnier centré au-dessus du lit
3. **salon** de T3 avec canapé courant, plafonnier au centre de la pièce
4. **entrée ou dégagement** avec porte d'entrée, patère, tapis

Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images

Pose **au plafond**.

1. `inst-01-coupez-le-courant.png` — tableau électrique résidentiel français, disjoncteur du circuit éclairage clairement abaissé sur `0`, coffret blanc sur mur clair.
2. `inst-02-fixez-et-raccordez.png` — pose au plafond hors tension : platine métallique vissée à plat au plafond, conducteurs réunis dans des connecteurs **entièrement isolés, aucun cuivre apparent**, corps de l'Anneau approché, éteint. Aucun outil flottant.
3. `inst-03-reposez-et-verifiez.png` — résultat : le plafonnier posé à plat contre le plafond, allumé, couronne lumineuse régulière, anneau de bois net. Aucun outil, aucun niveau à bulle.

**1254 × 1254 px**, même traitement photographique.

CONTRAINTES NON NÉGOCIABLES
- Géométrie et finition identiques aux photos fournisseur : bois brun uniquement.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, réduction. Les filigranes d'annonces se retirent au compositing. La marque fournisseur « CASSI Lighting Store » n'apparaît nulle part.
- Aucune valeur chiffrée inventée.
- Le raccordement montré est **illustratif** : notice du fabricant et intervention hors tension par une personne qualifiée font foi.
- Lumière avec source visible et cohérente. Un plafonnier blanc sur plafond blanc doit rester lisible : il est **allumé** dans les quatre rendus.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` : par scène, URL de l'article, URL de la photo réelle, indices de vraie vie, objet quotidien, réponse à « une famille française au salaire médian vit-elle ici ? ».
- `PROMPTS.md` : les 7 prompts exacts.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md`.

CONTRÔLE FINAL
7 PNG en 1254 × 1254, hashes uniques, ouverture visuelle de chacun, vérification de la finition bois brun, d'un seul plafonnier par image, et de l'absence de main et de texte.
