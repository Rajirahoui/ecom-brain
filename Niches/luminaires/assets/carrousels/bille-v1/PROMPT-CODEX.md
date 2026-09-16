# Brief Codex — carrousel bille v1

> Produit AliExpress `1005006977136178`. Fiche Shopify : « Bille — Veilleuse USB tactile à variation ».

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 10 images pour bille, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/ae-1005006977136178/source-fournisseur.md (specs, variantes, URL source)
- Niches/luminaires/refs/ae-1005006977136178/fiche.json et texte-images.json (cotes gravées dans les images)
- Niches/luminaires/assets/products/ae-1005006977136178/ (6 photos fournisseur : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md (le format de sortie attendu)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
Commence par regarder, sur Google Images et Google tout court, les meilleurs décors existants pour ce type exact de luminaire : tape les requêtes du produit en français et en anglais, ouvre les intérieurs qui reviennent chez les marques et les magazines haut de gamme, et repère ce qui fait qu'ils fonctionnent. Inspire-t'en pour construire tes scènes — sans jamais recopier une photo précise.

Cherche ensuite les intérieurs français et européens qui fonctionnent réellement avec ce produit en 2026. Sources à privilégier : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Houzz France, Ideat, rapports de tendance 2026 des éditeurs et de Maison&Objet.

Pièce visée : table de chevet, bureau, étagère, chambre d'enfant — objet posé, à hauteur de main.

Pour chaque style retenu, relève des éléments concrets et vérifiables, pas des adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ; type et température de lumière ; heure de la journée ; implantation typique du luminaire dans cette pièce ; pourquoi ce décor met en valeur ce produit.

Sélectionne 8 styles distincts, tous crédibles dans un logement français. Écris la recherche dans Niches/luminaires/assets/carrousels/bille-v1/RECHERCHE-DECORS.md avec les URLs consultées pour chaque style. Sans ce fichier, le reste ne compte pas.

MULTI-EXEMPLAIRES
NON. Chaque décor montre UNE SEULE veilleuse. Ne mets jamais deux ou trois exemplaires dans la même scène.

Quand plusieurs exemplaires sont demandés : ils sont strictement identiques au verrou produit, correctement espacés et alignés selon l'usage réel de la pièce, à une échelle crédible. Un décor qui montre deux ou trois pièces se lit comme un aménagement, pas comme un catalogue.

ÉTAPE 3 — GÉNÉRER 10 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste. Génération en image-to-image, les photos fournisseur attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/bille-v1/ :
- 01-cover-fond-blanc.png : le produit seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 09 : les 8 décors issus de ta recherche, nommés NN-<style>-<coloris>.png, sans texte
- 10-dimensions.png : packshot coté, seule cote affichable 8,5 cm

Total : exactement 10 fichiers.

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Géométrie du produit, identique aux photos fournisseur : petite veilleuse à dôme laiteux posée sur une embase claire, allumage tactile sur le dessus. Jamais redessinée, jamais reproportionnée.
- Coloris autorisés : uniquement les finitions visibles sur les photos fournisseur
- Cotes sourcées, les seules affichables : 8,5 cm. Alimentation USB 5 V, 0-5 W. Aucune autre cote n'est communiquée.
- INTERDICTION DU SYMBOLE Ø. N'écris jamais « Ø » sur une slide de dimensions ni ailleurs dans une image.
  Écris la mesure nue : « 30 cm », jamais « Ø 30 cm ». Cette règle vaut pour tous les diamètres.
- Toute valeur absente de cette liste n'existe pas : ne l'invente pas, ne l'affiche pas.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf celles de dimensions. Aucun logo, filigrane, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Pièges de ce produit : LES SIX PHOTOS FOURNISSEUR SONT POLLUÉES. Toutes montrent des mains, plusieurs montrent
  une personne (pull rose, mains manucurées) — le gate HALAL interdit toute femme dans le cadre. Cinq portent du
  texte anglais gravé : « Touch Design », « Ten levels of brightness adjustment », « soft light Does not hurt eyes »,
  et une infographie de modes lumineux. Rien de tout cela ne doit survivre : aucune main, aucune personne, aucun texte
  anglais, aucune infographie fournisseur. Tu ne gardes de ces photos QUE la géométrie de l'objet.
- La photo 03 annonce des autonomies « About 30h / 10h / 04h ». La variante vendue est « Plug-in (no battery) »,
  alimentée en USB 5 V. Ces autonomies ne s'appliquent pas au produit vendu : ne les affiche jamais.
- La fiche annonce « Flux lumineux : 2000-82000 », valeur aberrante. Ne l'affiche jamais.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/bille-v1/PROMPTS.md sur le modèle de celui d'atelier-27-v3 : livrables, verrou produit commun, direction des prompts, prompt final exact de chaque image, et le lien vers l'entrée correspondante de RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
