---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise en selle en similicuir gris (six panneaux, passepoil), pieds blancs, repose-pieds en cadre, assise fixe à 61 cm — lot de 4"
fournisseur: "Temu 608832197649046"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar sans dossier gris à pieds blancs, 61 cm

Nouveau produit N81 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3, îlot à façade cannelée en chêne miel, plan en quartz blanc, mur en enduit beige. Le gris et le blanc ressortent. D23 a été écarté : son îlot blanc chaulé aurait noyé les pieds blancs.
- Pichet en céramique blanche avec des brins d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01` recadrée, un tabouret de trois-quarts sur fond blanc ;
- 2 : `galerie/05`, deux tabourets devant un îlot, côté long ;
- 3 : `galerie/09`, deux tabourets de plus près ;
- 5 : `galerie/02`, cotes en pouces converties : 61 cm, assise 50 x 32,5, rembourrage 8 cm, 40,4 x 33 au sol ;
- 6 : `galerie/07` recadrée sans le bandeau texte, similicuir de près (macro).

**Cas particuliers :**
- **Repose-pieds** : les photos montrent un CADRE de quatre traverses rondes vissées aux pieds, pas un H. Fiche corrigée le 25-11 (caractéristiques, description, `a_valider`).
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Image 6** : Codex a montré le grand côté (assise creusée visible) au lieu du petit bout. La vue reste fidèle ; l'alt dit « vu de côté ».
- **Hauteur fixe** : un panneau Îlot (plan de 85 à 90 cm, fiche) avec la phrase « Assise fixe à 61 cm : pour un plan de 85 à 90 cm. »
  - Script repris du N68, pour une structure blanche sur fond blanc (`_travail/guide_hauteurs.py`). Seuil 12 : pieds à 215-233, fond à 254.
  - L'ombre au sol entre les pieds (235-240) dessinait un faux barreau : les colonnes des pieds sont lues 130 à 150 px au-dessus du sol, et la bande nettoyée remonte à 100 px.
  - Sol y = 1142, assise y = 150.
- **Cotes :** « 61 cm » (hauteur d'assise) et « 50 cm » (largeur de l'assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex, le 25-11 : compte 1, puis compte 2 quand le compte 1 a atteint son quota. Les images 3, 6, 7, 8 et 9 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s). Les images 10, 11 et 12 viennent du compte 2.

**Retouches :**
- Prise de l'image 1 (point entre les trous, marques sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1141,111,1203,172. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques en haut et en bas, sans broche de terre) : même greffe, boîte 1119,79,1175,133, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise rectangulaire en selle, similicuir gris, passepoil, six panneaux surpiqués ;
- quatre pieds blancs à section carrée, ceinture sous l'assise ;
- repose-pieds en cadre de quatre traverses rondes vissées, patins blancs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-sans-dossier-gris-et-blanc-61-cm-lot-de-4`, 12 images, `gid://shopify/Product/16414624153925`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche. La description envoyée porte la correction du repose-pieds (cadre, pas H).
