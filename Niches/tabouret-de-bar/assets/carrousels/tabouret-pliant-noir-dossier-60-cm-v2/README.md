---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant noir à petit dossier, cadre en tubes d'acier croisés en X, assise et dossier noirs veinés façon bois, assise fixe à 60 cm — lot de 2"
fournisseur: "Temu 603446023411305"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar pliant noir à dossier, 60 cm

Fait dans la génération automatique lancée par Raji le 17-11. Base : le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge, repris via le bois selle (`../tabouret-bois-assise-selle-reglable-v2/_travail/` : `generer_codex.sh`, `marges.py`, `prise_francaise.py`). Le guide vient du velours noir 60 cm (`../tabouret-velours-noir-accoudoirs-60-cm-v2/_travail/guide_hauteurs.py`), même hauteur fixe. Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'image 12.

**Décor :** D27 « Table haute de salle à manger », pour les images 1 et 12. D27 n'a pas d'îlot. Comme D4 pour le gris, les tabourets sont devant la table haute :
- une table en chêne clair massif, plateau épais sur quatre pieds carrés, au milieu d'un coin repas sans cuisine ;
- la table est décrite à 90 cm, pour aller avec l'assise fixe à 60 cm ;
- autour : un tapis en jute tissé à plat, un mur blanc enduit avec plinthe, une grande affiche abstraite (formes beige, sable et terracotta, ni figure ni texte) dans un cadre en chêne fin, une grande suspension boule en papier blanc, un olivier en pot crème, un parquet en chêne clair.

Ajouts du brief : une prise murale française en bas du mur, deux objets sur le plateau (un vase en grès crème avec quelques branches sèches et deux livres empilés), aucune nourriture.

**Coloris :** Noir, le seul de la fiche (`Noir / 37 x 45 x 87 cm`). Cadre en tubes d'acier noir mat. Assise et dossier en panneaux noirs à fines veines gris argent façon frêne (`galerie/09.jpg`).

**Références jointes au moteur** (toutes viennent de `refs/temu-603446023411305/`, aucune photo client) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, recadrée sur le tabouret ouvert (le tabouret plié de droite est retiré) | forme : vue nette de trois-quarts, fond blanc, sans texte |
| `refs/2-fournisseur-profil.jpg` | `galerie/02.jpg`, recadrée sous le plan (oranges et objets du plan retirés) | deux tabourets ; celui de droite, presque de profil, montre le X des pieds, les boulons de pivot et la barre repose-pieds |
| `refs/3-fournisseur-dossier-assise.jpg` | `galerie/09.jpg`, entière | vraie finition des panneaux (noir veiné gris), le dossier posé sur le haut cintré du cadre, les clips sous l'avant de l'assise, la tringle sous l'arrière |
| `refs/4-fournisseur-dos.jpg` | `galerie/04.jpg`, recadrée sous le titre | dos réel, de trois-quarts arrière : barre du cadre qui croise le dos du panneau, deux vis argent, patte à une vis, tringle et charnières sous l'arrière de l'assise ; vues de dos seulement |
| `refs/6-fournisseur-matiere.jpg` | `galerie/09.jpg`, recadrée sur le panneau du dossier | veinage gris sur noir, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/05.jpg`). Les 9 images de `detail/` sont les mêmes fichiers que `galerie/` (sommes de contrôle identiques).

**Produit (bloc PRODUIT des prompts) :** tabouret pliant, toujours montré déplié. Le mécanisme est décrit d'après `galerie/01`, `02`, `04`, `05` et `09` :
- **cadre arrière :** un long tube en U renversé. Son haut cintré porte le dossier. Ses deux montants passent juste derrière les coins arrière de l'assise et descendent en ligne droite vers l'avant, jusqu'aux pieds AVANT ;
- **cadre avant :** un U plus court, dont le haut arrondi passe sous le bord avant de l'assise. Ses jambes descendent vers l'arrière, jusqu'aux pieds ARRIÈRE ;
- **croisement :** les deux cadres se croisent en X environ 20 cm sous l'assise, avec un boulon de pivot de chaque côté ;
- **repose-pieds :** une barre droite entre les deux pieds avant, à environ 15 cm du sol, et des embouts noirs sous les quatre pieds ;
- **assise :** un panneau carré de 32 × 32 cm, articulé à l'arrière sur les montants (petites pattes noires, tringle fine sous le bord arrière), posé à l'avant sur le cadre avant par deux clips noirs ;
- **dossier :** un panneau rectangulaire de 26 cm, vissé sur l'avant de la barre haute du cadre.

Sur toutes les images, le tabouret est déplié et ce mécanisme est conforme : X et boulons (2, 6, 9, 11), barre repose-pieds entre les pieds avant (1, 2, 3, 8, 9, 11, 12), clips sous l'avant (2, 3, 7, 8), pattes et tringle sous l'arrière (9, 10).

**Cas particuliers du brief appliqués :**
- **Pas de photo client :** les deux avis Temu sont des notes seules, sans texte ni photo. Couleur et détails viennent des photos du fournisseur (brief § 3).
- **Dos :** il existe une vraie vue de dos chez le fournisseur (`galerie/04.jpg`, trois-quarts arrière, et le dos du dossier sur le tabouret plié de `galerie/01.jpg`). Les images 9 et 10 restent donc des vues de dos.
- **Avec dossier :** l'image 7 garde le gros plan dossier + assise.
- **Hauteur fixe (60 cm) :** le guide n'a qu'un panneau, l'îlot de 90 cm, recentré. 60 cm + 25 à 30 cm donnent un plan de 85 à 90 cm, la plage de la fiche (le fournisseur annonce 89 à 99 cm, voir `a_valider` de la fiche).
- **Lot de 2 :** l'image 1 montre les deux tabourets.
- **Aucun avis qui convient :** l'image 12 devient `12-situation.png`, sans carte (voir plus bas).
- **Tabouret pliant (précision du 18-11) :** toujours déplié, mécanisme vérifié image par image (voir ci-dessus). Aucune vue pliée dans le carrousel.

**Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota). Deux files en parallèle (`fileA`, `fileB`), puis une file à la fois pour les reprises (`fileC` : 01 et base des cotes ; `fileD` : 01). Les 14 générations sont passées au premier appel, de 65 s à 2 min 30 chacune. Aucun quota touché le 18-11. ChatGPT web (`generer_web.sh`, `gpt_image_web.mjs` du rouge, chemins corrigés) n'a pas servi.

**Prompts :** écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). La phrase de prise française (`PRISE`) a été durcie deux fois pour l'image 1 (voir le tableau). Le fichier `prompts/12-situation.txt` contient donc la version finale de cette phrase. L'image 12 a été faite avec la première version, plus courte, et sa prise est sortie française au premier essai.

**Marges blanches :** Codex a cadré les images 6, 8, 9 et 11 trop serré (95 à 96 % de la hauteur, pour 75 % demandés). `_travail/marges.py` les réduit et les recentre sur une toile blanche, à 80 % de la hauteur ; les originaux sont gardés dans `_travail/*-brut.png`. L'image 2 (84 % en hauteur, 113 px de marge en haut) est gardée telle quelle.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-table-haute-deux-tabourets.png` | **Prise retouchée en PIL.** Les trois essais ont donné une prise allemande : une marque en haut ET une en bas de l'alvéole, plus des marques sur les côtés. La consigne avait pourtant été précisée au 2e essai (bas de l'alvéole vierge, aucun clip), puis au 3e (image du cadran : broche à midi, rien à 6 h, 3 h et 9 h). Le 1er essai est gardé, le mieux composé. Seule sa prise est remplacée par la prise française de `12-situation.png` (deux trous côte à côte, broche de terre en haut, rien en bas), même décor, même mur, teinte ramenée à la plaque d'origine : `_travail/prise_francaise.py`. Essais gardés : `_travail/01-table-haute-deux-tabourets-essai1/2/3-prise-allemande.png`. Image : 2 tabourets entiers, dépliés, devant la table haute en chêne, environ 67 % de la largeur ; tapis en jute, affiche abstraite, suspension boule en papier, olivier en pot, vase de branches sèches et deux livres sur le plateau. Assises nettement sous le plateau. Ni dehors, ni personne, ni nourriture, ni texte. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc. À gauche, de trois-quarts dans le sens de la photo 1 (X, boulon, repose-pieds) ; à droite, presque de face. Entiers. |
| 3 | `03-cotes.png` | Refaite une fois. La 1re base (`_travail/03-cotes-base-essai1-rejete.png`) était de trois-quarts (environ 35°) et occupait 85 % de la hauteur. 2e base (`_travail/03-cotes-base.png`) : de face, 79 % de la hauteur. Tracé par `_travail/cotes.py` : 26 cm (dossier), 32 cm (assise, sur le chant avant, liseré blanc), 60 cm (hauteur d'assise), 87 cm (hauteur totale), 37 cm (au sol, entre les pieds avant). Échelle de 11,41 px/cm, prise sur la hauteur totale ; à cette échelle, le dessus de l'assise tombe à y = 461, sur son flanc. Pas tracés : 45 cm et 32 cm de profondeur, illisibles de face ; les 29 cm du fournisseur, mesurés en biais le long du montant (une verticale de 29 cm contredirait 87 - 60 = 27). Jamais de « Ø ». |
| 4 | `04-macro-veinage.png` | Panneau noir mat à fines veines gris argent, bord arrondi de l'assise qui traverse le bas de l'image, haut flou. Ni bois brun, ni gris uni, ni brillant. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau : îlot de 90 cm, assise de 60 cm, « 25 à 30 cm » entre les deux. Phrase du bas : « Assise fixe à 60 cm : ce tabouret va avec un plan de 85 à 90 cm. » Silhouette tirée de `06-profil.png` (après marges), entière (bas des pieds y = 1126, dessus de l'assise y = 446). |
| 6 | `06-profil.png` | Profil strict, dossier à gauche. Le grand X des deux cadres, un boulon au croisement, l'assise vue par la tranche, le dossier de chant ; le bout de la barre repose-pieds sur le pied avant. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier et de l'assise, haut des cadres, clips sous l'avant, coupé à droite (montant droit au bord), gauche dégagée. |
| 8 | `08-face.png` | Face stricte, symétrique, barre repose-pieds entre les pieds avant. Marges remises. |
| 9 | `09-dos.png` | Dos strict : barre du cadre devant le dos du panneau, deux vis argent, patte à une vis, pattes et tringle sous l'arrière de l'assise, X avec boulons, repose-pieds au fond entre les pieds avant. Conforme à `galerie/04.jpg`. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts : vis, patte, charnières et tringle sous le bord arrière de l'assise. Coupé à gauche (montant gauche hors cadre) et en bas, sous l'assise. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, miroir de la photo 1 (avant vers la gauche) : X, boulons, repose-pieds. Marges remises. |
| 12 | `12-situation.png` | Pas de carte d'avis (voir plus bas). 2e photo en situation, sans aucun texte. Même pièce, mêmes objets et mêmes tabourets qu'à l'image 1, autre cadrage : un tabouret de trois-quarts près du long côté de la table, le second plus loin, de l'autre côté de la table, en partie caché par le plateau. Prise française nette au zoom (deux trous, broche de terre en haut, rien de net en bas). Passée au premier essai. |

**Image 12, avis :** pas de carte. La fiche Temu n'a que 2 avis (n° 1, ca***mi, 24 oct. 2026 ; n° 2, la***ne, 16 sept. 2026), tous deux 5 étoiles, coloris Noir, sans texte. Il n'existe donc aucun avis qui puisse être cité. L'image 12 devient une 2e photo en situation, sans texte (brief § 3, consigne de Raji du 17-11). `_travail/carte_avis.py` est gardé pour mémoire, non utilisé.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-pliant-noir-dossier-60-cm-lot-de-2` (`gid://shopify/Product/16371535216965`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-pliant-noir-dossier-60-cm-v1-medias.json`, dans le dossier temporaire de la session du lot (hors vault).
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-pliant-noir-dossier-60-cm-lot-de-2-<NN-nom>.jpg`, par `outils/carrousel_un.py` (même dossier temporaire).
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes (aucune erreur).
- Vérifié sur la boutique (`/products/tabouret-de-bar-pliant-noir-dossier-60-cm-lot-de-2.json`) : 12 images. Le premier texte alternatif est « Deux tabourets de bar pliants noirs à dossier devant une table haute en chêne clair, sur un tapis en jute ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-pliant-noir-dossier-60-cm.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
