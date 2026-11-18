---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar d'extérieur, pieds carrés en résine tressée noire, assise et dossier en lattes d'acacia, 100 cm — à l'unité"
fournisseur: "Temu 607013010521465"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot, faite sur le PC
---

# Carrousel v2 — Tabouret de bar d'extérieur en résine tressée et acacia, 100 cm

Fait par la génération automatique lancée par Raji le 17-11 (modèle n° 26 du lot), le 18-11 au matin, **sur le PC Windows** (le Mac avait les modèles 23 à 25 en cours). Même structure de prompts que le transparent à pieds noirs (`../tabouret-transparent-pieds-noirs-65-cm-v2/`, PC). Changent : le bloc produit, la matière de l'image 4, le décor et les références.

**Décor :** D3 « Bois cannelé miel », pour les images 1 et 12, 2e usage (la rotation reprend au plus ancien). Le 1er usage, le tabouret tissu vert à coussins (`../tabouret-coussins-tissu-vert-v2/`), avait l'îlot vu de face, un vase d'olivier séché et une carafe. Ici : îlot rehaussé à 102 cm (assise vers 75 cm), façade cannelée en chêne un peu plus pâle pour que l'acacia ressorte, plan en quartz blanc, mur enduit beige avec étagère et planches à découper, bol noir en grès et lavande en pot blanc, appareil de biais.

**Références jointes au moteur** (toutes viennent de `refs/temu-607013010521465/galerie/` ; le fournisseur n'a aucune photo sur fond blanc ni aucun avis) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `04.jpg`, scène centrale de l'infographie recadrée (sans les textes ni les médaillons) | forme : trois-quarts, pieds carrés tressés, assise carrée, latte de dossier, repose-pieds |
| `refs/2-fournisseur-situation.jpg` | `01.jpg`, tabouret de droite recadré, sans la personne | vraie couleur de l'acacia et du tressage, vue de face |
| `refs/3-fournisseur-assise.jpg` | `04.jpg`, médaillon « Easy to clean » recadré sans texte | lattes d'acacia et ceinture tressée |
| `refs/6-fournisseur-resine.jpg` | `04.jpg`, médaillon « Reinforced Steel Frame » recadré | tressage noir de près, pour l'image 4 (avec la 3) |
| `refs/7-fournisseur-repose-pieds.jpg` | `04.jpg`, médaillon « Stable Footrest Design » recadré | repose-pieds tressés, pour l'image 10 (avec la 1 et la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`07.jpg`). `refs/8-fournisseur-dossier.jpg` (médaillon du dossier) est gardée pour mémoire, non jointe.

**Produit (bloc PRODUIT des prompts) :** quatre pieds droits de section carrée gainés de résine tressée noire ; assise carrée d'environ 40 × 40 cm en lattes d'acacia huilé, ceinture tressée noire dessous ; les deux pieds arrière montent d'environ 25 cm et portent une seule latte d'acacia, le dossier ; repose-pieds tressés sur les quatre côtés, bas, ceux de l'avant et de l'arrière un peu plus bas que ceux des côtés ; patins ronds noirs réglables ; petites têtes de vis dorées aux assemblages. Hauteur totale 100 cm, emprise 40 × 44 cm, assise vers 75 cm.

**Cas particuliers du brief appliqués :**
- **Hauteur d'assise non donnée par le fournisseur** : environ 75 cm sur son schéma, comme la fiche (« à confirmer avant publication » dans `a_valider`, le titre Temu dit 108 cm, le schéma 100 cm). Le guide dit « vers 75 cm » ; les cotes ne tracent pas cette valeur estimée.
- **Pas de vue de dos réelle** : `galerie/01.jpg` montre les tabourets de face, aucune photo ne montre l'arrière. Pas de dos inventé : 9 = trois-quarts vu d'en haut (`09-vue-plongeante.png`, lattes de l'assise), 10 = gros plan des repose-pieds tressés et des patins (`10-gros-plan-repose-pieds.png`, médaillons de `galerie/04.jpg`).
- **Hauteur fixe** : guide à un seul panneau, « Table haute, plan de 100 à 105 cm » (« Plan conseillé » de la fiche), plan dessiné à 102 cm ; « Assise fixe vers 75 cm : pour un plan de 100 à 105 cm. »
- **Vendu à l'unité** (variante unique « Style1 », à vérifier au panier) : l'image 1 montre quand même deux tabourets (gabarit).
- **Cotes (image 3)** : 40 cm (largeur, cotée par le fournisseur en haut, sur le dossier aussi large que l'assise) et 100 cm de hauteur totale. Pas tracées : 44 cm de profondeur (illisible de face), la hauteur d'assise (estimée). Pas de « Ø ».
- **Avis** : aucun (`avis.md` : 0 annoncé). Pas de carte : l'image 12 devient une 2e photo en situation, sans texte.

**Moteur :** Codex en ligne de commande, compte 2 (`~/.codex-compte2`), par `../_outils/codex_carrousel.py`, deux générations en parallèle ; les 11 images sont passées au premier essai. Journal : `_travail/generation-pc.log`. Prompts : `_travail/ecrire_prompts.py`.

**Retouches après génération :**
- **Prise de l'image 1** : broche en haut, deux trous, mais un point entre les trous, une marque en bas et une encoche à droite (allemande, brief § 5), effacés par `_travail/prise_nettoyage.py`. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. La prise de l'image 12 n'a que deux trous, sans marque : laissée telle quelle.
- **Marges blanches** : images 6, 8, 9 et 11 cadrées trop serré (93 à 96 % de la hauteur) ; réduites et recentrées à 80 % par `_travail/marges.py`. Originaux : `_travail/*-brut.png`.
- **Image 8** : l'ombre au sol entre les pieds avait pris un bord net après la mise au blanc ; passée au blanc (pixels clairs entre les pieds), pieds intacts.

| # | Fichier | Contrôle (18/11, PC) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot à façade cannelée en chêne pâle, plan en quartz blanc, bol noir et lavande, mur enduit beige, étagère et planches à découper, parquet chêne ; prise française sur le mur du fond (retouchée). Acacia nettement plus chaud que le chêne, tressage noir fidèle. Ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. 84 % de la hauteur, laissée telle quelle. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : 40 cm au-dessus du dossier, 100 cm à droite, sol sous le pied avant droit. Police DM Sans Medium. |
| 4 | `04-macro-acacia-resine.png` | Coin de l'assise : lattes d'acacia huilé, ceinture en résine tressée noire. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py ../_polices 06-profil.png 05-guide-hauteurs.png 1206 318 "630,600;630,1050"` (avant les marges) : un seul panneau, table haute, « vers 75 cm ». |
| 6 | `06-profil.png` | Profil strict, montant arrière avec la latte vue par le bout, repose-pieds latéral. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Latte de dossier et assise de près, coupé à droite. |
| 8 | `08-face.png` | Face stricte. Marges remises, ombre adoucie. |
| 9 | `09-vue-plongeante.png` | Trois-quarts vu d'en haut, lattes de l'assise. Marges remises. |
| 10 | `10-gros-plan-repose-pieds.png` | Repose-pieds tressés à deux hauteurs, vis dorées, patins réglables, coupé en haut et à gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. Marges remises. |
| 12 | `12-situation.png` | Même cuisine, appareil de biais par la droite : un tabouret proche contre l'îlot cannelé, le second plus loin contre le même îlot, lavande et bol sur le plan. Aucun texte. |

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-exterieur-resine-tressee-noire-acacia` (`gid://shopify/Product/16371657572677`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi par `../_outils/envoi_shopify.py` (PC) : JPEG qualité 86, nommés `tabouret-de-bar-exterieur-resine-tressee-noire-acacia-<NN-nom>.jpg`.
- Sauvegarde des 9 médias du v1 avant l'envoi : `_travail/sauvegarde-medias-avant.json`.
- Ordre : nouvelles images ajoutées, attente des 12 READY, puis retrait des 9 anciennes du produit (`fileUpdate`, `referencesToRemove`).
- Vérifié par l'Admin API (12 médias, ordre et textes alternatifs de la fiche) et sur la boutique (`/products/tabouret-de-bar-exterieur-resine-tressee-noire-acacia.json` : 12 images).
- Textes alternatifs : clé `alts` de `fiches-produits/tabouret-exterieur-resine-tressee-acacia-100-cm.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
