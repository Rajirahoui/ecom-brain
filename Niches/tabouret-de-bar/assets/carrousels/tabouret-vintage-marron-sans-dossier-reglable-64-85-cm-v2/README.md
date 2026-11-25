---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar vintage sans dossier, assise ronde marron vieillie aspect daim, vérin, demi-anneau repose-pieds et socle rond gris anthracite, assise de 64 à 85 cm — lot de 2"
fournisseur: "Temu 609283169221702"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar vintage marron sans dossier, réglable

Nouveau produit N86 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D8, îlot aux angles arrondis en enduit blanc chaud, plan épais en noyer, crédence en zellige vert bouteille, parquet en chêne. Le marron et l'anthracite ressortent.
- Pichet en céramique blanche avec des brins d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/05`, deux tabourets de face ;
- 3 : `detail/05`, repose-pieds et socle de près ;
- 5 : `galerie/04`, cotes : 64 à 85 cm, Ø 35, épaisseur 7,5, repose-pieds de 19 à 41 cm, socle 36 x 35 ;
- 6 : `detail/06`, revêtement de près (macro).

**Cas particuliers :**
- **Revêtement** non précisé par le fournisseur : la fiche dit « aspect daim vieilli », ni cuir ni similicuir.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Sans dossier**, rond : image 9 = vue plongeante, image 10 = gros plan du repose-pieds et du socle.
- **Hauteur réglable** : deux panneaux, Îlot (64 à 65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 64 à 85 cm : il convient aux deux. »
  - Script repris du N77 (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 36 cm, soit 14,9 px/cm. Assise y = 95, sol y = 1173 : assise de la photo vers 72 cm.
  - Le repose-pieds suit l'assise (19 à 41 cm du sol, fiche) : la colonne est raccourcie d'abord SOUS lui, ZONES (745, 990) puis (345, 650), et rallongée sous lui, TRANCHE (750, 985).
- **Cotes :** « 64 à 85 cm » (assise), « Ø 35 cm » (assise) et « 36 cm » (socle), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 1, 2, 4, 8, 10 et 12 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 94,57,153,121, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde épaisse, revêtement marron vieilli aspect daim, couture en bordure ;
- levier noir, colonne gris anthracite, demi-anneau repose-pieds fixé par un collier ;
- socle rond évasé gris anthracite ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-vintage-marron-sans-dossier-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16415108825413`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
