# Brief Codex — carrousel Atelier 27 v3

> Prompt envoyé à Codex le 2026-09-10. Produit : abat-jour Temu `601100366703821`.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire une galerie produit de 9 images pour l'abat-jour Atelier 27, avec des décors qui reposent sur de vraies références de décoration d'intérieur, pas sur des ambiances inventées au fil du prompt.

ÉTAPE 1 — LIRE AVANT TOUT
- Niches/luminaires/produits/temu-601100366703821/fiche.md (specs sourcées, FAQ, inconnues)
- Niches/luminaires/produits/products.data.mjs (entrée dir: 'temu-601100366703821' : coloris exacts, badges, contenu du colis)
- Niches/luminaires/assets/products/temu-601100366703821/ (8 photos fournisseur réelles : elles verrouillent le produit)
- Niches/luminaires/assets/carrousels/atelier-27-v1/PROMPTS.md
- Niches/luminaires/assets/carrousels/atelier-27-decors-v2/PROMPTS.md (ne pas refaire ces décors : la v3 doit proposer autre chose)
- 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md
- 00_CERVEAU_MERE/04_Conformité HALAL.md

ÉTAPE 2 — RECHERCHE DÉCORS (c'est le cœur de la tâche, ne la survole pas)
Cherche sur le web les intérieurs français et européens qui fonctionnent réellement avec une suspension métal colorée de petit diamètre en 2026. Sources à privilégier : AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Houzz France, Ideat, et les rapports de tendance déco 2026 des éditeurs et des salons (Maison&Objet).

Pour chaque style retenu, relève des éléments concrets et vérifiables, pas des adjectifs :
- matériaux exacts des murs, sols, plans de travail et mobilier ;
- palette de couleurs précise ;
- type et température de lumière, heure de la journée ;
- hauteur et implantation typiques d'une suspension dans cette pièce ;
- pourquoi ce décor met en valeur un coloris précis de l'Atelier 27.

Sélectionne 7 styles distincts, tous crédibles dans un logement français, et tous différents de ceux déjà faits en v1 et v2 (Japandi, villa méditerranéenne, penthouse brutaliste, parisien sombre, salon organique, cuisine minérale, chambre quiet luxury).

Écris cette recherche dans Niches/luminaires/assets/carrousels/atelier-27-v3/RECHERCHE-DECORS.md avec, pour chaque style, les URLs sources consultées. Sans ce fichier, le reste ne compte pas.

ÉTAPE 3 — GÉNÉRER 9 IMAGES
Format carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste.
Génération en image-to-image : les photos fournisseur du dossier assets/products sont attachées comme verrou produit sur chaque image.

Sortie dans Niches/luminaires/assets/carrousels/atelier-27-v3/ :
- 01-cover-fond-blanc.png : packshot de l'abat-jour seul sur fond blanc pur, sans texte, sans meuble, sans décor, sans ombre lourde
- 02 à 08 : les 7 décors issus de ta recherche, un fichier par style, nommés NN-<style>-<coloris>.png, sans texte
- 09-dimensions.png : packshot coté, avec la seule mesure sourcée : Ø 27 cm

ÉTAPE 4 — CONTRAINTES NON NÉGOCIABLES
- Le produit reste identique aux photos fournisseur : dôme métal évasé, bord relevé, trois ouvertures hautes. Jamais redessiné, jamais reproportionné.
- Coloris autorisés, et aucun autre : jaune, gris, rose, kaki, noir et blanc, tout noir, blanc, bleu, vert.
- Échelle crédible pour un Ø 27 cm dans chaque scène.
- Seule mesure affichable : Ø 27 cm. La hauteur, le poids et l'épaisseur ne sont pas connus du fournisseur : ne les invente pas, ne les affiche pas.
- Le produit vendu est l'abat-jour seul. Câble, rosace, douille E27 et ampoule ne servent qu'à la mise en situation.
- Aucune personne dans le cadre. Aucun visage d'homme visible, aucune femme.
- Aucun texte sur les slides sauf 09-dimensions.png. Aucun logo, watermark, nom de marque, avis, note, prix, réduction, compte à rebours ou mention d'urgence.
- Ne reproduis pas une photo d'intérieur existante : recombine les codes relevés en recherche pour créer une scène originale.

ÉTAPE 5 — LIVRER
Écris Niches/luminaires/assets/carrousels/atelier-27-v3/PROMPTS.md sur le modèle des PROMPTS.md existants : liste des livrables, verrou produit commun, direction des prompts, et le prompt final exact de chaque image. Ajoute pour chaque décor le lien vers son entrée dans RECHERCHE-DECORS.md.

Ne touche à aucun autre dossier. Ne branche rien sur Shopify. Tout reste en brouillon.
