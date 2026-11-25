---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable à coque transparente et dossier incurvé, coussin en similicuir blanc, vérin, repose-pieds et socle noirs, assise de 60 à 80 cm — lot de 2"
fournisseur: "Temu 609239145763237"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar transparent, coussin blanc, pied noir, 60 à 80 cm

Nouveau produit N71 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21, meubles vert forêt, crédence en marbre clair, îlot à lattes de chêne. Le vert se voit à travers la coque.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02`, un tabouret sur fond blanc ;
- 3 : `galerie/05`, recadrée sous le titre allemand, deux tabourets dans une cuisine ;
- 5 : `galerie/02`. Il n'y a pas de schéma : les cotes viennent du texte du fournisseur (60 à 80 cm, socle 44,4 cm) ;
- 6 : `galerie/02` recadrée, coque et coussin (macro).
- Les autres photos (`galerie/03` à `08`, avec textes allemands et personnes) ne sont pas jointes.

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts vu de l'autre côté, image 10 = gros plan du pied.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Hauteur réglable** : deux panneaux, Îlot (60 à 65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 60 à 80 cm : il convient aux deux. »
  - Script repris du N67 (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 44,4 cm, soit 10,05 px/cm. Coussin y = 412, sol y = 1181 : l'assise est à environ 76,5 cm sur la photo.
  - Colonne raccourcie ou rallongée au-dessus du repose-pieds : ZONES (630, 815), TRANCHE (640, 800).
  - Remplissage au seuil 18 au lieu de 28 : la coque transparente, vers 225-231, restait sinon confondue avec le fond.
  - Près du sol, seul le noir du socle est gardé, pas son ombre.
- **Cotes :** « 60 à 80 cm » (assise) et « 44,4 cm » (socle), du texte fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite).

**Retouches :**
- Prise de l'image 1 (point au centre, clips sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 161,142,216,198. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- coque transparente incolore à dossier incurvé, coussin blanc ;
- levier, colonne, anneau repose-pieds et socle rond noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-transparent-coussin-blanc-pied-noir-lot-de-2`, 12 images, `gid://shopify/Product/16413593796933`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
- 1er envoi coupé pendant l'upload des images (connexion fermée par le serveur de stockage) ; aucun produit créé (vérifié par le handle) ; 2e envoi passé.
