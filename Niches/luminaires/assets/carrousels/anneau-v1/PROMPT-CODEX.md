# Brief Codex — carrousel anneau v1

> Produit AliExpress `1005009774686158`. Fiche Shopify : « Anneau — Plafonnier LED rond, trois diamètres ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour anneau, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005009774686158/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005009774686158/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005009774686158/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA, et le rendu s'en ressent.

Cherche la PIÈCE, pas le produit. Ce produit se pose dans : chambre, couloir, salon, cuisine — plafonnier vu en plafond bas. Tape ces pièces en français et en anglais, au niveau de gamme visé — par exemple « chambre luxueuse plafond bas », « luxury bedroom ceiling interior ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte tout résultat venant d'une fiche produit, d'une place de marché ou d'un site de luminaires, même s'il est beau.

Retiens des photographies d'intérieurs RÉELS, réellement construits et photographiés. Pour chacune, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type, température et SOURCE de la lumière ; heure de la journée ; emplacement où le produit viendrait naturellement se poser.

Sélectionne 6 décors distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/anneau-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo d'intérieur réelle retenue. Sans ces URLs, le reste ne compte pas.

À la génération, le décor réel est la BASE : tu y intègres le produit verrouillé sur les photos fournisseur. Tu n'inventes pas la pièce, tu l'occupes. Architecture, matières, lumière et ses sources restent celles de la photo de départ.

MULTI-EXEMPLAIRES
NON — tranché par Raji le 2026-09-13. UN SEUL plafonnier par image, sur les 10 images sans exception. Jamais deux dans la même scène, même en couloir ou en grande pièce.

FINITION VERROUILLÉE
BOIS BRUN (noyer) — l'anneau extérieur est en bois brun, l'anneau intérieur est un diffuseur blanc. C'est la finition des photos fournisseur 01, 05 et 06. Elle tient sur les 10 images, cover et slides de cotes comprises.
IGNORE LES PHOTOS FOURNISSEUR 02 ET 03 (version blanche) ET 04 (version noire) pour le coloris : ces finitions ne sont pas retenues. La 05 sert aux réglages et aux cotes, la 06 à la texture du bois.

PIÈGE À CONNAÎTRE
Les photos fournisseur portent un filigrane gravé « CASSI Lighting Store ». Il ne doit apparaître sur aucun rendu : aucun texte, aucun logo, aucune marque dans les images générées.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/anneau-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 07 : les 6 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 08-dimensions-40.png : packshot coté 40 cm × H 14 cm
- 09-dimensions-50.png : packshot coté 50 cm × H 14 cm
- 10-dimensions-60.png : packshot coté 60 cm × H 14 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : plafonnier rond peu épais, couronne extérieure en bois ou en métal coloré, disque lumineux central en retrait. Jamais redessinée, jamais reproportionnée.
- Coloris autorisés : noir, noyer, blanc, gris — et aucun autre
- Cotes sourcées, les seules affichables : 40 / 50 / 60 cm, hauteur 14 cm. Aluminium et bois. Deux sources. 90-260 V.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : Les photos fournisseur portent le filigrane « CASSI Lighting Store ». Il ne doit survivre sur aucun rendu.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/anneau-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
