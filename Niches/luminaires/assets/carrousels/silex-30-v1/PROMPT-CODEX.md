# Brief Codex — carrousel silex-30 v1

> Produit AliExpress `1005010439287773`. Fiche Shopify : « Silex 30 — Applique murale en pierre et noyer, 30 cm ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour silex-30, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005010439287773/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005010439287773/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005010439287773/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA, et le rendu s'en ressent.

Cherche la PIÈCE, pas le produit. Ce produit se pose dans : entrée, couloir, salon, tête de lit — applique décorative sur mur nu. Tape ces pièces en français et en anglais, au niveau de gamme visé — par exemple « entrée haussmannienne mur nu pierre », « luxury hallway interior wall light ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte tout résultat venant d'une fiche produit, d'une place de marché ou d'un site de luminaires, même s'il est beau.

Retiens des photographies d'intérieurs RÉELS, réellement construits et photographiés. Pour chacune, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type, température et SOURCE de la lumière ; heure de la journée ; emplacement où le produit viendrait naturellement se poser.

Sélectionne 8 décors distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/silex-30-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo d'intérieur réelle retenue. Sans ces URLs, le reste ne compte pas.

À la génération, le décor réel est la BASE : tu y intègres le produit verrouillé sur les photos fournisseur. Tu n'inventes pas la pièce, tu l'occupes. Architecture, matières, lumière et ses sources restent celles de la photo de départ.

MULTI-EXEMPLAIRES
OUI, SUR TOUS LES DÉCORS — corrigé par Raji le 2026-09-13. Une applique seule sur un mur n'est pas crédible pour ce produit : il se pose en série. **Chacun des 8 décors montre 2 ou 3 appliques** implantées selon l'usage réel de la pièce — montée d'escalier, couloir, mur de salon, tête de lit en paire, entrée. Aucun décor lifestyle ne montre une applique isolée.

Seules deux images font exception, parce que ce sont des images produit et non des décors : `01-cover-fond-blanc.png` et `10-dimensions.png` montrent une applique unique.

Les exemplaires sont strictement identiques au verrou produit, correctement espacés et alignés, à une échelle crédible. Un décor qui montre deux ou trois pièces se lit comme un aménagement, pas comme un catalogue.

FINITION VERROUILLÉE
NOYER FONCÉ — le disque de bois est brun sombre, comme sur les photos fournisseur 01 et 02, posé sur le disque de travertin crème. Cette finition tient sur les 10 images, cover et slide de cotes comprises.
IGNORE LES PHOTOS FOURNISSEUR 03, 04 ET 05 pour la couleur du bois : elles montrent la finition chêne clair, qui n'est pas retenue. La 04 reste utile pour l'implantation en série, la 05 pour les cotes seulement — jamais pour le coloris.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/silex-30-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 10-dimensions.png : packshot coté, cotes 30 × 25 cm et déport mural 17 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : deux disques décalés qui se recouvrent, l'un en bois de noyer l'autre en pierre claire, avec une demi-sphère lumineuse au point de recouvrement. Jamais redessinée, jamais reproportionnée.
- Coloris autorisés : brun et jaune — et aucun autre
- Cotes sourcées, les seules affichables : 30 × 25 cm, déport mural 17 cm. Pierre et bois. 90-260 V.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : La fiche fournisseur annonce aussi « lampshade diameter d120cm », valeur manifestement erronée. Ne jamais l'afficher.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/silex-30-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
