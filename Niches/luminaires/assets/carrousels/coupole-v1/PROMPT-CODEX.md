# Brief Codex — carrousel coupole v1

> Produit AliExpress `1005009819402347`. Fiche Shopify : « Coupole — Lampe à poser en verre nervuré et laiton ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour coupole, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005009819402347/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005009819402347/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005009819402347/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
Commence par regarder, sur Google Images et Google tout court, les meilleurs décors existants pour ce type exact de luminaire : tape les requêtes du produit en français et en anglais, ouvre les intérieurs qui reviennent chez les marques et les magazines haut de gamme, et repère ce qui fait qu'ils fonctionnent. Inspire-t'en pour construire tes scènes — sans jamais recopier une photo précise.

Cherche ensuite les intérieurs français et européens qui fonctionnent réellement avec ce produit en 2026. Sources à privilégier : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Houzz France, Ideat, rapports de tendance 2026 des éditeurs et de Maison&Objet.

Pièce visée : console, bibliothèque, bureau, chevet — lampe posée dans un intérieur chaleureux.

Pour chaque style retenu, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type et température de lumière ; heure de la journée ; implantation typique du luminaire dans cette pièce ; pourquoi ce décor met en valeur ce produit.

Sélectionne 8 styles distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/coupole-v1/RECHERCHE-DECORS.md avec les URLs consultées pour chaque style. Sans ce fichier, le reste ne compte pas.

MULTI-EXEMPLAIRES
NON. Chaque décor montre UNE SEULE lampe. Ne mets jamais deux ou trois exemplaires dans la même scène.

Quand plusieurs exemplaires sont demandés : ils sont strictement identiques au verrou produit, correctement espacés et alignés selon l'usage réel de la pièce, à une échelle crédible. Un décor qui montre deux ou trois pièces se lit comme un aménagement, pas comme un catalogue.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/coupole-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 10-dimensions.png : packshot coté, cotes 30 cm (abat-jour), hauteur totale 40 cm, base 17,5 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- MODÈLE UNIQUE, VERROU ABSOLU : la VARIANTE A, celle des photos fournisseur 01, 02, 04 et 06 — base ronde
  en laiton, tige noyer, abat-jour en VERRE NERVURÉ blanc en coupole aplatie, chaînette de tirage en laiton.
- IGNORE les photos fournisseur 03 et 05 : elles montrent les variantes B 1 et B 2, un tout autre produit
  (pied cylindre en bois plein, abat-jour tambour en tissu plissé, interrupteur au fil). Ces lampes ne
  doivent apparaître sur AUCUNE image.
- Géométrie jamais redessinée, jamais reproportionnée.
- Coloris autorisés : uniquement les finitions visibles sur les photos fournisseur
- Cotes sourcées, les seules affichables : abat-jour 30 cm (305 mm), hauteur totale 40 cm (406 mm),
  base 17,5 cm (175 mm). Relevées sur description/01.jpg et confirmées par la vignette de la variante A.
  Les cotes 35 × 55 cm et 40 × 60 cm appartiennent aux variantes B : ne les affiche jamais.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : la photo fournisseur 02 montre une main tirant la chaînette et un livre titré
  « MY HEART IS WITH YOU » ; la 04 montre une photographie encadrée d'un tiers. Aucune main, aucune personne,
  aucun titre d'ouvrage ni œuvre d'un tiers ne doit apparaître dans un rendu.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/coupole-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
