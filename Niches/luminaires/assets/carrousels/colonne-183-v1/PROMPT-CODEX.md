# Brief Codex — carrousel colonne-183 v1

> Produit AliExpress `1005009580354246`. Fiche Shopify : « Colonne 183 — Lampadaire LED à variation, 183 cm ».

> **REPRISE DU 2026-09-13.** Une première passe a produit `01-cover-fond-blanc.png` et quatre décors (02 à 05) avec l'ancienne méthode de recherche, celle qui partait du produit sur Google Images. Raji la refait. **Garde `01-cover-fond-blanc.png`, régénère les neuf autres** (02 à 09 en décors, 10 en dimensions) avec l'ÉTAPE 2 ci-dessous. `RECHERCHE-DECORS.md` est réécrit en entier, les anciens fichiers 02 à 05 sont écrasés.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour colonne-183, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005009580354246/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005009580354246/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005009580354246/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à partir d'IA, et le rendu s'en ressent.

Cherche la PIÈCE, pas le produit. Ce produit se pose dans : salon, coin canapé, coin lecture, bureau — le lampadaire éclaire le plafond, à côté d'une assise. Tape ces pièces en français et en anglais, au niveau de gamme visé — par exemple « salon luxueux travertin noyer », « luxury living room interior ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte tout résultat venant d'une fiche produit, d'une place de marché ou d'un site de luminaires, même s'il est beau.

Retiens des photographies d'intérieurs RÉELS, réellement construits et photographiés. Pour chacune, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type, température et SOURCE de la lumière ; heure de la journée ; emplacement où le produit viendrait naturellement se poser.

Sélectionne 8 décors distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/colonne-183-v1/RECHERCHE-DECORS.md avec, pour chaque décor, l'URL de la photo d'intérieur réelle retenue. Sans ces URLs, le reste ne compte pas.

À la génération, le décor réel est la BASE : tu y intègres le produit verrouillé sur les photos fournisseur. Tu n'inventes pas la pièce, tu l'occupes. Architecture, matières, lumière et ses sources restent celles de la photo de départ.

MULTI-EXEMPLAIRES
NON. Chaque décor montre UN SEUL lampadaire. Ne mets jamais deux exemplaires dans la même scène.

Quand plusieurs exemplaires sont demandés : ils sont strictement identiques au verrou produit, correctement espacés et alignés selon l'usage réel de la pièce, à une échelle crédible. Un décor qui montre deux ou trois pièces se lit comme un aménagement, pas comme un catalogue.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/colonne-183-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 10-dimensions.png : packshot coté, cotes 183 cm, tête 25 cm, tige 3,5 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : lampadaire NOIR sur base ronde plate et fine, tige
  droite, terminée par un COL DE CYGNE portant une tête plate OVALE orientable qui éclaire vers le haut.
  Jamais redessinée, jamais reproportionnée. La télécommande n'apparaît sur aucune image.
- Coloris autorisés : noir — et aucun autre
- Cotes sourcées, les seules affichables : hauteur totale 183 cm, base 25 cm, tige 3,5 cm, poids 5,2 kg.
  Réglages sourcés, affichables sur la slide de cotes uniquement si utile : rotation 350°, inclinaison 180°,
  températures 2700 K / 4000 K / 5500 K / 6500 K, variation continue de 5 à 100 %.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : LES PHOTOS FOURNISSEUR SONT TRÈS POLLUÉES. La 05 montre un homme de face, une femme
  adulte, un enfant et un couple au lit ; la 01 une main tenant la télécommande. Le gate HALAL interdit tout
  visage d'homme visible et toute femme : aucune personne, aucune main, aucune silhouette dans les rendus.
- Texte allemand gravé sur cinq photos : « Stehlampe Wohnzimmer », « LED Deckenfluter mit Fernbedienung »,
  « Überall Direkt », « Stufenlose Dimmung », « Einstellbare Helligkeit », « Tageslichtweiß 6500K ».
  Aucun de ces textes ne doit survivre. Tu ne gardes de ces photos QUE la géométrie du lampadaire.
- Une seule finition : NOIR. Une seule puissance : 32 W.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/colonne-183-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
