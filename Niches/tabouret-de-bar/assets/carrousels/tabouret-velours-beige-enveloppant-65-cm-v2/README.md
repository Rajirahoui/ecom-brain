---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige, coque enveloppante en fauteuil, dos à coutures verticales, quatre pieds fins en métal noir, traverses en H, assise fixe à 65 cm — à l'unité"
fournisseur: "Temu 603346165435291"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar beige enveloppant en velours, 65 cm

Nouveau produit N48 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16 « Îlot bleu ciel cannelé et marbre » (le beige et le noir ressortent sur le bleu ciel).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, face ;
- 3 : `galerie/04`, profil ;
- 4 : `galerie/06`, vraie vue de dos (trois-quarts arrière) ;
- 5 : `galerie/03`, cotes (56 cm de large, 57 cm de profondeur, 94 cm au total, 65 cm d'assise) ;
- 6 : `galerie/06` recadrée sur les coutures du dos (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos à coutures verticales, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm, fiche), « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N43 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cotes :** 94 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai.

**Retouches :**
- **Étiquette noire à logo** sur le flanc de la coque, recopiée par le moteur depuis les photos fournisseur malgré le prompt (« no label, no tag ») : effacée par retouche (`../_outils/efface_etiquette.py`, OpenCV Telea) sur les images 1 (deux tabourets), 2 (deux tabourets), 8 et la base des cotes. Avant : `_travail/<image>-avant-etiquette.png` et `_travail/03-cotes-base-avant-etiquette.png`. Les autres images n'en avaient pas (recherche des petites taches noires isolées, puis contrôle à l'œil).
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 64,190,108,239). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 94,80,145,131, puis flou de 0,6. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque enveloppante en velours beige qui descend en accoudoirs, coussin d'assise à passepoil, dos à coutures verticales ;
- quatre pieds fins noirs, traverses en H ;
- aucune personne, aucune vue sur l'extérieur, aucune étiquette, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-beige-enveloppant-65-cm`, 12 images, `gid://shopify/Product/16412068970821`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
