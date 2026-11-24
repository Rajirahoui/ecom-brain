---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu texturé terracotta, dossier surpiqué en éventail, dos lisse, vérin, manette, repose-pieds et socle rond noirs, assise réglable de 63 à 84 cm — lot de 2"
fournisseur: "Temu 609202370138178"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu terracotta, pied noir réglable

Nouveau produit N26 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20 « Bleu nuit et marbre blanc » (premier usage).
- Vase en céramique blanche avec pampa séchée, planche ronde en noyer vide.

**Références** (une seule photo en galerie, une situation : tout vient de `detail/`, photos de 1500 x 1125 recadrées au carré) :
- 1 : `detail/01`, deux tabourets sur fond blanc (`detail/02` = même photo) ;
- 2 : `detail/04`, trois-quarts ;
- 3 : `detail/05`, trois-quarts depuis la droite ;
- 4 : `detail/08`, vraie vue de trois-quarts arrière ;
- 6 : `detail/07`, tissu de près ;
- 7 : `detail/03`, face (gardée, pas jointe au moteur).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos (lisse, sans surpiqûres, comme `detail/08`).
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 63 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 63 à 84 cm : il convient aux deux. » Guide copié du N23 (même plage). Échelle prise sur le dossier (33 cm au-dessus de l'assise, d'après 96-117 / 63-84 cm).
- **Cotes :** « 96 à 117 cm » (hauteur totale) et « 63 à 84 cm » (assise), de la fiche.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Pivot** annoncé par le fournisseur : ni montré ni écrit (règle de Raji). **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 12 (marques en haut et en bas) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 46,138,94,191), puis flou de 1,6 pour suivre le flou du fond. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- tissu chenille terracotta, dossier surpiqué en éventail, assise surpiquée, dos lisse ;
- manette, vérin, repose-pieds et socle rond noirs mats ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-terracotta-tissu-texture-pied-noir-lot-de-2`, 12 images, `gid://shopify/Product/16411589771589`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
- Collection : la fiche avait `chaise-de-bar-terracotta` en 1er tag, refusé par `tb_produits` (titre en « Tabouret de bar »). 1er tag passé à `tabouret-de-bar-tissu` (2e de la liste, mot présent dans le titre), comme le terracotta chenille ; `chaise-de-bar-terracotta` reste pour une copie « chaise de bar ».
