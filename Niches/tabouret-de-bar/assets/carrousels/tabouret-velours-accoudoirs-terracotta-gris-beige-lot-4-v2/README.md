---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours à demi-accoudoirs, pieds fuselés en métal noir, assise fixe à 65 cm — lot de 4 en coloris mélangés (2 terracotta, 1 gris foncé, 1 beige)"
fournisseur: "Temu 609759910532581"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours à accoudoirs, terracotta, gris et beige

Brouillon B8 de `../_production-v2.md`. Prompts : `_travail/ecrire_prompts.py`.

**Coloris mélangés** : chaque teinte du lot apparaît.
- Image 1 : terracotta et gris foncé.
- Image 2 : beige et gris foncé.
- Image 3 : beige, comme les cotes du fournisseur.
- Images 4, 6, 7, 8 et 11 : terracotta (2 exemplaires sur 4).
- Images 9 et 10 : gris foncé, comme la vraie vue de dos du fournisseur.
- Image 12 : terracotta et beige.

**Décor :** D4 « Coin bar bohème ».
- Table haute en pin sur tréteaux, plateau à 92 cm, niche en arc dans le mur, suspension en rotin.
- Cruche mouchetée d'herbes séchées, deux livres à couverture de lin sans texte.
- Appareil à 30° à droite, lumière venant de la gauche.

**Références** (rendus du fournisseur ; aucun avis) :
- 1 : `galerie/02`, les quatre sur fond blanc ;
- 2 : `galerie/03`, gris de face ;
- 3 et 6 : `galerie/06`, terracotta de près ;
- 4 : `galerie/04`, gris de trois-quarts arrière (vraie vue de dos) ;
- 5 : `galerie/05`, cotes.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos.
- **Hauteur fixe** : un panneau, « Assise fixe à 65 cm : pour un plan de 90 à 95 cm ».
- **Cotes :** 92 cm (hauteur totale), 65 cm (assise) et 44 cm (largeur), toutes du fournisseur. La profondeur de 46 cm n'est pas tracée.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/01-table-haute-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : conforme (deux trous, broche en haut, rien entre les trous). Laissée.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.
- Guide : l'ombre de sol en dégradé sous le profil restait comme un trait entre les pieds. La bande « sol » du masque passe de 40 à 80 px dans `_travail/guide_hauteurs.py`.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque enveloppante en velours, demi-accoudoirs arrondis ;
- coussin d'assise posé, à passepoil ;
- quatre pieds fuselés noirs, cadre repose-pieds noir ;
- dos lisse.

## Sur la fiche Shopify (2026-11-22)

- 12 images sur `tabouret-de-bar-velours-accoudoirs-terracotta-gris-beige-lot-de-4` (`gid://shopify/Product/16373797978437`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
