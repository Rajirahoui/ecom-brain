---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque monobloc bleu canard avec coussin intégré, vérin, manette, anneau repose-pieds et socle rond noirs, assise réglable de 63 à 84 cm — lot de 2"
fournisseur: "Temu 609759910589891"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bleu canard, coque et coussin, pied noir réglable

Nouveau produit N23 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3 « Bois cannelé miel » (premier usage pour un nouveau produit).
- Vase en grès crème avec eucalyptus séché, bol blanc vide.

**Références** :
- 1 : `galerie/02`, deux tabourets sur fond blanc, profil et face (`detail/02` = même photo) ;
- 2 : `galerie/03`, face ;
- 3 : `galerie/04`, profil ;
- 6 : `galerie/05`, coque et coussin de près.

**Cas particuliers :**
- **Pas de vue de dos** fournisseur (`galerie/01` = situation, mêmes angles) : image 9 = trois-quarts depuis l'autre côté ; image 10 = vérin, manette, anneau et socle.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 63 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 63 à 84 cm : il convient aux deux. » Guide copié de la coque rouge N11. Échelle prise sur le socle (38,5 cm). Repose-pieds supposé fixe : la colonne est raccourcie ou rallongée au-dessus de lui.
- **Cotes :** assise « 63 à 84 cm » et socle « 38,5 cm », du fournisseur. La hauteur totale (104 cm, dossier compris) n'est donnée qu'en position haute : pas tracée.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Pivot** annoncé par le fournisseur : ni montré ni écrit (règle de Raji). **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11. Les 12 images retenues sont des premiers essais.

**Retouches et reprises :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 370,186,427,245). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. La fenêtre à gauche de l'image 1 est voilée : pas d'extérieur visible.
- Image 12 : un 2e essai a été tenté avec les tabourets tournés vers l'îlot (`_travail/12-situation-essai2-rejete.png`). Écarté : il montre le dos de la coque, que le fournisseur ne montre pas (pas de dos inventé), et tous les carrousels validés ont les tabourets tournés vers l'appareil. Le 1er essai est gardé (`_travail/12-situation-essai1.png`), prise sans broche de terre remplacée par la plaque française (boîte 81,90,143,149 ; avant : `_travail/12-situation-avant-prise.png`).
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque monobloc bleu canard mat, coussin intégré de la même teinte ;
- manette, vérin, anneau repose-pieds et socle rond noirs mats ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bleu-canard-coque-pied-noir-lot-de-2`, 12 images, `gid://shopify/Product/16411545272645` (2e lancement : le 1er a coupé sur l'envoi d'une image, rien n'avait été créé). Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
