---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bouclette beige, dossier en bandeau courbe séparé de l'assise, structure en métal noir mat, assise fixe à 66 cm — lot de 2"
fournisseur: "Temu 609440740828255"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bouclette beige, dossier ouvert, 66 cm

Nouveau produit N12 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D15 « Taupe et cave à vin ».
- Îlot gris chaud, plan en pierre claire, à 92 cm ; meubles taupe, vitrine éclairée de bocaux et de verres.
- Cruche en grès d'eucalyptus séché, deux tasses crème vides.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/02`, deux tabourets sur fond blanc ;
- 2 : `galerie/01`, en cuisine ;
- 3 : `galerie/08`, trois-quarts en cuisine ;
- 4 : `galerie/04`, tabouret de droite (vraie vue arrière : barre noire courbe au dos du bandeau) ;
- 5 : `galerie/06`, cotes ;
- 6 : `galerie/07`, bouclette du bandeau de près.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 dos de trois-quarts.
- **Hauteur fixe** : un panneau, « Assise fixe à 66 cm : pour un plan de 90 à 95 cm ».
- **Cotes :** 94 cm (hauteur totale), 66 cm (assise) et 52 cm (entre les pieds avant), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (prise allemande) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), floutées comme le mur (1,0 et 1,3). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- bouclette crème à boucles serrées ;
- dossier en bandeau courbe, détaché de l'assise ronde ;
- montants arrière noirs et barre courbe au dos ;
- quatre pieds noirs, entretoises en H.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-bouclette-beige-66-cm-lot-de-2` (`gid://shopify/Product/16403510559045`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
