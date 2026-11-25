---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable avec accoudoirs, coque en résine tressée effet rotin miel, coussin en lin beige, vérin, repose-pieds et socle bronze vieilli, assise de 65 à 85 cm — lot de 2"
fournisseur: "Temu 609430003359764"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar avec accoudoirs effet rotin, coussin lin beige, réglable

Nouveau produit N76 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19, mur de briques, meubles bleu nuit, plan en chêne. Le miel et le beige ressortent.
- Pichet en céramique crème avec des herbes sèches, planche ronde en chêne vide.

**Références** :
- 1 : `detail/18`, trois-quarts sur fond blanc ;
- 2 : `detail/09`, de face ;
- 3 : `detail/13`, de profil ;
- 4 : `detail/19`, de dos ;
- 5 : `galerie/02`, cotes (texte allemand ignoré) : 65 à 85 cm, total 89 à 109, 48,8 x 48, assise 38 x 39, anneau 20 à 40 cm, socle 41 cm ;
- 6 : `detail/20`, tressage de près (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji). « Intérieur et extérieur » du texte fournisseur : non repris (coussin en lin).
- **Hauteur réglable** : deux panneaux, Îlot (65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 65 à 85 cm : il convient aux deux. »
  - Script repris du N67 (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 41 cm, soit 10,85 px/cm. Coussin y = 330, sol y = 1120.
  - Le repose-pieds suit l'assise (20 à 40 cm du sol, fiche) : la colonne est raccourcie d'abord SOUS lui, ZONES (830, 985) puis (500, 780), et rallongée sous lui, TRANCHE (835, 980).
- **Cotes :** « 89 à 109 cm » (hauteur totale), « 65 à 85 cm » (assise) et « 41 cm » (socle), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 1, 4, 6, 7 et 10 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (point au centre, terre en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 265,133,323,191. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`) ; l'image 6 était déjà sous la cible. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- coque à lamelles effet rotin miel avec accoudoirs et liens croisés, coussin en lin beige ;
- levier, colonne, demi-anneau repose-pieds et socle rond bronze vieilli ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-avec-accoudoirs-effet-rotin-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16414037410117`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
