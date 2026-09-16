# Brief Codex — carrousel epingle-55 v1

> Produit AliExpress `1005007029906536`. Fiche Shopify : « Épingle 55 — Applique murale double tube ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour epingle-55, avec des décors repris de vraies photographies d'intérieurs français, pas d'ambiances inventées au fil du prompt.

## ÉTAPE 1 — LIRE AVANT TOUT

- Niches/luminaires/produits/ae-1005007029906536/source-fournisseur.md (specs, variantes, cotes, pièges)
- Niches/luminaires/refs/ae-1005007029906536/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005007029906536/ (5 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/refs/ae-1005007029906536/description/06.jpg et 07.jpg (schémas cotés de la version dorée)
- Niches/luminaires/assets/carrousels/liseuse-30-v1/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

## ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA, et le rendu s'en ressent.

Cherche la PIÈCE, pas le produit. Cette applique se pose à hauteur d'épaule, de part et d'autre d'un point fixe : **tête de lit, mur de télévision, couloir de distribution, montée d'escalier, entrée, coin lecture, salle à manger**. Tape ces pièces en français et en anglais.

**Régime : PROJECTION.** Ce carrousel doit faire se reconnaître le client, pas le faire rêver. Le décor cible est le logement français ordinaire, en plus soigné : T2 ou T3, maison de lotissement, studio. On doit voir des plinthes, des interrupteurs, des prises, un radiateur, du parquet stratifié ou du carrelage courant, des fenêtres standard avec leur encadrement, du mobilier de grande surface d'ameublement. Un objet du quotidien qui traîne, un seul.

**Refusé même en photo réelle** : villa d'architecte, penthouse, loft, piscine, double hauteur, hôtel, showroom, volume vide où un fauteuil attend le photographe.

**La pièce doit être habillée.** Les annonces immobilières photographient des logements vides : on garde le lieu, on habille à la génération. Chambre → lit fait, drap housse tendu, couette retombant des deux côtés, 2 à 4 oreillers, plaid en pied de lit, un livre sur le chevet. Salon → coussins, plaid sur l'accoudoir, tapis, une tasse posée. Couloir → tapis de passage, patère avec un manteau. Un matelas nu fait sale et l'image est refusée.

Sources à privilégier, dans cet ordre pour le régime projection : **PAP** (annonces meublées, la meilleure source de la série), **Houzz France** (rénovations de particuliers), **Airbnb**, comptes Instagram de rénovation d'appartement, Côté Maison « visite privée ». Les magazines restent bons pour la lumière et la composition mais versent vite dans le trop beau : filtrer.

Pour chaque décor retenu, relève des éléments vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type, température et **source** de la lumière ; heure de la journée ; emplacement où les deux appliques viendraient naturellement se poser.

Test à écrire pour chaque décor : « une famille française qui gagne le salaire médian vit-elle ici ? » Si non, le décor saute.

**Sélectionne 7 décors distincts.** Écris la recherche dans `Niches/luminaires/assets/carrousels/epingle-55-v1/RECHERCHE-DECORS.md` avec, pour chaque décor, l'URL de la photo d'intérieur réelle retenue. Sans ces URLs, le reste ne compte pas.

**AVANT de chercher** : ouvre `raw/decors-reels/` (79 photographies déjà en banque, `projection/` et `vitrine/`, inventaire dans `_index.md`) et lis `wiki/concepts/decors-reels-generation-images-produit.md`, qui dit où chercher et ce qui a déjà échoué. Une base déjà qualifiée épargne une recherche.

**AUCUN DÉCOR DÉJÀ PUBLIÉ DANS LA NICHE NE PEUT RESERVIR.** Lance :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

et écarte tout lieu de cette liste. Compte aussi comme répétition le même logement vu d'une autre pièce, et le même motif décoratif répété. Motifs déjà sur-représentés dans la niche, à éviter dans tes noms de scènes et tes choix : **chambre** (21), **noyer** (17), **parisien** (15), **bureau** (13), **travertin** (9), **salon** (8), **couloir** (7), **cuisine** (7). Les 20 passes précédentes ont déjà brûlé 78 photos réelles.

**APRÈS avoir choisi** : télécharge chaque photo réelle retenue dans `raw/decors-reels/projection/`, nommée `epingle-55--<slug>.jpg`. Ce sont des sources : on les garde telles quelles, on ne les édite pas, on ne les republie pas.

**APRÈS la génération** : ajoute à `wiki/concepts/decors-reels-generation-images-produit.md` les sources nouvelles qui ont donné de bonnes bases, celles qui ont déçu, les décors rejetés avec leur motif, et la ligne du produit dans le tableau des passes.

## MULTI-EXEMPLAIRES — décision de Raji du 2026-09-14

**TOUJOURS PAR PAIRE sur les 7 décors lifestyle.** Chaque scène montre **exactement deux appliques** : une version gauche et une version droite, en miroir l'une de l'autre, à la même hauteur, symétriques autour d'un point fixe de la pièce — lit, téléviseur, miroir, porte, canapé.

C'est l'usage réel du produit et c'est ce qui rend visible l'existence des deux orientations. Les deux exemplaires sont strictement identiques au verrou produit, même échelle, même hauteur, même finition dorée, espacement crédible pour la pièce.

**La cover 01, la macro 03 et la slide de cotes 10 montrent toujours UN SEUL exemplaire.**

## ÉTAPE 3 — GÉNÉRER 10 IMAGES

Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image, et la photo d'intérieur réelle attachée comme base de décor.

Sortie dans `Niches/luminaires/assets/carrousels/epingle-55-v1/` :

- `01-cover-fond-blanc.png` — le produit seul sur fond blanc pur, de face, tige et deux tubes entièrement visibles, sans texte, sans meuble, sans décor, sans ombre lourde
- `02` à `08` — les 7 décors issus de ta recherche, nommés `NN-<slug-du-lieu>.png`, sans texte, **deux appliques en miroir dans chacun**
- `09-macro-finition.png` — gros plan de la jonction entre la tige dorée et le tube de verre dépoli : bague de serrage, grain du laiton brossé, translucidité du verre. Profondeur de champ courte. Aucune pièce technique inventée.
- `10-dimensions.png` — produit de face sur fond studio ivoire, un seul exemplaire, cotes lisibles sur mobile

Total : exactement 10 fichiers. Contrôle de fin : `ls *.png | wc -l` doit rendre 10.

## ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES

**Géométrie du produit — verrou absolu.**
- Applique **murale fixe**. Jamais plafonnier, jamais lampadaire, jamais spot orientable.
- Platine **ronde** plaquée contre un mur vertical.
- De cette platine part une **tige métallique fine pliée en épingle** : deux branches verticales parallèles réunies par une courbe en U en bas. La silhouette est haute et étroite.
- **Deux tubes cylindriques de verre dépoli**, montés à **deux hauteurs différentes**, un sur chaque branche : un tube haut, un tube bas. Chaque tube est tenu par une courte bague métallique.
- Les tubes éclairent **vers le haut et vers le bas**.
- Aucun abat-jour, aucun globe, aucune ampoule nue visible, aucun bras articulé, aucune charnière, aucun câble pendant.
- Géométrie jamais redessinée, jamais reproportionnée. La silhouette reste haute et fine : ne la transforme pas en applique large, en lustre ni en barre horizontale.

**Finition — décision de Raji du 2026-09-14.**
- **DORÉ (laiton brossé) sur les 10 images sans exception**, tige, bagues et platine.
- Le fournisseur vend aussi du noir : **cette finition ne doit apparaître sur aucune image**. La photo fournisseur `galerie/05.jpg` montre un exemplaire noir et un doré côte à côte — ne reproduis jamais ce mélange. Les photos `galerie/02.jpg`, `galerie/03.jpg` et `description/01.jpg`, `03.jpg`, `04.jpg` montrent la version noire : elles verrouillent seulement la géométrie, jamais la couleur.

**Cotes — les seules valeurs affichables sur la slide 10.**
- hauteur `55 cm`
- bras court `34,5 cm`
- largeur `10 cm`
- tube `7 cm` de haut
- tube `3 cm` de large

**INTERDICTION DU SYMBOLE Ø.** N'écris jamais « Ø » sur une slide. Écris la mesure nue : « 3 cm », jamais « Ø 3 cm ».

**N'affiche aucun déport mural.** Il n'est documenté nulle part dans la fiche fournisseur. Le 10 cm est une largeur vue de face, pas une profondeur. Ne l'invente pas.

**Toute valeur absente de cette liste n'existe pas** : pas de puissance en watts, pas de poids, pas de longueur de câble, pas de température de couleur, pas de lumens. Ne les invente pas, ne les affiche pas.

**Gate HALAL.**
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf la 10. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ni mention d'urgence.
- Aucun chiffre, avis ou témoignage inventé.

**Pièges de ce produit.**
- Les photos fournisseur portent le filigrane « Trazos » en haut à gauche. Il ne doit survivre sur aucun rendu.
- Les schémas `description/06` à `09` portent des badges « Left » et « Right » : ces badges ne doivent apparaître sur aucune image générée.
- Les rendus fournisseur montrent des murs moulurés très haut de gamme. Ce n'est **pas** le régime de ce carrousel : on reprend la géométrie du produit, pas le décor des photos fournisseur.
- D'où vient la lumière ? Une pièce éclairée sans source visible ni cohérente est la signature d'un décor inventé par le moteur. On régénère en réattachant la photo d'intérieur.

**Contrôle avant livraison.**
- Ouvrir les 10 fichiers un par un, vérifier que chacun montre ce que son nom annonce.
- `md5 -q *.png | sort | uniq -d` doit ne rien rendre.
- Vérifier que les 7 décors montrent bien deux appliques dorées en miroir, et que la 01, la 09 et la 10 n'en montrent qu'une.

## ÉTAPE 5 — LIVRER

Écris `Niches/luminaires/assets/carrousels/epingle-55-v1/PROMPTS.md` sur le modèle de celui de liseuse-30-v1 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de `RECHERCHE-DECORS.md`.

Écris aussi `README.md` : sommaire des 10 slides, statut, QC passé.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
