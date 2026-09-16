# Brief Codex — Liseuse 30 : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005008174845403`. Fiche Shopify : `liseuse-30-applique-murale-led-spot-lecture`.
> Modèle à imiter : la fiche **Atelier 27** et la passe **Silex 30** livrée le 2026-09-14 — 4 photos de rendu, 3 photos d'installation.

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour « Le rendu chez vous », 3 pour « L'installation ».

ÉTAPE 1 — LIRE AVANT TOUT
- `raw/decors-reels/projection/` — 30 photos réelles déjà qualifiées (annonces meublées PAP). **Regarde-les avant de chercher du neuf.**
- `wiki/concepts/decors-reels-generation-images-produit.md` — sources qui marchent, décors rejetés et pourquoi
- `Niches/luminaires/assets/carrousels/liseuse-30-v1/RECHERCHE-DECORS.md` — **les 8 décors déjà publiés, interdits ici**
- `Niches/luminaires/assets/sections/silex-30-rendu-et-installation-v1/PROMPTS.md` — la passe de référence, pose murale
- `Niches/luminaires/assets/products/ae-1005008174845403/` — photos fournisseur, verrou produit
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

LE PRODUIT, VERROU ABSOLU
Liseuse 30, **un seul modèle** : platine murale RONDE portant un BRAS COURT ORIENTABLE qui éclaire vers le bas, et, suspendu à un câble fin partant de la même platine, un spot CYLINDRIQUE CANNELÉ terminé par un embout diffusant blanc. **Deux sources lumineuses.** Modèle des photos fournisseur 01, 04, 05 et de l'exemplaire de droite de la 06.
**Finition DORÉ (laiton brossé), sur les 7 images sans exception.** Le fournisseur vend aussi noir et noir-et-doré : ces finitions n'apparaissent nulle part.
Cotes sourcées : barre 30 cm, spot 4 cm, déports 10 et 12 cm.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION** : logement français ordinaire, T2/T3 ou maison de lotissement. Plinthes, interrupteurs, prises, radiateur, fenêtre standard, mobilier de grande surface sans marque, un objet du quotidien laissé en place.

Commence par `raw/decors-reels/projection/`. Complète par des recherches neuves (annonces immobilières meublées, Houzz projets de particuliers). **Télécharge chaque nouvelle photo réelle** dans `raw/decors-reels/projection/`, nommée `liseuse-30--<slug>.jpg`.

**Aucun des 8 décors du carrousel ne revient** : ni le parisien noyer et travertin, ni le brutalisme doux, ni l'art déco, ni le néo-folklore, ni le couloir minéral, ni le coin lecture seventies, ni le mur nu Nordic, ni l'escalier Saint-Germain.

Quatre scènes, dans l'usage réel du produit :
1. **deux appliques** en têtes de lit, une de chaque côté, même hauteur, symétriques — chambre ordinaire
2. **deux appliques** en têtes de lit d'une autre chambre, plus petite, lit simple ou chambre d'ado
3. **une applique** au-dessus d'un fauteuil de lecture, dans un salon courant
4. **une applique** dans un couloir ou une entrée, au-dessus d'une console

Fichiers : `rendu-01-<scene>.png` … `rendu-04-<scene>.png`, **1254 × 1254 px**.

## B — « L'installation », 3 images

Pose **murale**, transposition exacte de la passe Silex 30.

1. `inst-01-coupez-le-courant.png` — tableau électrique résidentiel français, disjoncteur du circuit éclairage clairement abaissé sur `0`, coffret blanc sur mur clair, lumière diffuse.
2. `inst-02-fixez-et-raccordez.png` — pose murale hors tension : platine ronde dorée vissée à plat au mur, conducteurs réunis dans des connecteurs **entièrement isolés, aucun cuivre apparent**, corps de la Liseuse 30 approché, éteint. Aucun outil flottant.
3. `inst-03-reposez-et-verifiez.png` — résultat : l'applique montée droite, allumée, **les deux sources visibles** — le bras orientable et le spot suspendu. Aucun outil, aucun niveau à bulle.

**1254 × 1254 px**, même traitement photographique que les quatre autres.

CONTRAINTES NON NÉGOCIABLES
- Géométrie et finition identiques aux photos fournisseur. Doré uniquement, modèle unique, deux sources.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, réduction, compte à rebours. Les filigranes d'annonces se retirent au compositing.
- Aucune valeur chiffrée inventée.
- Le raccordement montré est **illustratif** : la notice du fabricant et une intervention hors tension par une personne qualifiée font foi.
- Lumière avec source visible et cohérente.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` : par scène, URL de l'article, URL de la photo réelle, indices de vraie vie, objet quotidien conservé, réponse à « une famille française au salaire médian vit-elle ici ? ».
- `PROMPTS.md` : les 7 prompts exacts.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md` : sources nouvelles utiles, sources décevantes, décors rejetés avec motif, ligne du produit.

CONTRÔLE FINAL
7 PNG en 1254 × 1254, hashes uniques, ouverture visuelle de chacun, vérification de la finition dorée, du modèle unique à deux sources, du compte d'appliques par scène, et de l'absence de main et de texte.
