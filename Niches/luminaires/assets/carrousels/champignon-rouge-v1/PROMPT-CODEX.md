# Brief Codex — carrousel champignon-rouge v1

> Produit Temu `601103831950069`, lien fournisseur https://share.temu.com/BPTUFVZOr7B. Fiche Shopify à venir : « Lampe de table champignon sans fil, rechargeable ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images, avec des décors qui reposent sur de vraies photographies d'intérieurs, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/refs/temu-lampe-table-1/fiche.json et fiche.md (specs, variantes, prix)
- Niches/luminaires/refs/temu-lampe-table-1/galerie/ (17 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/silex-30-v1/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md — lis en entier les sections « Dix images, toujours », « Le nombre d'exemplaires est une décision produit par produit » et « Des décors neufs à chaque produit »
- 00_CERVEAU_MERE/04_Conformité HALAL.md

LE PRODUIT
Petite lampe de table sans fil en forme de champignon : abat-jour en dôme lisse posé sur une tige fine et une base circulaire plate. Rechargeable par câble USB-C, allumage tactile par un bouton au sommet du dôme, lumière tricolore. Métal. Très petite : 15,5 cm de large, 15,9 cm de haut. Elle se pose et se déplace à la main.

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA.

Cherche la SCÈNE, pas le produit, et fais une recherche ENTIÈREMENT NEUVE : aucun lieu repris d'un autre carrousel du dossier Niches/luminaires/assets/carrousels/. Ouvre les RECHERCHE-DECORS.md existants pour vérifier qu'aucun décor ne se répète.

Cette lampe est petite et mobile : les décors sont des SURFACES vues de près, pas des pièces entières. Table de chevet, bureau, console d'entrée, étagère de bibliothèque, bout de comptoir de cuisine, table basse, table de repas dressée le soir, table de terrasse à la nuit tombée, coin lecture. Tape ces scènes en français et en anglais, au niveau de gamme visé — « table de chevet noyer lampe », « luxury bedside table styling », « console d'entrée travertin ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte tout résultat venant d'une fiche produit ou d'un site de luminaires.

Cadrage : la lampe fait 16 cm, elle doit rester lisible en vignette mobile. Donc cadrages serrés sur la surface, hauteur d'œil proche de la table, faible profondeur de champ. Une pièce entière vue de loin rendrait le produit invisible : c'est un défaut éliminatoire ici.

Heure : la majorité des décors est en fin de journée ou de nuit, lampe allumée, halo chaud visible sur la surface. Un ou deux décors de jour montrent la finition et le reflet du métal.

Sélectionne 8 scènes distinctes, toutes crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/champignon-rouge-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo réelle retenue.

À la génération, le décor réel est la BASE : tu y poses le produit verrouillé sur les photos fournisseur. Tu n'inventes pas la scène, tu l'occupes.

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
AU CAS PAR CAS, tranché par Raji le 2026-09-13 : **DEUX lampes** là où c'est naturel — paire de tables de chevet, longue table de repas, grande console — et **UNE seule** ailleurs — bureau, étagère, table basse, comptoir, terrasse. Répartition visée : 3 décors à deux lampes, 5 décors à une lampe. Quand il y en a deux, elles sont strictement identiques, à la même échelle, posées symétriquement.

La cover fond blanc et la slide de cotes montrent un exemplaire unique.

FINITION VERROUILLÉE
ROUGE LAQUÉ BRILLANT — dôme, tige et base rouge vif laqué, comme la photo fournisseur `galerie/07.jpg`. Intérieur du dôme blanc, lumière chaude. Cette finition tient sur les 10 images.
IGNORE POUR LE COLORIS toutes les autres photos fournisseur : doré, argent, blanc, noir, rose, bordeaux et gris ne sont pas retenus. Elles restent utiles pour la géométrie, le détail du bouton tactile et les cotes, jamais pour la couleur.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/champignon-rouge-v1/ :
- 01-cover-fond-blanc.png : la lampe seule sur fond blanc pur, allumée, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<scene>-rouge.png, sans texte
- 10-dimensions.png : packshot coté, 15,5 cm de large et 15,9 cm de haut, et le câble USB-C inclus

Total : exactement 10 fichiers. Toujours 10, jamais moins.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : dôme lisse sans arête, petit bouton rond au sommet, tige fine cylindrique, base circulaire plate et fine, aucune vis apparente, aucun fil qui pend — la lampe est SANS FIL.
- Échelle : 15,5 × 15,9 cm. La lampe est plus petite qu'un livre relié posé à côté. Une lampe de la taille d'un abat-jour de salon est un défaut éliminatoire.
- Coloris autorisé : rouge laqué brillant — et aucun autre.
- Cotes sourcées, les seules affichables : 15,5 cm de large, 15,9 cm de haut, base 10 cm. Aucune autre valeur, aucune puissance en watts, aucune autonomie en heures — le fournisseur ne les publie pas.
- INTERDICTION DU SYMBOLE Ø.
- Aucune personne dans le cadre, aucune main, aucun visage d'homme visible, aucune femme.
- Aucun texte sur les décors. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence. La marque fournisseur « Kexinlighting » n'apparaît nulle part.
- Piège de ce produit : les photos fournisseur portent des cotes gravées en anglais (« 15.5cm/6.1in », « 10cm/3.94in », « Câble USB Type-C Inclus avec la Lumière »). Rien de tout cela ne réapparaît dans un rendu, sauf les cotes légitimes de la slide 10, écrites en français.

ÉTAPE 5 — TRACE ET CONTRÔLE
- Écris les prompts exacts utilisés dans PROMPTS.md, un bloc par image.
- Contrôle final : exactement dix PNG, mêmes dimensions, hashes uniques (`md5 -q *.png | sort | uniq -d` ne doit rien renvoyer), ouverture visuelle de chaque fichier, vérification de l'échelle de la lampe dans chaque décor, du compte de lampes par décor, et du texte de la slide de cotes.
