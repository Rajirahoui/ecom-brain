---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar tissu beige, coque coquillage à nervures verticales, réglable — lot de 2"
fournisseur: "Temu 601099671624751"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret coque tissu beige réglable

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le moteur Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent.

**Décor :** D14 « Noir mat et noyer », pour les images 1 et 12. D14 a un îlot : les tabourets sont devant l'îlot en placage noyer à plan de travail noir fin, façades noires mates sans poignées, bandeau lumineux chaud sous les meubles hauts, parquet chêne moyen, lumière du soir. Ajouts du brief : prise murale française sur le flanc de l'îlot, deux objets sur le plan (un vase en grès avec des branches sèches, une petite carafe en céramique noire), aucune nourriture. Image 1 nommée `01-ilot-deux-tabourets.png`, comme le vert (D3, îlot).

**Références jointes au moteur** (toutes viennent de `refs/temu-601099671624751/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg` (identique à `variantes/01.jpg` et `detail/01.jpg`) | forme : deux tabourets beiges, l'un de face, l'autre de trois-quarts, sans texte |
| `refs/2-client-profil.jpeg` | avis n° 36, coloris Beige Classique (`avis-photos/036-1.jpeg`) | coque vue de côté, levier, repose-pieds avancé, socle |
| `refs/3-client-coutures.jpeg` | avis n° 18, coloris Beige Classique (`avis-photos/018-1.jpeg`) | vraie couleur de près, nervures verticales du dossier et de l'assise |
| `refs/4-client-dos.jpeg` | avis n° 13, coloris Noir Classique (`avis-photos/013-1.jpeg`) | dos réel du même modèle (lisse, fermeture éclair verticale un peu à droite) ; vues de dos seulement, le prompt garde le beige |
| `refs/6-client-matiere.jpeg` | avis n° 14, coloris Beige Classique (`avis-photos/014-1.jpeg`) | tissu, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

Choix de couleur : le fournisseur montre un beige crème grisé, les clients n° 14 et 18 un crème clair, le n° 36 un beige sable, le n° 5 un taupe plus foncé (l'avis n° 63 se plaint d'un beige « caramel »). Le prompt prend un beige sable clair (« sand / oatmeal »), entre la galerie et les photos des clients, proche de la fiche (`#d9c9ad`). Matière : tissu mat type suédine à poil très court (le fournisseur dit « velours » et « Leathaire », les clients « velours-ähnlich », « pas du cuir »).

**Règles du 17-11 vérifiées (brief § 3) :**
- Dos : il existe une vraie vue de dos de ce modèle (avis n° 13, et n° 15 de trois-quarts arrière), en noir. Les images 9 et 10 restent donc des vues de dos.
- Avis : un vrai avis qui convient existe (n° 1, même coloris). L'image 12 garde donc la carte.
- Réglable de 63 à 85 cm : guide à deux panneaux, comme le gris.

**Moteur :**
- Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance), deux files (`fileA`, `fileB`) : les 11 images au premier essai, 55 à 70 s chacune.
- Deux images refaites une fois, file `fileC` puis `fileD` (voir le tableau) : 03 (base des cotes) et 12 (fond de l'avis).
- Pas de quota touché. ChatGPT web n'a pas servi (`generer_web.sh` et `gpt_image_web.mjs` restent dans `_travail/` en secours).

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (« six squares », « linen-look weave ») y sont remplacés par leur équivalent pour cette coque à nervures. Deux ajouts en cours de route, notés en tête du script :
- une ligne PROPORTIONS dans le bloc produit (assise vers 70 % de la hauteur totale, dossier d'environ 28 cm au-dessus de l'assise), après la 1re base des cotes, dont la coque était trop grosse pour sa colonne. Les images 1, 2, 4, 6 et 7 étaient déjà parties sans elle ;
- la prise française décrite plus précisément (broche de terre, pas de clips), après le 1er fond de l'image 12.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en noyer, plan noir fin, façades noires mates, bandeau lumineux chaud sous les meubles hauts, vase en grès à branches sèches et carafe noire sur le plan, prise ronde à deux trous ronds sur le flanc de l'îlot. Produit fidèle : coque coquillage d'une pièce, nervures verticales du dossier jusqu'à l'avant de l'assise, levier, colonne, repose-pieds et socle disque noirs mats. Les deux tabourets prennent environ 63 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur la base du 2e essai (`_travail/03-cotes-base.png`) : dossier de 45 cm de large (en haut), assise de 49 cm de large, de 63 à 85 cm du sol, hauteur totale de 90,5 à 112,5 cm, socle de 41,5 cm. Pas de hauteur de dossier (37 cm) : le fournisseur la mesure le long du dossier, de profil, elle ne se lit pas de face. Refaite une fois : le 1er essai (`_travail/03-cotes-base-essai1-rejete.png`) avait une coque trop grosse pour sa colonne (assise à 54 % de la hauteur). Le 2e essai est mieux cadré (petit, tourné de 15°, grande marge à droite) ; ses proportions restent un peu lourdes en haut (voir défauts). |
| 4 | `04-macro-tissu.png` | Tissu mat type suédine beige sable, poil très court, couture piquée entre deux nervures en diagonale. Ni velours brillant, ni cuir, ni lin. Un ton plus soutenu que les vues studio (lumière rasante de macro). |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 63 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 63 à 85 cm : il convient aux deux ». Silhouette tirée de `06-profil.png`, colonne raccourcie en deux tronçons (625-805, puis 865-1035) pour garder le levier et le repose-pieds. La coque, longue de profil, poussait les étiquettes sur le pied du comptoir : elles sont maintenant bornées à gauche du pied, et la silhouette part 10 px plus à gauche. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, avant de l'assise à droite, repose-pieds avancé vers l'avant comme sur la photo du client n° 36. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier et de l'assise à nervures, coupé à droite, haut de la colonne en bas. Le haut du dossier est serré contre le bord haut (pas coupé). |
| 8 | `08-face.png` | Face stricte, symétrique. |
| 9 | `09-dos.png` | Dos lisse de la coque, fermeture éclair verticale un peu à droite du centre, conforme à la photo du client (avis n° 13). |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, haut de la colonne et levier en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D14), carte `_travail/carte_avis.py` posée à y = 520, sur la façade en noyer, entre les deux tabourets. Refait une fois : le 1er fond (`_travail/12-fond-avis-essai1-rejete.png`) avait une prise ronde à clips, de type allemand (Schuko). Le 2e a une prise française à broche de terre. Le plan de l'îlot porte les deux mêmes objets qu'à l'image 1, placés à droite. |

**Avis retenu (image 12) :** avis n° 1 de `refs/temu-601099671624751/avis.json`, coloris Beige Classique (le coloris de la fiche), 5 étoiles, 17 avr. 2026. Texte complet : « matière agréable, montage facile rendu nien ». La carte garde « matière agréable, montage facile », mots inchangés, et coupe la fin avec […] : « rendu nien » est une faute de frappe (« bien ») qu'on n'a pas le droit de corriger. Elle porte seulement les étoiles et la citation. Les autres avis français étaient d'un autre coloris (n° 2, Gris foncé, qui parle aussi du prix ; n° 6, Noir) ou moins précis sur le produit (n° 7, « achat coup de coeur […] ils sont juste parfait », avec une faute d'accord).

**Défauts connus qui restent :**
- Proportions : sur les vues où la caméra plonge un peu (03, 11), la coque paraît un peu grosse pour sa colonne (assise vers 55 % de la hauteur au lieu d'environ 70 % chez le fournisseur). La forme, les nervures, la couleur et les pièces métal sont justes ; les cotes sont celles du fournisseur, pas une mesure de l'image.
- La prise de l'image 1 est ronde à deux trous ronds, sans broche de terre visible (type européen générique, comme le gris et le rouge) ; celle de l'image 12 est nettement française.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-beige-tissu-reglable-lot-de-2` (`gid://shopify/Product/16367996076357`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-coque-tissu-beige-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-coque-tissu-beige.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-coque-tissu-beige--c-beige`, `--moderne`, `--tissu`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
