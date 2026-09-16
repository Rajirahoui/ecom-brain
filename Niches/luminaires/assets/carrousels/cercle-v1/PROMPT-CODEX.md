# Brief Codex — carrousel cercle v1

> Produit AliExpress `1005007456795468`. Fiche Shopify : « Cercle — Plafonnier LED rond, 20 ou 30 cm ».

> **REPRISE DU 2026-09-13.** La première passe a recyclé les décors de Silex 30 — escalier travertin, couloir cannelé, chambre duplex, salon haussmannien — simplement rebaptisés. Raji l'a refusé. **Garde `01-cover-fond-blanc.png`, `09-dimensions-20.png` et `10-dimensions-30.png`, refais entièrement les 7 décors (02 à 08)** avec une recherche NEUVE. `RECHERCHE-DECORS.md` est réécrit en entier. Avant de générer, ouvre les `RECHERCHE-DECORS.md` des autres produits du dossier `Niches/luminaires/assets/carrousels/` et vérifie qu'aucun lieu ne se répète : un lieu en commun, tu le remplaces.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour cercle, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005007456795468/fiche.md (specs, variantes, pièges)
- Niches/luminaires/assets/products/ae-1005007456795468/ (12 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/silex-30-v1/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md, en particulier le § 13
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA, et le rendu s'en ressent.

Cherche la PIÈCE, pas le produit. Ce produit se pose dans : chambre, couloir, entrée, bureau, petit salon, dressing — plafonnier plat vu en plafond bas. Tape ces pièces en français et en anglais, au niveau de gamme visé — par exemple « chambre luxueuse plafond bas », « luxury hallway ceiling interior », « dressing haut de gamme ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte tout résultat venant d'une fiche produit, d'une place de marché ou d'un site de luminaires, même s'il est beau.

Retiens des photographies d'intérieurs RÉELS, réellement construits et photographiés. Pour chacune, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type, température et SOURCE de la lumière ; heure de la journée ; emplacement où le produit viendrait naturellement se poser au plafond.

Sélectionne 7 décors distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/cercle-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo d'intérieur réelle retenue. Sans ces URLs, le reste ne compte pas.

À la génération, le décor réel est la BASE : tu y intègres le produit verrouillé sur les photos fournisseur. Tu n'inventes pas la pièce, tu l'occupes. Architecture, matières, lumière et ses sources restent celles de la photo de départ.

MULTI-EXEMPLAIRES
NON — tranché par Raji le 2026-09-13. UN SEUL plafonnier par image, sur les 10 images sans exception. Jamais deux dans la même scène, même en couloir ou en grande pièce.

FINITION VERROUILLÉE
BLANC — le contour du plafonnier est blanc, le disque diffusant est blanc. C'est la finition des photos fournisseur 03, 05, 07 et 12. Elle tient sur les 10 images, cover et slides de cotes comprises.
IGNORE LES FINITIONS NOIRE (01, 02, 04, 06, 08, 10) ET DORÉE (09, 11) pour le coloris : elles ne sont pas retenues. Ces photos restent utiles pour la géométrie et les cotes, jamais pour la couleur du contour.
Conséquence à soigner : sur un plafond blanc, un plafonnier blanc éteint disparaît. Dans chaque décor, le plafonnier est ALLUMÉ, la couronne lumineuse nettement visible, et le cadrage le détache par un léger contraste de plafond ou une ombre douce. Une image où on ne distingue pas le produit est refusée.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/cercle-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, vu de trois quarts, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 08 : les 7 décors issus de ta recherche, nommés NN-<style>-blanc.png, sans texte
- 09-dimensions-20.png : packshot coté, 20 cm de large, 4,5 cm d'épaisseur
- 10-dimensions-30.png : packshot coté, 30 cm de large, 4,5 cm d'épaisseur

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : disque plat monté en surface au plafond, 4,5 cm d'épaisseur seulement, grand diffuseur circulaire blanc, fin cerceau périphérique blanc d'où sort la lumière. Jamais une suspension, jamais une tige, jamais un dôme bombé.
- Coloris autorisé : blanc — et aucun autre.
- Cotes sourcées, les seules affichables : 20 cm et 30 cm de large, 4,5 cm d'épaisseur, 36 W. Aucune autre valeur.
- INTERDICTION DU SYMBOLE Ø. Sur les slides de dimensions, écris la mesure nue : « 20 cm », jamais « Ø 20 cm ».
- Pas de télécommande : le titre fournisseur en annonce une, toutes les variantes sont « sans télécommande ». Elle n'apparaît sur aucune image.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Piège de ce produit : les photos fournisseur portent du texte anglais gravé — « Simple Life », « White-Round », « Size: 20*4.5cm », « Power: 36W », « Space: 5-10 square meters ». Rien de tout cela ne doit réapparaître dans un rendu.

ÉTAPE 5 — TRACE ET CONTRÔLE
- Écris les prompts exacts utilisés dans PROMPTS.md, un bloc par image.
- Contrôle final : exactement dix PNG, mêmes dimensions, hashes uniques (`md5 -q *.png | sort | uniq -d` ne doit rien renvoyer), ouverture visuelle de chaque fichier, vérification que le plafonnier est visible et allumé dans chaque décor, et contrôle strict du texte des deux slides de cotes.
