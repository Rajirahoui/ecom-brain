---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar noir réglable à dossier ajouré, simili cuir anthracite — lot de 2"
fournisseur: "Temu 601099678696130"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret simili cuir anthracite à dossier ajouré, réglable

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent.

**Décor :** D15 « Taupe et cave à vin », pour les images 1 et 12. D15 a un îlot : composition du gabarit, les tabourets sont devant l'îlot. Texte du décor repris de la bibliothèque, avec les ajouts du brief :
- prise murale française ;
- deux objets au plus sur le plan (une plante en pot, une carafe d'eau) ;
- aucune nourriture ;
- vitrine avec bocaux et verres, aucune bouteille, malgré le nom « cave à vin ».

**Références jointes au moteur** (toutes viennent de `refs/temu-601099678696130/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/07.jpg` (= `galerie/11.jpg` = `variantes/03.jpg`) | forme : deux tabourets anthracite de trois-quarts, fond blanc, sans texte |
| `refs/2-client-couleur.jpeg` | avis n° 6, coloris Anthracite (`avis-photos/006-1.jpeg`) | vraie couleur ; ouverture du dossier, levier, repose-pieds, socle |
| `refs/3-client-coutures.jpeg` | avis n° 17, coloris Anthracite (`avis-photos/017-1.jpeg`) | nervures verticales du dossier, ouverture, assise lisse, anthracite mat |
| `refs/4-client-dos.jpeg` | avis n° 11, coloris Anthracite (`avis-photos/011-1.jpeg`, recadrée sur le tabouret du milieu) | dos réel du même modèle, de trois-quarts arrière ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 17 (`avis-photos/017-1.jpeg`, recadrée sur le dossier) | simili cuir et nervures, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Règles du 17-11 vérifiées (brief § 3) :**
- Dos : il existe une vraie vue de dos de ce modèle, en anthracite (avis n° 11), et une autre en Brun (avis n° 13). Les images 9 et 10 restent donc des vues de dos.
- Avis : un vrai avis qui convient existe, dans le coloris de la fiche (n° 3). L'image 12 garde donc la carte.
- Réglable de 61,5 à 83,5 cm : guide à deux panneaux, comme le gris.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (copie du rouge, garde-temps de 7 min, une relance) :
- deux files (`fileA`, `fileB`) pour les 11 images, puis `fileC` et `fileD` pour les deux images refaites ;
- toutes sorties au premier essai de Codex, de 50 à 65 s chacune ;
- pas de quota touché, ChatGPT web pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (« six squares », « linen-look weave ») y sont remplacés par leur équivalent pour cette coque baquet à nervures et à ouverture. Le profil strict renforcé du rouge est repris dès le 1er essai.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Refaite une fois, puis prise retouchée (voir plus bas). 2 tabourets entiers devant l'îlot gris clair à plan de pierre, façades taupe, vitrine avec bocaux et verres, plante et carafe d'eau sur le plan, parquet chêne clair. Produit fidèle : coque baquet, ouverture entre dossier et assise, nervures verticales, levier, repose-pieds et socle noirs mats. Les deux tabourets prennent environ 68 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : dossier de 25 cm au-dessus de l'assise, assise de 42 cm de large, de 61,5 à 83,5 cm du sol, hauteur totale de 84 à 106 cm, socle de 41,5 cm. Le trait des 42 cm passe sous l'assise : sur le simili noir, il ne se verrait pas. Pas de profondeur d'assise (35 cm), illisible de face. |
| 4 | `04-macro-simili.png` | Simili cuir anthracite, grain fin, nervures floues en haut, couture surpiquée en diagonale. Ni velours, ni tissu, ni vernis. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 62 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 61,5 à 83,5 cm : il convient aux deux. » Silhouette tirée de `06-profil.png`. La photo montre le tabouret au plus bas : son dossier fait 25 cm à la même échelle que l'assise à 61,5 cm. La colonne est donc allongée entre le levier et le repose-pieds (545-795), au lieu d'être raccourcie comme le gris, et le dossier reste juste sous le plan de 90 cm. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, aucune nervure visible. L'arrière de l'assise dépasse sous le dossier, comme sur la photo de profil du client (avis n° 15). |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan de la coque à nervures, de l'ouverture et de l'assise, coupé à droite. |
| 8 | `08-face.png` | Face stricte, symétrique. |
| 9 | `09-dos.png` | Refaite une fois : le 1er essai (`_travail/09-dos-essai1-rejete.png`) avait le levier à gauche vu de dos, donc du mauvais côté par rapport aux vues de face. 2e essai : dos lisse, surpiqûre sur le bord haut, ouverture, levier à droite. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, haut de la colonne en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D15, prise retouchée), carte `_travail/carte_avis.py` posée sur la façade de l'îlot (y = 480), sous la carafe. Les façades taupe n'ont pas le même dessin qu'à l'image 1 (portes lisses au lieu de portes à cadre) : même cuisine taupe et îlot gris clair. |

**Image 1, 1er essai rejeté** (`_travail/01-ilot-deux-tabourets-essai1-rejete.png`) :
- prise allemande (Schuko, clips en haut et en bas) ;
- îlot taupe comme les façades.
Le prompt décrit désormais la broche de terre et un îlot gris clair, plus clair que les façades.

**Prises retouchées (images 1 et 12) :** le moteur a encore dessiné les clips Schuko, au 2e essai de l'image 1 comme sur le fond de l'image 12. La prise fait 25 px de large sur 1254. Plutôt que de relancer au hasard, `_travail/prise_fr.py` retouche au pixel :
- il efface les clips et le point central ;
- il pose la broche de terre française en haut du puits.
Rien d'autre ne bouge. Les images brutes sont gardées : `_travail/01-ilot-deux-tabourets-brut.png` et `_travail/12-fond-avis-brut.png`.

**Avis retenu (image 12) :** avis n° 3 de `refs/temu-601099678696130/avis.json`, coloris Anthracite / 2 pièces (celui de la fiche), 5 étoiles, 1 juin 2026. Texte complet : « très satisfait correspondant bien à la description on l'air de bonne qualité à voir dans le temps ». La carte garde le début, mots inchangés : « très satisfait correspondant bien à la description ». La fin est coupée pour deux raisons : « à voir dans le temps » est une réserve, et « on l'air » une faute qu'on ne corrige pas. La carte porte seulement les étoiles et la citation.

Pourquoi lui : c'est le seul avis en français, 4 ou 5 étoiles, du coloris Anthracite, qui parle du produit. Les n° 4 (« Très bon article Merci ») et n° 9 (doublon du n° 3) disent moins. Le n° 6 parle de livraison et de prix, et sa phrase sur le produit porte une faute (« photoo »). Les avis plus forts (n° 5 « Tabourets très beaux. Très facile et très rapide à monter. », n° 1) sont en Brun.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-noir-simili-cuir-reglable-lot-de-2` (`gid://shopify/Product/16368030253381`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-simili-noir-dossier-ajoure-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-simili-noir-dossier-ajoure.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-simili-noir-dossier-ajoure--c-noire`, `--cuir`, `--moderne`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
