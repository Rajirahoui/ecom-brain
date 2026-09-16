# Brief Codex — Épingle 55 : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005007029906536`. Fiche Estrora : « Épingle 55 — Applique murale double tube ».
> Modèle à imiter : la passe **liseuse-30-rendu-et-installation-v1** — 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

## ÉTAPE 1 — LIRE AVANT TOUT

- `raw/decors-reels/projection/` — photos réelles déjà qualifiées. **Regarde-les avant de chercher du neuf.**
- `wiki/concepts/decors-reels-generation-images-produit.md` — sources qui marchent, décors rejetés et pourquoi
- `Niches/luminaires/assets/carrousels/epingle-55-v1/RECHERCHE-DECORS.md` — **les 7 décors déjà publiés, interdits ici**
- `Niches/luminaires/assets/sections/liseuse-30-rendu-et-installation-v1/PROMPTS.md` — la passe de référence, pose murale
- `Niches/luminaires/produits/ae-1005007029906536/source-fournisseur.md` — specs et cotes
- `Niches/luminaires/assets/products/ae-1005007029906536/` — photos fournisseur, verrou produit
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

## LE PRODUIT, VERROU ABSOLU

Épingle 55, **un seul modèle** : platine murale RONDE d'où part une tige métallique fine **pliée en épingle** — deux branches verticales parallèles réunies par une courbe en U en bas. **Deux tubes cylindriques de verre dépoli** montés à deux hauteurs différentes, un sur chaque branche, tenus chacun par une courte bague. Silhouette haute et étroite. **Deux sources lumineuses**, l'une vers le haut, l'autre vers le bas.

Aucun abat-jour, aucun globe, aucune ampoule nue visible, aucun bras articulé, aucune charnière, aucun câble pendant.

**Finition DORÉ (laiton brossé), sur les 7 images sans exception.** Le fournisseur vend aussi du noir : cette finition n'apparaît nulle part. La photo fournisseur `galerie/05.jpg` montre un exemplaire noir et un doré côte à côte — ne reproduis jamais ce mélange.

Cotes sourcées, les seules existantes : hauteur 55 cm, bras court 34,5 cm, largeur de face 10 cm, tube 7 cm de haut et 3 cm de large. Le déport mural n'est pas documenté : ne l'invente pas. Aucune de ces valeurs ne s'affiche sur ces 7 images.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION** : logement français ordinaire, T2/T3 ou maison de lotissement. Plinthes, interrupteurs, prises, radiateur, fenêtre standard avec son encadrement, mobilier de grande surface sans marque, un objet du quotidien laissé en place — un seul, pas cinq.

**Refusé même en photo réelle** : villa d'architecte, penthouse, loft, piscine, hôtel, showroom, **escalier suspendu**, **double hauteur**, volume vide. Ce point a déjà coûté une image sur le carrousel de ce produit : le décor `03-escalier-gris-duplex-lyon` a été rejeté pour escalier à limon central et cage à double hauteur. Ne refais pas cette erreur.

**La pièce doit être habillée.** Chambre → lit fait, drap housse tendu, couette retombant des deux côtés, 2 à 4 oreillers, plaid en pied de lit, un livre sur le chevet. Salon → coussins, plaid sur l'accoudoir, tapis, une tasse posée. Entrée → tapis de passage, patère avec un manteau, panier. Un matelas nu ou une console vide fait sale, l'image est refusée.

Commence par `raw/decors-reels/projection/`. Complète par des recherches neuves : annonces immobilières meublées (PAP), Houzz projets de particuliers, Airbnb, comptes de rénovation d'appartement. **Télécharge chaque nouvelle photo réelle** dans `raw/decors-reels/projection/`, nommée `epingle-55--<slug>.jpg`.

**Aucun des 7 décors du carrousel ne revient** : ni le passage clair de 50 m², ni l'escalier du duplex lyonnais, ni la tête de lit vert d'eau, ni le salon du pavillon familial, ni le coin repas bleu, ni la porte verte du 66 m², ni le dégagement aux boiseries miel. Lance `python3 _Scripts/decors_utilises.py luminaires --exclure` et écarte tout lieu de la liste. Motifs déjà sur-représentés dans la niche, à éviter : **chambre**, **noyer**, **parisien**, **bureau**, **travertin**.

**Deux appliques par scène, en miroir** — décision de Raji du 2026-09-14, même règle que le carrousel. Une version gauche et une version droite, symétriques autour d'un point fixe de la pièce, même hauteur, même échelle, même finition.

Quatre scènes, dans l'usage réel du produit :

1. **Tête de lit d'une chambre ordinaire**, une applique de chaque côté. Chambre différente de celle du carrousel, autre palette, autre logement.
2. **Encadrement d'un miroir d'entrée ou de salle de séjour**, une applique de chaque côté du miroir.
3. **Mur de séjour autour d'un meuble bas ou d'un téléviseur**, les deux appliques rythmant le mur.
4. **Montée d'escalier ordinaire d'une maison de lotissement** — marches pleines, garde-corps simple, mur plein. **Pas de limon central, pas de câbles, pas de marches suspendues, pas de double hauteur.**

Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images

Pose **murale**. Ce produit a une particularité : **les ampoules ne sont pas fournies**, deux G9 sont à poser. La troisième image porte donc sur cette étape, pas sur une vérification générique.

1. `inst-01-coupez-le-courant.png` — tableau électrique résidentiel français, disjoncteur du circuit éclairage clairement abaissé sur `0`, coffret blanc sur mur clair, lumière diffuse.
2. `inst-02-fixez-et-raccordez.png` — pose murale hors tension : platine **ronde dorée** vissée à plat au mur, conducteurs réunis dans des connecteurs **entièrement isolés, aucun cuivre apparent**, tige en épingle approchée, éteinte. Aucun outil flottant.
3. `inst-03-posez-les-ampoules.png` — les deux ampoules **G9** en place dans leurs bagues, l'applique montée droite et allumée, **les deux tubes de verre dépoli éclairés**, l'un vers le haut, l'autre vers le bas. Aucun outil, aucun niveau à bulle.

**1254 × 1254 px**, même traitement photographique que les quatre autres.

## CONTRAINTES NON NÉGOCIABLES

- Géométrie et finition identiques aux photos fournisseur. Doré uniquement, modèle unique, deux tubes à deux hauteurs.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, réduction, compte à rebours. Le filigrane « Trazos » des photos fournisseur ne doit survivre nulle part. Les filigranes d'annonces immobilières se retirent au compositing.
- Aucune valeur chiffrée inventée, aucune cote affichée sur ces 7 images.
- Le raccordement montré est **illustratif** : la notice du fabricant et une intervention hors tension par une personne qualifiée font foi.
- Lumière avec source visible et cohérente. Une pièce éclairée sans source est la signature d'un décor inventé : on régénère en réattachant la photo d'intérieur.

## TRACE ET CAPITALISATION

- `RECHERCHE-DECORS.md` : par scène, URL de l'article, URL de la photo réelle, indices de vraie vie relevés, objet quotidien conservé, et la réponse à « une famille française au salaire médian vit-elle ici ? ».
- `PROMPTS.md` : les 7 prompts exacts.
- `alts.json` : le texte alternatif de chaque image, sur le modèle de celui de liseuse-30.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md` : sources nouvelles utiles, sources décevantes, décors rejetés avec motif, ligne du produit.

## CONTRÔLE FINAL

7 PNG en 1254 × 1254, hashes uniques (`md5 -q *.png | sort | uniq -d` ne rend rien), ouverture visuelle de chacun, vérification de la finition dorée, du modèle unique à deux tubes, des deux appliques par scène de rendu, de l'absence de main et de texte, et de l'absence de tout escalier suspendu ou volume à double hauteur.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
