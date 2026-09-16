# Brief Codex — carrousel linea v1

> Produit AliExpress `1005010305622556`. Fiche Shopify : « Linéa — Applique extérieure LED linéaire, 55 à 145 cm ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour linea, avec des décors qui reposent sur de vraies références d'architecture et d'extérieurs, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005010305622556/fiche.md (specs, variantes, pièges)
- Niches/luminaires/assets/products/ae-1005010305622556/ (7 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/silex-30-v1/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md, en particulier le § 13 et la règle des deux exemplaires
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA, et le rendu s'en ressent.

Cherche le LIEU, pas le produit. TOUS LES DÉCORS SONT EN EXTÉRIEUR — tranché par Raji le 2026-09-13. Aucun décor intérieur, même si les photos fournisseur en montrent un. Lieux visés : façade de maison contemporaine, entrée et porte d'entrée, terrasse, pergola, mur de jardin, allée et escalier extérieur, piscine, garage et car-port. Tape ces lieux en français et en anglais, au niveau de gamme visé — par exemple « façade maison contemporaine éclairage », « luxury modern house facade at dusk », « terrasse pierre pergola soir ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Dezeen, ArchDaily, Houzz, Ideat, Milk Decoration, Maison&Objet. Écarte tout résultat venant d'une fiche produit, d'une place de marché ou d'un site de luminaires, même s'il est beau.

Retiens des photographies de lieux RÉELS, réellement construits et photographiés. Pour chacune, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts du mur et du sol ; palette précise ; type, température et SOURCE de la lumière ; heure de la journée ; emplacement où la barre viendrait naturellement se poser.

Sélectionne 7 décors extérieurs distincts, tous crédibles dans une maison française. Écris la recherche dans Niches/luminaires/assets/carrousels/linea-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo réelle retenue. Sans ces URLs, le reste ne compte pas.

Heure de la journée : la majorité des décors est à l'heure bleue ou de nuit, parce que c'est là que la barre se voit. Un ou deux décors de jour suffisent à montrer le produit éteint et son profil fin.

À la génération, le décor réel est la BASE : tu y intègres le produit verrouillé sur les photos fournisseur. Tu n'inventes pas le lieu, tu l'occupes. Architecture, matières, lumière et ses sources restent celles de la photo de départ.

DÉCORS DE VRAIE VIE — RÈGLE PRIORITAIRE, POSÉE PAR RAJI LE 2026-09-13
Le but d'un décor n'est pas d'être beau, c'est que le client se dise « c'est chez moi ». Une villa d'architecte ne déclenche que de l'admiration, et l'admiration n'achète rien.

Le décor cible est le LOGEMENT FRANÇAIS ORDINAIRE, en plus soigné : appartement T2 ou T3, maison de lotissement, studio. On doit y voir :
- murs peints unis, blanc cassé ou couleur simple ; pas de béton coffré, pas de pierre monolithique
- PLINTHES, INTERRUPTEURS, PRISES DE COURANT, RADIATEUR : ces détails rendent la pièce crédible, leur absence signe l'image de magazine
- parquet stratifié, carrelage ordinaire ou moquette courte ; pas de marbre au sol
- fenêtres standard avec leur encadrement ; pas de baie vitrée toute hauteur, pas de verrière d'atelier
- mobilier accessible de grande surface d'ameublement, sans marque visible
- un objet du quotidien qui traîne : télécommande, livre corné, tasse, chargeur, panier de linge — au lieu du vase unique posé au centre
- pièces de taille normale, meublées et vivantes, jamais un volume vide avec un seul fauteuil

REFUSÉS, même en photo réelle : villa d'architecte, piscine, penthouse, loft, maison de vacances, hôtel, showroom, escalier suspendu, double hauteur. Si la photo ressemble à une couverture d'AD, elle ne sert pas : cherche plus bas de gamme et plus habité.

Où chercher : Houzz (projets de particuliers), Pinterest « petit appartement » et « home tour », photos d'annonces immobilières meublées, comptes de rénovation d'appartement, Côté Maison « visite privée » plutôt que les pages villa. Le critère ne change pas : PHOTO RÉELLE, jamais une image générée.

Test à écrire pour chaque décor dans RECHERCHE-DECORS.md : « une famille française au salaire médian vit-elle ici ? » Si la réponse est non, le décor saute.

MULTI-EXEMPLAIRES
DEUX EXEMPLAIRES PAR DÉCOR — règle générale de Raji du 2026-09-13. Chaque image de décor montre EXACTEMENT DEUX barres, implantées selon l'usage réel : deux barres horizontales alignées sur une façade, deux verticales de part et d'autre d'une porte d'entrée ou d'un portail, deux qui rythment un mur de terrasse. Jamais une seule.

Les deux exemplaires sont strictement identiques au verrou produit, de MÊME LONGUEUR, à la même hauteur, dans le même axe, avec un espacement crédible pour le mur. La scène se lit comme un aménagement réel, pas comme un catalogue.

Seules exceptions : la cover fond blanc et les deux slides techniques montrent un exemplaire unique.

FINITION VERROUILLÉE
NOIR MAT — corps en aluminium noir mat, diffuseur blanc sur la face avant, lumière blanc chaud. C'est la seule finition proposée par le fournisseur. Aucun autre coloris sur aucune image.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/linea-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, vu de trois quarts, sans texte, sans mur, sans décor, sans ombre lourde
- 02 à 08 : les 7 décors extérieurs issus de ta recherche, nommés NN-<lieu>-noir.png, sans texte
- 09-dimensions-longueurs.png : planche comparative des cinq longueurs, 55, 80, 100, 120 et 145 cm, sur fond studio clair
- 10-dimensions-section.png : gros plan coté de la section, 3,7 cm de haut et 2,6 cm de profondeur

Total : exactement 10 fichiers. Toujours 10, jamais moins.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : barre rectangulaire fine et plate, plaquée contre le mur, section 3,7 × 2,6 cm, corps noir mat, bande diffusante blanche en façade, lumière qui sort vers le haut et vers le bas en deux voiles sur le mur. Jamais un néon rond, jamais un ruban souple, jamais une barre épaisse.
- Coloris autorisé : noir mat — et aucun autre.
- Cotes sourcées, les seules affichables : longueurs 55, 80, 100, 120 et 145 cm ; section 3,7 cm et 2,6 cm. Aucune autre valeur. Ne PAS afficher de puissance en watts : la correspondance entre puissance et longueur n'est pas publiée par le fournisseur.
- Ne pas écrire « IP65 » dans une image : l'indice est annoncé par le fournisseur, pas vérifié.
- INTERDICTION DU SYMBOLE Ø.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les décors. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : les photos fournisseur portent du texte gravé — « 55cm-145cm », « 145cm », « Outdoor », « Indoor », « 3.7cm 1.45inch », « 2.6cm 1.02inch ». Rien de tout cela ne réapparaît dans un rendu, sauf les cotes légitimes sur les deux slides techniques, écrites en français.

ÉTAPE 5 — TRACE ET CONTRÔLE
- Écris les prompts exacts utilisés dans PROMPTS.md, un bloc par image.
- Contrôle final : exactement dix PNG, mêmes dimensions, hashes uniques (`md5 -q *.png | sort | uniq -d` ne doit rien renvoyer), ouverture visuelle de chaque fichier, vérification que chaque décor montre bien DEUX barres de même longueur, et contrôle strict du texte des deux slides techniques.
