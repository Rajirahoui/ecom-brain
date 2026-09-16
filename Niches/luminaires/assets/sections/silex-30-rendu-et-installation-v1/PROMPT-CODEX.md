# Brief Codex — Silex 30 : « Le rendu chez vous » + « L'installation »

> Produit AliExpress `1005010439287773`. Fiche Shopify : `silex-30-applique-murale-pierre-noyer`.
> Modèle de référence à imiter : la fiche **Atelier 27**, qui porte déjà les deux sections (4 photos de rendu, 3 photos d'installation).

Tu travailles dans le vault /Users/redle/Desktop/Ecom Brain (niche luminaires, marque Estrora, marché France).

OBJECTIF
Produire **7 images** : 4 pour la section « Le rendu chez vous » et 3 pour la section « L'installation ». Ces sections existent sur 7 fiches et manquent sur 9 — on les comble une fiche à la fois, celle-ci d'abord.

ÉTAPE 1 — LIRE AVANT TOUT
- `raw/decors-reels/` — la banque de photos réelles déjà téléchargées, `projection/` (30, annonces meublées PAP) et `vitrine/` (23)
- `wiki/concepts/decors-reels-generation-images-produit.md` — où chercher selon le régime, ce qui a déjà été rejeté et pourquoi
- `Niches/luminaires/assets/carrousels/silex-30-v1/RECHERCHE-DECORS.md` — **les 8 décors déjà publiés, à ne PAS réutiliser**
- `Niches/luminaires/assets/sections/atelier-27-installation-v1/PROMPTS.md` — le gabarit des trois étapes, à transposer
- `Niches/luminaires/assets/products/ae-1005010439287773/` — photos fournisseur, verrou produit
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md`
- `00_CERVEAU_MERE/04_Conformité HALAL.md`

LE PRODUIT, VERROU
Silex 30 : applique murale composée d'un disque de travertin crème et d'un disque de **bois de noyer FONCÉ** décalés, globe en verre opale au centre. Finition noyer foncé verrouillée sur les photos fournisseur 01 et 02 ; les photos 03, 04 et 05 montrent la version chêne clair, **non retenue**. Déport mural 17 cm, diamètre 30 cm.

## A — « Le rendu chez vous », 4 images

Régime **PROJECTION** : le client doit se reconnaître. Logement français ordinaire, T2/T3 ou maison de lotissement. Plinthes, interrupteurs, prises, radiateur, fenêtre standard, mobilier de grande surface sans marque, un objet du quotidien laissé en place.

**Commence par regarder `raw/decors-reels/projection/`** : 30 photos d'annonces PAP meublées y sont déjà qualifiées. Si deux d'entre elles conviennent à une applique murale, sers-t'en — c'est exactement ce pour quoi la banque existe. Complète avec des recherches neuves (annonces immobilières meublées, Houzz projets de particuliers, Pinterest « petit appartement »). Télécharge chaque nouvelle photo réelle dans `raw/decors-reels/projection/`, nommée `silex-30--<slug>.jpg`.

**Aucun des 8 décors du carrousel ne doit revenir** : ni la montée d'escalier en travertin, ni le couloir cannelé, ni la chambre en noyer, ni le couloir en pierre, ni la chambre sculpturale, ni le salon haussmannien, ni l'entrée voûtée, ni l'entrée bleu nuit. Le carrousel montre la pièce en beau ; cette section la montre chez le client.

Quatre scènes, deux appliques par scène (règle tranchée pour ce produit) :
1. montée d'escalier d'un immeuble ou d'une maison ordinaire
2. couloir de distribution avec portes de chambres
3. tête de lit d'une chambre banale, une applique de chaque côté
4. mur de salon ou d'entrée, au-dessus d'une console ou d'un buffet courant

Fichiers : `rendu-01-<scene>.png` à `rendu-04-<scene>.png`, **1254 × 1254 px**, carré.

## B — « L'installation », 3 images

Transposition exacte du gabarit Atelier 27, produit changé, **pose murale** et non au plafond.

1. `inst-01-coupez-le-courant.png` — tableau électrique résidentiel français moderne, disjoncteur du circuit éclairage clairement abaissé sur `0`, coffret blanc propre sur mur ivoire, lumière diffuse.
2. `inst-02-fixez-et-raccordez.png` — pose murale hors tension : platine métallique ronde fixée à plat au mur par deux vis, conducteurs réunis dans des connecteurs **entièrement isolés, aucun cuivre apparent**, le corps de l'applique Silex 30 approché mais éteint. Aucun outil flottant.
3. `inst-03-reposez-et-verifiez.png` — résultat : l'applique montée droite sur son mur, allumée, globe opale lumineux, halo doux. Aucun outil, aucun niveau à bulle visible (règle posée sur la série Waveline).

**1254 × 1254 px**, carré, même traitement photographique que les quatre autres.

ÉTAPE — CONTRAINTES NON NÉGOCIABLES
- Géométrie et finition identiques aux photos fournisseur. Noyer foncé, jamais chêne clair.
- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme.
- Aucun texte, logo, filigrane, avis, note, prix, réduction, compte à rebours dans les images. Les filigranes des annonces PAP se retirent au compositing.
- Aucune valeur chiffrée inventée. Cotes sourcées : 30 cm de diamètre, 25 cm de disque bois, 17 cm de déport.
- Le raccordement montré est **illustratif** : la notice du fabricant et une intervention hors tension par une personne qualifiée font foi. Ne rien montrer qui ressemble à une norme ou à une certification.
- Lumière avec une source visible et cohérente.

TRACE ET CAPITALISATION
- `RECHERCHE-DECORS.md` dans ce dossier : pour chaque scène de rendu, l'URL de l'article, l'URL de la photo réelle, les indices de vraie vie, l'objet quotidien conservé, et la réponse à « une famille française au salaire médian vit-elle ici ? ».
- `PROMPTS.md` : les 7 prompts exacts, un bloc par image.
- **Versement obligatoire** dans `wiki/concepts/decors-reels-generation-images-produit.md` : sources nouvelles qui ont donné de bonnes bases, celles qui ont déçu, décors rejetés avec leur motif, ligne du produit mise à jour.

CONTRÔLE FINAL
7 PNG, tous en 1254 × 1254, hashes uniques (`md5 -q *.png | sort | uniq -d` ne rend rien), ouverture visuelle de chacun, vérification de la finition noyer foncé, du compte de deux appliques par scène de rendu, et de l'absence totale de main et de texte.
