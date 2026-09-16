# Brief Codex — carrousel liseuse-30 v1

> Produit AliExpress `1005008174845403`. Fiche Shopify : « Liseuse 30 — Applique murale LED avec spot de lecture ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour liseuse-30, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005008174845403/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005008174845403/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005008174845403/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
Commence par regarder, sur Google Images et Google tout court, les meilleurs décors existants pour ce type exact de luminaire : tape les requêtes du produit en français et en anglais, ouvre les intérieurs qui reviennent chez les marques et les magazines haut de gamme, et repère ce qui fait qu'ils fonctionnent. Inspire-t'en pour construire tes scènes — sans jamais recopier une photo précise.

Cherche ensuite les intérieurs français et européens qui fonctionnent réellement avec ce produit en 2026. Sources à privilégier : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Houzz France, Ideat, rapports de tendance 2026 des éditeurs et de Maison&Objet.

Pièce visée : tête de lit, couloir, coin lecture — l'applique se lit à hauteur d'épaule.

Pour chaque style retenu, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type et température de lumière ; heure de la journée ; implantation typique du luminaire dans cette pièce ; pourquoi ce décor met en valeur ce produit.

Sélectionne 8 styles distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/liseuse-30-v1/RECHERCHE-DECORS.md avec les URLs consultées pour chaque style. Sans ce fichier, le reste ne compte pas.

MULTI-EXEMPLAIRES
MIXTE, réparti ainsi sur les 8 décors :
- 4 décors montrent DEUX appliques, une de chaque côté d'une tête de lit, à la même hauteur et symétriques.
  C'est l'usage réel du produit et le fournisseur vend des lots de 2 (références WD256-...-2PCS).
- 4 décors montrent UNE SEULE applique : couloir, coin lecture, mur nu, escalier.
- La cover 01 et la slide de cotes 10 montrent toujours UN SEUL exemplaire.

Quand plusieurs exemplaires sont demandés : ils sont strictement identiques au verrou produit, correctement espacés et alignés selon l'usage réel de la pièce, à une échelle crédible. Un décor qui montre deux ou trois pièces se lit comme un aménagement, pas comme un catalogue.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/liseuse-30-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 10-dimensions.png : packshot coté, cotes 30 cm, 4 cm, 10 cm et 12 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- MODÈLE UNIQUE, VERROU ABSOLU. Un seul modèle sur les 10 images, celui des photos fournisseur 01, 04, 05 et
  de l'exemplaire de droite de la 06 : platine murale RONDE portant un BRAS COURT ORIENTABLE qui projette un
  faisceau vers le bas, et, suspendu à un câble fin partant de cette même platine, un spot CYLINDRIQUE CANNELÉ
  terminé par un embout diffusant blanc. Deux sources lumineuses.
- IGNORE les photos fournisseur 02 et 03 : elles montrent d'autres modèles (platine plate sans bras, spot lisse
  plus long ; col cintré noir). Ces modèles ne doivent apparaître sur aucune image.
- Géométrie jamais redessinée, jamais reproportionnée.
- FINITION UNIQUE : DORÉ (laiton brossé), sur les 10 images sans exception — cover, décors et slide de cotes.
  Le fournisseur vend aussi noir et noir-et-doré : ces finitions ne doivent apparaître sur AUCUNE image.
- Cotes sourcées, les seules affichables : Barre 30 cm, spot 4 cm, déports 10 cm et 12 cm. Fer. 90-260 V.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : la photo fournisseur 01 porte une affiche « Don't and Marc's (RED) auction » en arrière-plan
  et la 04 un tableau signé. Aucune œuvre, affiche ou signature d'un tiers ne doit apparaître dans un rendu.
- Le spot pendu est ORIENTABLE : la platine ronde porte un petit bras qui pivote, visible sur les photos 01, 04 et 06.
  Conserve ce bras, il fait partie de la géométrie du produit.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/liseuse-30-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
