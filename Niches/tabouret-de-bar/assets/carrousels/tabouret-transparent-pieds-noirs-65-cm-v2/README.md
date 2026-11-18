---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque transparente et pieds en métal noir, assise fixe à 65 cm — lot de 2"
fournisseur: "Temu 609855205152024"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot, faite sur le PC
---

# Carrousel v2 — Tabouret de bar transparent à pieds noirs, 65 cm

Fait par la génération automatique lancée par Raji le 17-11 (modèle n° 30 du lot), le 18-11 au matin, **sur le PC Windows**. Le Mac avait les modèles 22 à 24 en cours : le PC a pris la fin de la liste pour ne pas croiser son travail. Le kit vient du transparent à pieds chromés (`../tabouret-transparent-pieds-chromes-66-cm-v2/`, préparé par le Mac : même vendeur, même coque), lui-même issu du cannage et du gris. Ce qui change : le bloc produit (pas de renfort en X ni d'anneau chromés, mais un cadre plat noir, quatre pieds noirs effilés et un repose-pieds rectangulaire à barres décalées), la matière de l'image 4, le décor, les références et les images 9 et 10.

**Décor :** D7 « Carreaux ciment », pour les images 1 et 12, 2e usage (la rotation reprend au plus ancien une fois les 27 utilisés). Le 1er usage, le simili rouge (`../tabouret-simili-rouge-reglable-v2/`), avait une table haute de 105 cm vue de face, une crédence à fleurs grises et un strelitzia. Ici, pour que les deux images 1 ne se ressemblent pas : plan en chêne massif à hauteur de comptoir (92 cm, assise fixe de 65 cm) sur deux piètements noirs, appareil de biais, carreaux ciment noir, blanc et gris à motif d'étoiles, crédence en zellige gris, étagère en chêne avec céramiques, théière noire en fonte sur planche ronde, pothos en pot blanc, ficus lyrata en pot noir, prise française au bas du mur.

**Références jointes au moteur** (toutes viennent de `refs/temu-609855205152024/`, photos du fournisseur ; il n'existe aucun avis et aucune photo client) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg`, recadrée au-dessus du texte allemand « Passt zu jedem Stil » (bas coupé à 1 078 px) | forme et transparence : deux tabourets de trois-quarts devant un comptoir |
| `refs/2-fournisseur-profil.jpg` | `galerie/08.jpg`, recadrée sur le tabouret, flèches et silhouette dessinée effacées | profil de la coque, des pieds et des deux barres décalées du repose-pieds |
| `refs/3-fournisseur-coque.jpg` | `galerie/10.jpg`, texte « Hochwertig Transparent » recouvert d'un aplat gris | coque transparente, rebord arrondi, vis et entretoise dans l'assise, articulation des pieds |
| `refs/6-fournisseur-matiere.jpg` | `galerie/10.jpg`, recadrée sur l'avant de l'assise | matière, pour l'image 4 (avec la 3) |
| `refs/7-fournisseur-pieds.jpg` | `galerie/07.jpg`, texte « Stabil & Belastbar » recouvert | pieds et repose-pieds, pour l'image 10 (avec la 1 et la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`detail/04.jpg`). Pas de `refs/4-*-dos` : voir plus bas.

**Produit (bloc PRODUIT des prompts) :** coque d'une pièce en plastique transparent incolore, forme scandinave, dossier moyen un peu plus large en haut, assise creusée au bord avant arrondi, quelques têtes de vis à entretoise ronde visibles dans l'assise ; dessous, un cadre plat en métal noir mat avec une douille à chaque coin ; quatre pieds ronds en métal noir mat, un peu plus épais en haut et effilés vers le sol, légèrement écartés, une petite articulation sous l'assise ; repose-pieds rectangulaire à quatre barres fines, les deux latérales un peu plus hautes que l'avant et l'arrière ; embouts noirs. Assise fixe à 65 cm, hauteur totale 101,6 cm, assise de 43 × 38 cm. Ni accoudoirs, ni pivot, ni vérin, ni chrome.

**Cas particuliers du brief appliqués :**
- **Pas de vue de dos réelle** : aucune photo du fournisseur ne montre l'arrière du tabouret. Pas de dos inventé : les images 9 et 10 deviennent deux autres positions vues sur les vraies photos. 9 : trois-quarts vu d'en haut (`09-vue-plongeante.png`, angle de `galerie/06.jpg` et `detail/01.jpg`), qui montre l'assise creusée et le cadre noir à travers la coque. 10 : gros plan des pieds et du repose-pieds (`10-gros-plan-pieds.png`, cadrage de `galerie/07.jpg`).
- **Hauteur fixe** : guide à un seul panneau, celui de l'îlot de cuisine, plan de 90 à 95 cm (« Plan conseillé » de la fiche), comptoir dessiné à 92 cm.
- **Lot de 2** : l'image 1 montre deux tabourets.
- **Cotes (image 3)** : valeurs du fournisseur seulement (`detail/04.jpg`) : assise de 43 cm de large, hauteur d'assise 65 cm, hauteur totale 101,6 cm, repose-pieds à 16,7 cm du sol. Pas tracés : le « 27 cm » du haut du dossier (on ne sait pas ce qu'il mesure, la coque est plus large en haut), les 40,6 cm de dossier, 38 cm de profondeur d'assise et 50,8 cm de profondeur totale (vue de profil, illisibles de face). Pas de « Ø ».
- **Avis** : la fiche Temu n'a aucun avis (`avis.md` : 0 annoncé). Pas de carte : l'image 12 devient une 2e photo en situation, sans aucun texte (consigne de Raji du 17-11).

**Moteur :** Codex en ligne de commande, **compte 2** (`~/.codex-compte2`, demande de Raji du 18-11 : « connecte-toi au deuxième Codex, celui qui fonctionne »), par `../_outils/codex_carrousel.py` : l'équivalent des `generer_codex.sh` du Mac, qui marche sur les deux machines (garde-temps de 7 min, relances, bascule sur l'autre compte au quota). Deux générations en parallèle : la RAM du PC était à 0,6 Go libre. Les 11 images sont passées au premier essai, de 75 s à 110 s chacune. Journal : `_travail/generation-pc.log`.

Les prompts sont écrits par `_travail/ecrire_prompts.py`, sur la structure exacte de ceux du transparent à pieds chromés.

**Retouches après génération :**
- **Prise de l'image 1** : la broche de terre est bien en haut, mais le moteur a laissé un point entre les deux trous, une marque sous les trous et une petite encoche à droite, ce qui en fait une prise allemande (brief § 5). Les trois marques sont effacées par `_travail/prise_nettoyage.py`, repris du pliant marron du Mac. Avant retouche : `_travail/01-table-haute-deux-tabourets-avant-prise.png`.
- **Marges blanches** : Codex a cadré les images 6, 8, 9 et 11 trop serré (90 à 94 % de la hauteur, pour 75 % demandés). `_travail/marges.py` les réduit et les recentre à 80 %. Originaux : `_travail/*-brut.png`.
- **Prise de l'image 12** : même défaut (une marque sous les trous), effacée par `_travail/prise_nettoyage_12.py`.
- **Image 8** : l'ombre claire de la coque sur le sol est devenue une tache grise à bord net après la mise au blanc des blancs de 240 et plus. Elle flottait sous le repose-pieds et a été effacée (pixels clairs sous les pieds passés au blanc, pieds intacts).

| # | Fichier | Contrôle (18/11, PC) |
|---|---|---|
| 1 | `01-table-haute-deux-tabourets.png` | 2 tabourets entiers de trois-quarts devant le plan en chêne sur piètements noirs ; carreaux ciment à étoiles noir, blanc et gris, visibles aussi à travers les assises ; crédence en zellige gris, étagère en chêne avec bols et cruche, théière noire sur planche ronde, pothos, ficus en pot noir ; prise française au bas du mur, à gauche (retouchée). Coque transparente sans teinte, pieds noirs effilés, repose-pieds rectangulaire. Ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. Entiers, 79 % de la hauteur. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png` : 43 cm sur l'assise, 16,7 cm, 65 cm et 101,6 cm à droite. Police DM Sans Medium (Avenir Next, celle du Mac, n'existe pas sur le PC). |
| 4 | `04-macro-coque.png` | Rebord arrondi de l'assise, plastique incolore, une vis à entretoise ronde, le haut d'un pied noir vu à travers. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`, un seul panneau : îlot de cuisine, plan de 90 à 95 cm, assise 65 cm. « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Silhouette tirée de `06-profil.png` (avant les marges) : `guide_hauteurs.py ../_polices 06-profil.png 05-guide-hauteurs.png 1186 450 "640,700;640,920;640,1080"`. La coque transparente sort pleine (son contour ferme l'intérieur). |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, deux barres du repose-pieds à deux hauteurs. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Coque de près, coupée à droite ; vis à entretoise et cadre noir vus à travers l'assise. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises, tache d'ombre effacée. |
| 9 | `09-vue-plongeante.png` | Trois-quarts vu d'en haut : assise creusée, cadre noir et douilles vus à travers. Marges remises. |
| 10 | `10-gros-plan-pieds.png` | Pieds effilés, cadre plat sous l'assise, repose-pieds à barres décalées, embouts au sol. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. Marges remises. |
| 12 | `12-situation.png` | Même cuisine, appareil de biais par la droite : un tabouret proche contre le plan en chêne, le second plus loin contre le même plan, le ficus coupé à droite ; carreaux à étoiles vus à travers la coque. Aucun texte. Prise au mur à gauche retouchée comme l'image 1 (marque sous les trous effacée par `_travail/prise_nettoyage_12.py`, en dégradé vertical ; avant : `_travail/12-situation-avant-prise.png`). |

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-transparent-pieds-noirs-65-cm-lot-de-2` (`gid://shopify/Product/16371175653701`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi par `../_outils/envoi_shopify.py` (PC) : JPEG qualité 86, nommés `tabouret-de-bar-transparent-pieds-noirs-65-cm-lot-de-2-<NN-nom>.jpg`.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `_travail/sauvegarde-medias-avant.json`.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes du produit (`fileUpdate`, `referencesToRemove` : les fichiers restent dans Contenu > Fichiers).
- Vérifié par l'Admin API (12 médias, ordre et textes alternatifs identiques à la fiche) et sur la boutique (`/products/tabouret-de-bar-transparent-pieds-noirs-65-cm-lot-de-2.json` : 12 images, première image « Deux tabourets de bar transparents à pieds noirs devant une table en chêne… »).
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-transparent-pieds-noirs-65-cm.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
