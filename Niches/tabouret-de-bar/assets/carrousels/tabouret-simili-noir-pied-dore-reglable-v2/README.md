---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable en simili cuir noir, dossier enveloppant à oreilles, assise épaisse, colonne, manette, repose-pieds et socle de 45 cm dorés — lot de 2"
fournisseur: "Temu 609305449331390"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en simili cuir noir, pied doré, réglable

Nouveau produit N34 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le bordeaux B6 (`../tabouret-simili-bordeaux-pied-dore-reglable-v2/`), en noir : bloc produit, guide de hauteur et cotes repris. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D17 « Terrazzo ».
- Pichet en céramique blanche avec branches d'olivier, planche ronde en chêne vide.

**Références** (toutes les photos du fournisseur ont du texte, des personnes ou une main ; recadrées) :
- 1 : `galerie/03`, tabouret de droite, trois-quarts ;
- 2 : `galerie/04`, deux tabourets, sans le titre ;
- 3 : `galerie/09`, colonne, repose-pieds et socle, sans le texte ;
- 6 : `galerie/08`, dossier et assise de près, sans la main.

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté ; image 10 = colonne, manette, repose-pieds et socle.
- **Réglable, mais le fournisseur ne donne pas la plage d'assise** (seulement 85 à 110 cm au total) : comme le B6, `05-guide-hauteurs.png` repris tel quel (même silhouette) : îlot d'environ 90 cm et table haute d'environ 105 cm, « Hauteur totale réglable de 85 à 110 cm : il convient aux deux. »
- **Cotes :** 49,7 cm (dossier), 45 cm (socle) et « 85 à 110 cm » (hauteur totale), du fournisseur, comme le B6.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Pivot** annoncé : ni montré ni écrit (règle de Raji).

**Moteur :** Codex compte 2, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 101,139,156,190), puis flou de 0,9. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (troisième trou en bas) : même greffe, boîte 45,80,99,134. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- simili cuir noir au léger aspect vieilli, dossier enveloppant à oreilles, assise épaisse ;
- colonne, manette, repose-pieds en boucle et socle rond dorés brillants ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-simili-noir-pied-dore-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16411696070981`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
