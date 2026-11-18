---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu chenille terracotta, dossier bandeau, pieds en métal noir, assise fixe à 65 cm — lot de 4"
fournisseur: "Temu 609759910563068"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot, faite sur le PC
---

# Carrousel v2 — Tabouret de bar chenille terracotta, 65 cm, lot de 4

Fait par la génération automatique lancée par Raji le 17-11 (modèle n° 29 du lot), le 18-11 au matin, **sur le PC Windows** (le Mac avait les modèles 22 à 24 en cours : le PC a pris la fin de la liste). Même structure de prompts que le transparent à pieds noirs (`../tabouret-transparent-pieds-noirs-65-cm-v2/`, PC), issue du transparent à pieds chromés, du cannage et du gris (Mac). Ce qui change : le bloc produit, la matière de l'image 4, le décor et les références.

**Décor :** D6 « Bois foncé et suspensions bois », pour les images 1 et 12, 2e usage (la rotation reprend au plus ancien). Le 1er usage, le velours gris à accoudoirs (`../tabouret-velours-gris-accoudoirs-v2/`), avait l'îlot vu de face, la retombée en bois à droite, un vase d'eucalyptus et une carafe. Ici : îlot en noyer à 92 cm (assise fixe de 65 cm), plan qui retombe à gauche, meubles hauts en noyer, crédence en petits carreaux beiges, quatre suspensions bois et verre blanc, dalles de pierre claire, un bol noir en grès et un petit olivier en pot de terre cuite (qui reprend la couleur du tissu), prise française sur le flanc gauche de l'îlot.

**Références jointes au moteur** (toutes viennent de `refs/temu-609759910563068/`, rendus du fournisseur sur fond blanc ; le dossier `detail/` est une copie de `galerie/` ; aucun avis, aucune photo client) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/02.jpg`, entière | forme : quatre tabourets de trois-quarts avant |
| `refs/2-fournisseur-face.jpg` | `galerie/03.jpg`, entière | face : assise ronde, bandeau, montants et repose-pieds |
| `refs/3-fournisseur-gros-plan.jpg` | `galerie/06.jpg`, entière | vraie couleur terracotta et texture de la chenille |
| `refs/4-fournisseur-dos.jpg` | `galerie/04.jpg`, entière | trois-quarts arrière : dos du bandeau, montants fixés derrière ; images 9 et 10 seulement |
| `refs/6-fournisseur-matiere.jpg` | `galerie/06.jpg`, recadrée sur l'assise | matière, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/05.jpg`).

**Produit (bloc PRODUIT des prompts) :** assise ronde d'environ 40 cm et 5 cm d'épaisseur, bords droits arrondis, en chenille terracotta (orange brûlé, texture bouclée mate) ; dossier séparé en bandeau horizontal bombé aux bouts arrondis, même tissu, environ 15 cm de haut, au-dessus de l'arrière de l'assise avec un vide de 15 cm ; structure en tube rond noir mat : quatre pieds droits légèrement écartés, les deux arrière prolongés en montants qui tiennent le bandeau par derrière ; plaque noire à petite croix sous l'assise ; repose-pieds carré à quatre barres, bas ; embouts noirs. Assise fixe à 65 cm, hauteur totale 93 cm, emprise 46 × 47 cm. Ni accoudoirs, ni pivot, ni bois.

**Cas particuliers du brief appliqués :**
- **Vue de dos réelle** : `galerie/04.jpg` montre le tabouret de trois-quarts arrière. Les images 9 et 10 restent des vues de dos, jointes avec cette référence seulement.
- **Hauteur fixe** : guide à un seul panneau, îlot de cuisine, plan de 90 à 95 cm (« Plan conseillé » de la fiche), comptoir dessiné à 92 cm.
- **Lot de 4** : l'image 1 montre deux tabourets (gabarit), et le prompt précise qu'il n'y en a pas d'autres dans l'image.
- **Cotes (image 3)** : 40 cm d'assise, 65 cm de hauteur d'assise, 93 cm de hauteur totale. Pas tracés : l'emprise au sol de 46 × 47 cm (sur une vue de trois-quarts, les deux pieds avant ne sont pas à la même profondeur : une cote horizontale entre eux serait fausse), la hauteur du repose-pieds et du dossier (non données par le fournisseur). Pas de « Ø ».
- **Avis** : la fiche Temu n'a aucun avis (`avis.md` : 0 annoncé). Pas de carte : l'image 12 devient une 2e photo en situation, sans aucun texte (consigne de Raji du 17-11).

**Moteur :** Codex en ligne de commande, compte 2 (`~/.codex-compte2`), par `../_outils/codex_carrousel.py`, deux générations en parallèle. Les 11 images sont passées au premier essai, de 73 s à 114 s chacune. Journal : `_travail/generation-pc.log`. Prompts : `_travail/ecrire_prompts.py`.

**Retouches après génération :**
- **Prise de l'image 1** : broche de terre bien en haut et deux trous côte à côte, mais un point entre les trous, une marque en bas et une encoche à droite (prise allemande, brief § 5). Effacés par `_travail/prise_nettoyage.py` : le point par la teinte de la face voisine, les deux marques prises dans l'ombre du creux par un dégradé vertical (la moyenne de la ligne laissait une tache claire). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- **Prise de l'image 12** : mêmes trois marques, effacées par `_travail/prise_nettoyage_12.py`.
- **Marges blanches** : images 6, 8, 9 et 11 cadrées trop serré (91 à 95 % de la hauteur) ; réduites et recentrées à 80 % par `_travail/marges.py`. Originaux : `_travail/*-brut.png`.
- **Guide** : l'ombre portée au sol, juste au-dessus de la bande du sol, n'était pas atteinte par le remplissage du fond et dessinait une barre entre les pieds ; quatre points de fond ajoutés à cet endroit.

| # | Fichier | Contrôle (18/11, PC) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en noyer, quatre suspensions bois et blanc, meubles hauts en noyer, crédence beige, bol noir et olivier en terre cuite sur le plan, dalles de pierre claire ; prise française sur le flanc de l'îlot à gauche (retouchée). Chenille terracotta, bandeau, montants et repose-pieds noirs fidèles. Pas d'autre tabouret, ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. 77 % de la hauteur. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png` : 40 cm sur l'assise, 65 cm et 93 cm à droite, sol sous le pied avant droit. Police DM Sans Medium. |
| 4 | `04-macro-chenille.png` | Bord arrondi de l'assise, chenille terracotta bouclée et mate. Ni velours, ni brun. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`, un seul panneau : îlot de cuisine, plan de 90 à 95 cm, assise 65 cm. Silhouette de `06-profil.png` (avant les marges) : `guide_hauteurs.py ../_polices 06-profil.png 05-guide-hauteurs.png 1184 368 "630,650;630,1050;600,1136;490,1140;740,1138;630,1130"`. |
| 6 | `06-profil.png` | Profil strict, bandeau vu par le bout, montant arrière, repose-pieds vu par la tranche. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Bandeau et assise de près, coupés à droite ; texture nette. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises. |
| 9 | `09-dos.png` | Dos strict : bandeau vu de derrière, deux montants fixés dessus. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Trois-quarts arrière de près : dos du bandeau et montants, assise au-delà, coupé à gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. Marges remises. |
| 12 | `12-situation.png` | Même cuisine, appareil de biais par la gauche : retombée en noyer à gauche avec la prise, un tabouret proche contre l'îlot, le second plus loin contre le même îlot, deux suspensions en haut, bol noir et olivier sur le plan. Aucun texte. Prise retouchée (point, marque du bas et encoche) par `_travail/prise_nettoyage_12.py` ; avant : `_travail/12-situation-avant-prise.png`. |

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-chenille-terracotta-65-cm-lot-de-4` (`gid://shopify/Product/16371267273029`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi par `../_outils/envoi_shopify.py` (PC) : JPEG qualité 86, nommés `tabouret-de-bar-chenille-terracotta-65-cm-lot-de-4-<NN-nom>.jpg`.
- Sauvegarde des 9 médias du v1 avant l'envoi : `_travail/sauvegarde-medias-avant.json`.
- Ordre : nouvelles images ajoutées, attente des 12 READY, puis retrait des 9 anciennes du produit (`fileUpdate`, `referencesToRemove`).
- Vérifié par l'Admin API (12 médias, ordre et textes alternatifs de la fiche) et sur la boutique (`/products/tabouret-de-bar-chenille-terracotta-65-cm-lot-de-4.json` : 12 images).
- Textes alternatifs : clé `alts` de `fiches-produits/tabouret-chenille-terracotta-65-cm-lot-4.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
