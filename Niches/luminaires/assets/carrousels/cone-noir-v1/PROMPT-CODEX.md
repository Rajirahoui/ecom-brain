# Brief Codex — carrousel cone-noir v1

> Produit Temu `601100123984564`, lien fournisseur https://share.temu.com/6TXu63BLVqB. Fiche Shopify à venir : « Lampe de table conique sans fil, rechargeable ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images, avec des décors qui reposent sur de vraies photographies d'intérieurs, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/refs/temu-lampe-table-2/fiche.json et fiche.md (specs, variantes, prix)
- Niches/luminaires/refs/temu-lampe-table-2/galerie/ (13 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/silex-30-v1/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md — lis en entier « Dix images, toujours », « Le nombre d'exemplaires est une décision produit par produit » et « Des décors neufs à chaque produit »
- 00_CERVEAU_MERE/04_Conformité HALAL.md

LE PRODUIT
Lampe de table sans fil en forme de **cône élancé**, large en bas, effilé en haut, dont le sommet est **coupé en biais** : la face inclinée porte la LED et dirige la lumière vers le bas. Corps lisse d'une seule pièce, aucun interrupteur visible — l'allumage est tactile sur le haut. Charge par USB-C, batterie 1200 mAh, trois intensités.
Dimensions sourcées : **33 cm de haut, 5 cm de diamètre à la base**. C'est une lampe fine et haute, pas un objet massif.

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA.

Cherche la SCÈNE, pas le produit, et fais une recherche ENTIÈREMENT NEUVE. Ouvre les `RECHERCHE-DECORS.md` de tous les autres produits du dossier `Niches/luminaires/assets/carrousels/` — en particulier `champignon-rouge-v1`, l'autre lampe de table — et vérifie qu'aucun lieu ne se répète. Un lieu en commun, tu le remplaces.

Cette lampe est haute et fine : elle se pose là où sa verticale a de la place. Scènes visées : bout de comptoir de bar ou d'îlot, table de restaurant dressée le soir, console d'entrée, table de chevet haute, bureau, table de terrasse ou de balcon à la nuit tombée, guéridon près d'un fauteuil, table d'appoint d'hôtel. Tape ces scènes en français et en anglais, au niveau de gamme visé — « comptoir îlot cuisine pierre », « luxury bar counter styling evening », « console d'entrée noyer ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte tout résultat venant d'une fiche produit ou d'un site de luminaires.

Cadrage : la lampe fait 33 cm de haut pour 5 cm de large. Cadrages assez serrés, appareil proche de la hauteur du plateau, pour que la silhouette se lise en vignette mobile. Une pièce entière vue de loin rendrait le produit invisible : défaut éliminatoire.

Heure : majorité de décors en soirée ou de nuit, lampe allumée, halo chaud dirigé vers le bas sur le plateau. Un ou deux décors de jour montrent la finition laquée et le reflet.

Sélectionne 8 scènes distinctes, toutes crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/cone-noir-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo réelle retenue.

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
AU CAS PAR CAS, tranché par Raji le 2026-09-13 : **DEUX lampes** là où c'est naturel — paire de tables de chevet, longueur d'un comptoir de bar, grande table dressée — et **UNE seule** ailleurs — console, bureau, guéridon, terrasse, table d'appoint. Répartition visée : 3 décors à deux lampes, 5 décors à une lampe. Quand il y en a deux, elles sont strictement identiques, à la même échelle, à la même inclinaison, posées régulièrement.

La cover fond blanc et la slide de cotes montrent un exemplaire unique.

FINITION VERROUILLÉE
NOIR BRILLANT — corps laqué noir profond, reflets nets, comme la photo fournisseur `galerie/03.jpg`. La LED du biseau éclaire en blanc chaud. Cette finition tient sur les 10 images.
IGNORE POUR LE COLORIS toutes les autres photos : doré, blanc, café, orange, rouge et gris ne sont pas retenus. Elles restent utiles pour la géométrie, le détail du biseau et les cotes, jamais pour la couleur.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/cone-noir-v1/ :
- 01-cover-fond-blanc.png : la lampe seule sur fond blanc pur, allumée, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<scene>-noir.png, sans texte
- 10-dimensions.png : packshot coté, 33 cm de haut et 5 cm de base, avec le câble USB-C inclus

Total : exactement 10 fichiers. Toujours 10, jamais moins.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : cône plein et lisse, base circulaire plate de 5 cm, silhouette qui s'affine vers le haut, sommet **tranché en biais** avec la LED sur la face inclinée. Aucun abat-jour, aucun bras, aucun bouton visible, aucun fil branché — la lampe est SANS FIL.
- Échelle : 33 cm de haut pour 5 cm de base. Elle arrive à peu près à la hauteur d'une bouteille de vin posée à côté. Une lampe massive ou trapue est un défaut éliminatoire.
- Coloris autorisé : noir laqué brillant — et aucun autre.
- Cotes sourcées, les seules affichables : 33 cm de haut, 5 cm de base, batterie 1200 mAh, 12 h d'autonomie, charge 3 à 4 h. Aucune autre valeur.
- **Matière** : le fournisseur écrit « Métal » sur une ligne et « Plastique / ABS » sur une autre. Les visuels et la référence disent **ABS**. Aucune image ne doit suggérer un métal massif : pas de texture martelée, pas de brossage métallique. Un laqué lisse.
- INTERDICTION DU SYMBOLE Ø.
- Aucune personne dans le cadre, **aucune main** — les photos fournisseur 07 et 08 montrent une main qui touche la lampe, c'est interdit par le gate. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les décors. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Piège de ce produit : les photos fournisseur portent du texte anglais gravé — « Glossy black », « Charging port: TYPE-C », « Battery capacity: 1200 mA hours », « Lamp material: ABS », « dark golden color », « Frosted brown », « THREE-SPEED CONTROL », « 33cm/12.99in », « 5cm/1.97in ». Rien de tout cela ne réapparaît dans un rendu, sauf les cotes légitimes de la slide 10, écrites en français.

ÉTAPE 5 — TRACE ET CONTRÔLE
- Écris les prompts exacts utilisés dans PROMPTS.md, un bloc par image.
- Contrôle final : exactement dix PNG, mêmes dimensions, hashes uniques (`md5 -q *.png | sort | uniq -d` ne doit rien renvoyer), ouverture visuelle de chaque fichier, vérification de la silhouette et du biseau, de l'échelle, du compte de lampes par décor, de l'absence de main, et du texte de la slide de cotes.
