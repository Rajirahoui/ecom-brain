---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar velours noir à accoudoirs, matelassé en losanges, quatre pieds en métal noir, assise fixe à 60 cm — lot de 2"
fournisseur: "Temu 605630802820401"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar velours noir à accoudoirs, 60 cm

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent.

**Décor :** D13 « Chêne clair et chevrons », pour les images 1 et 12. D13 a un îlot : composition du gabarit, les deux tabourets devant l'îlot en chêne clair à plan blanc épais, colonnes en chêne clair sans poignées derrière, étagère en chêne avec quelques céramiques crème, parquet en chevrons. L'îlot est décrit à 90 cm, pour aller avec l'assise fixe à 60 cm. Ajouts du brief : prise murale française sur le flanc de l'îlot, deux objets sur le plan (un bol en bois tourné, vide, et un petit olivier en pot de céramique crème ; le texte du décor dit « wooden bowls », ramené à un seul bol), aucune nourriture.

**Références jointes au moteur** (toutes viennent de `refs/temu-605630802820401/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg` | forme et couleur : deux tabourets noirs sur fond blanc, sans texte, l'un de trois-quarts, l'autre de face |
| `refs/2-client-profil.jpeg` | avis n° 3, coloris Noir / 2 pièces (`avis-photos/003-3.jpeg`) | coque, accoudoirs, quatre pieds et cadre repose-pieds vus de côté, devant un îlot |
| `refs/3-client-couleur.jpeg` | avis n° 3, coloris Noir / 2 pièces (`avis-photos/003-2.jpeg`) | vrai noir, losanges du dossier et des accoudoirs, coussin d'assise lisse |
| `refs/4-fournisseur-dos.jpg` | `galerie/11.jpg`, recadrée sur le tabouret de gauche (coloris gris) | dos réel : coque unie sans losanges, couture en haut, couture verticale à la jonction de chaque accoudoir, boulons en haut des pieds ; vues de dos seulement, forme seule (le prompt garde le noir) |
| `refs/6-client-matiere.jpeg` | avis n° 11, coloris Noir / 2 pièces (`avis-photos/011-1.jpeg`) | velours et piqûres en losanges, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Cas particuliers du brief (§ 3) :**
- Hauteur fixe (60 cm) : le guide n'a qu'un panneau, l'îlot de 90 cm, recentré sur la planche (60 + 25 à 30 cm = plan de 85 à 90 cm, la même plage que la fiche).
- Dos : il existe une vraie vue de dos de ce modèle, chez le fournisseur (`galerie/11.jpg`, coloris gris ; aucun client ne l'a photographié de dos). Les images 9 et 10 restent donc des vues de dos. Le gris ne sert qu'à la forme : le prompt dit que la couleur reste noire.
- Tabouret avec dossier : l'image 7 garde le gros plan dossier + assise.
- Avis : un vrai avis qui convient existe (n° 3, coloris Noir). L'image 12 garde donc la carte.
- Le fichier `fiches-produits/<slug>.json` décrivait un dos « matelassé en losanges » (`carrousel_cfg.vue_dos`) : la photo du fournisseur montre un dos uni. Le prompt suit la photo.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (copie du kit du rouge : garde-temps de 7 min, une relance), deux files en parallèle (`fileA`, `fileB`), puis des files d'une image pour les reprises (`fileC` à `fileE`). Les 11 images sont sorties au premier essai, 50 à 70 s chacune. Pas de quota touché, ChatGPT web (secours) pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (six carrés, bord roulé, colonne, levier, anneau et socle chromés) y sont remplacés par ceux de ce modèle : coque fauteuil matelassée en losanges à l'intérieur, extérieur uni, accoudoirs bas, quatre pieds noirs, cadre repose-pieds carré. Le cadrage de profil strict reprend le renfort du rouge. Le velours noir est demandé avec ses reflets gris foncé, pour que les losanges se lisent.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en chêne clair à plan blanc épais, colonnes en chêne derrière, étagère avec céramiques crème, bol en bois vide et petit olivier en pot sur le plan, parquet en chevrons. Aucune fenêtre. Produit fidèle : coque d'une pièce, losanges à l'intérieur du dossier et des accoudoirs, assise lisse, quatre pieds noirs fuselés avec boulons, cadre repose-pieds carré. Les deux tabourets prennent environ 80 % de la largeur (plus que les 60 % du gabarit : produit d'autant plus visible). **Prise retouchée** : les trois essais ont donné une prise ronde à deux trous mais à clips de terre en haut et en bas (modèle allemand), même après la consigne précisée au 2e essai. Le 1er essai est gardé et sa prise seule est remplacée par la prise française (broche de terre en haut) que le moteur a dessinée dans `_travail/12-fond-avis.png`, même décor, même face en chêne, teinte ramenée à celle de la plaque d'origine : `_travail/prise_francaise.py`. Essais gardés : `_travail/01-ilot-deux-tabourets-essai1/2/3-prise-allemande.png`. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. Entiers, marges blanches étroites mais présentes. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : dossier de 31 cm au-dessus de l'assise, 51 cm de large aux accoudoirs, assise à 60 cm du sol, hauteur totale de 90,5 cm. Mesures prises sur la base : haut du dossier y = 192, sol (pied avant gauche) y = 1114, soit 10,19 px/cm ; le dessus de l'assise tombe alors à y = 503, vérifié au zoom sur le bord avant du coussin. La cote de 51 cm est tracée sur le velours noir avec un liseré blanc, sinon le trait disparaissait. Pas de profondeur (51 cm, illisible de face), pas de 51 cm au sol ni de 43 cm entre les pieds (sur la vue, l'écart des pieds est nettement plus étroit que les accoudoirs : la même valeur de 51 cm s'y contredirait), pas d'épaisseur d'assise (6 cm). |
| 4 | `04-macro-velours.png` | Velours noir à poil court, reflets gris foncé, deux piqûres des losanges qui se croisent en diagonale, haut flou. Ni lin, ni cuir. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau : îlot de 90 cm, assise de 60 cm, « 25 à 30 cm » entre les deux ; « Assise fixe à 60 cm : ce tabouret va avec un plan de 85 à 90 cm. » Silhouette tirée de `06-profil.png`, entière (bas des pieds y = 1175, dessus de l'assise y = 428). Masque adapté au noir : pixels sombres seulement, l'ombre portée gris clair et le fond entre les pieds restent dehors. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche : extérieur uni de la coque et de l'accoudoir, deux pieds visibles, barre du repose-pieds vue de côté. Les losanges visibles au-dessus de l'accoudoir sont l'intérieur de l'accoudoir opposé, comme sur la vue de profil du fournisseur (`galerie/04.jpg`). |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier, des accoudoirs et de l'assise, coupé à droite (accoudoir droit hors cadre), gauche dégagée, haut des pieds en bas. |
| 8 | `08-face.png` | Face stricte, symétrique, entier. |
| 9 | `09-dos.png` | Dos uni en velours noir, couture en haut, accoudoirs de chaque côté, boulons en haut des pieds, cadre repose-pieds. Conforme à `galerie/11.jpg`. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche : couture du haut, couture verticale à la jonction de l'accoudoir, accoudoir droit entier, haut des pieds en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné vers la gauche (on voit le flanc droit, uni). |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (2e essai, décor D13 : mêmes chêne, plan blanc, bol et olivier qu'à l'image 1), carte `_travail/carte_avis.py` posée à y = 480, sur la face en chêne de l'îlot, entre les deux tabourets. Le 1er fond (`_travail/12-fond-avis-essai1-prise-allemande.png`) avait la prise allemande ; le 2e a une prise française (broche de terre en haut), zoomée. |

**Avis retenu (image 12) :** avis n° 3 de `refs/temu-605630802820401/avis.json`, coloris Noir / 2 pièces (le coloris vendu), 5 étoiles, 14 août 2026. Texte complet : « superbes en velours, montage facile et livraison en 2 jours. très content ,bonne qualité pour un petit prix !!! ». La carte garde, mots inchangés et coupés avec […] : « superbes en velours, montage facile […] bonne qualité ». La livraison et le prix sont retirés (brief § 3). Elle porte seulement les étoiles et la citation. Choisi parce qu'il dit trois choses du produit (beau, montage facile, bonne qualité) ; le n° 10 (« vraiment parfait, comme sur la photo », Noir) était l'autre candidat.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-noir-accoudoirs-60-cm-lot-de-2` (`gid://shopify/Product/16370241634629`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-velours-noir-accoudoirs-60-cm-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-velours-noir-accoudoirs-60-cm.json`, qui pointe désormais vers ce dossier.

Les 2 copies (`tabouret-velours-noir-accoudoirs-60-cm--c-noire`, `--avec-accoudoir`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
