---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert foncé : coque enveloppante (dossier à coins coupés, accoudoirs bas arrondis), assise 35 x 37 cm, vérin, colonne, repose-pieds en demi-anneau et socle rond dorés, assise réglable de 63 à 83 cm, hauteur totale 89 à 109 cm — à l'unité"
fournisseur: "Temu 603420522059058"
created: 2026-12-04
statut: sur la fiche en brouillon (2026-12-04), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours vert foncé à accoudoirs, pied doré réglable

Nouveau produit N167 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 6a26f558…/cfg_n167.py`, structure reprise du velours tressé noir doré réglable, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D27, coin salle à manger : table haute en bois massif sur un grand tapis de jute, mur enduit blanc chaud avec une affiche abstraite encadrée, suspension en papier, parquet de chêne. Le vert foncé et le doré ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/08`, trois-quarts sur fond blanc ;
- 2 : `galerie/07`, de face ;
- 3 : `galerie/09`, de profil ;
- 4 : `galerie/04`, de dos ;
- 5 : `galerie/06`, cotes : 89-109, 63-83, 51 x 52, assise 35 x 37, coussin 8, dossier 31 ;
- 6 : `galerie/01` recadrée sans l'étiquette, le velours de près (macro).

**Cas particuliers :**
- **Étiquette** noire de marque cousue sur le côté du dossier chez le fournisseur : jamais montrée (références recadrées, consigne dans les prompts).
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos ; image 10 = gros plan du pied.
- **Hauteur réglable** : Deux panneaux, îlot (plan d'environ 90 cm, assise 63 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 63 à 83 cm : il convient aux deux. » Script repris du velours tressé noir doré réglable, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur la profondeur de la coque, 52 cm).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1114 620 "v:89 à 109 cm:130:600:1060" "v:63 à 83 cm:440:845:940"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 04-12 au matin (11 images du premier coup), synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (allemandes ou douteuses : griffes, point entre les trous) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,165,444 ; boîtes 1166,714,1229,775 et 1128,590,1172,631), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque enveloppante en velours vert foncé, coins supérieurs coupés, accoudoirs bas arrondis, passepoil ;
- vérin, colonne, repose-pieds en demi-anneau et socle rond dorés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-12-04)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`) : `tabouret-de-bar-vert-fonce-velours-pied-dore-reglable`, 12 images, `gid://shopify/Product/16441812746565`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
