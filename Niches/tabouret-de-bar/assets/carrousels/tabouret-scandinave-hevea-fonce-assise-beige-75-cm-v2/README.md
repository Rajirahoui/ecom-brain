---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave en bois d'hévéa massif teinte noyer foncé, dossier en barre cintrée, assise rembourrée beige, quatre traverses basses, assise fixe à 75 cm, hauteur totale 103 cm — lot de 2"
fournisseur: "Temu 606653609034165"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar scandinave en hévéa teinte noyer, assise beige, 75 cm

Nouveau produit N108 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n108.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D8, îlot arrondi en enduit blanc à plan en noyer, crédence en zellige vert bouteille, parquet de chêne. Le bois foncé et le beige ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/04` recadrée, deux tabourets sans les encarts ;
- 2 : `galerie/03`, deux tabourets vus de l'arrière devant un îlot (décor ignoré) ;
- 3 : `galerie/07`, dessin au trait coté (forme) ;
- 4 : `galerie/03` recadrée, un tabouret vu de dos ;
- 5 : `galerie/07`, cotes : 75 cm, 103 cm, assise 40,5 x 41, 48,5 x 44 au sol ;
- 6 : encarts de `galerie/04`, coussin, dossier, traverse et veinage de près (macro).

**Cas particuliers :**
- **Photos du fournisseur** d'aspect image de synthèse, plusieurs avec une personne : celles-là n'ont pas servi. Teinte du bois à vérifier à réception (voir la fiche, `a_valider`).
- **Revêtement** de l'assise non précisé : la fiche dit « assise rembourrée beige ».
- **Vraie vue de dos** (d'après `galerie/03`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. »
  - Script repris du bistro bois simili noir 75 cm (cadre bois foncé), `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous des traverses. Sol y = 1170, assise y = 335, seuil 14.
- **Cotes :** 103 cm (hauteur totale) et 75 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint le 25-11 à 23 h 17), tout au premier essai sur ce compte, environ 1 min 30 par image.

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1100,154,1158,212, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (même défaut) : même greffe, boîte 1138,73,1194,132, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- bois teinte noyer foncé, dossier en large barre cintrée sur les deux pieds arrière ;
- assise carrée rembourrée en tissu beige, ceinture carrée ;
- quatre pieds de section carrée, quatre traverses basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-scandinave-bois-hevea-75-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417690747205`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
