# Brief Codex — carrousel palet v1

> Produit AliExpress `1005008554761179`. Fiche Shopify : « Palet — Suspension disque LED, 30 ou 40 cm ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour palet, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005008554761179/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005008554761179/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005008554761179/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
Commence par regarder, sur Google Images et Google tout court, les meilleurs décors existants pour ce type exact de luminaire : tape les requêtes du produit en français et en anglais, ouvre les intérieurs qui reviennent chez les marques et les magazines haut de gamme, et repère ce qui fait qu'ils fonctionnent. Inspire-t'en pour construire tes scènes — sans jamais recopier une photo précise.

Cherche ensuite les intérieurs français et européens qui fonctionnent réellement avec ce produit en 2026. Sources à privilégier : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Houzz France, Ideat, rapports de tendance 2026 des éditeurs et de Maison&Objet.

Pièce visée : salle à manger, cuisine, bureau — la suspension se lit au-dessus d'une table ou d'un îlot.

Pour chaque style retenu, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type et température de lumière ; heure de la journée ; implantation typique du luminaire dans cette pièce ; pourquoi ce décor met en valeur ce produit.

Sélectionne 7 styles distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/palet-v1/RECHERCHE-DECORS.md avec les URLs consultées pour chaque style. Sans ce fichier, le reste ne compte pas.

MULTI-EXEMPLAIRES
NON. Chaque décor montre UNE SEULE suspension. Ne mets jamais deux ou trois exemplaires dans la même scène.

Quand plusieurs exemplaires sont demandés : ils sont strictement identiques au verrou produit, correctement espacés et alignés selon l'usage réel de la pièce, à une échelle crédible. Un décor qui montre deux ou trois pièces se lit comme un aménagement, pas comme un catalogue.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/palet-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 08 : les 7 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 09-dimensions-30.png : packshot coté de la version 30 cm, cotes 30 cm et H 9 cm
- 10-dimensions-40.png : packshot coté de la version 40 cm, cotes 40 cm et H 9 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : disque plat très fin suspendu à un câble, sphère au sommet du câble, face inférieure lumineuse continue. Jamais redessinée, jamais reproportionnée.
- Coloris autorisés : vert, rouge, beige — et aucun autre. La sphère au sommet du câble est ROUGE sur les trois finitions vendables.
  La photo fournisseur 06 montre un disque blanc à sphère chromée : cette finition n'existe dans aucune variante
  vendable, ne la reproduis jamais.
- Cotes sourcées, les seules affichables : 30 × H 9 cm et 40 × H 9 cm. Câble 140 cm. Métal.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : Aucun.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/palet-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
