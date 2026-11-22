---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert foncé, dossier en pétales surpiqués, assise ronde épaisse, quatre pieds en acier noir, repose-pieds à 24 cm, assise fixe à 70,5 cm — lot de 2"
fournisseur: "Temu 603909410134930"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours vert, dossier en pétales, 70 cm

Brouillon B10 de `../_production-v2.md`. Prompts : `_travail/ecrire_prompts.py`.

**Décor :** D2 « Tasseaux noyer et travertin ».
- Îlot de bar en tasseaux de noyer, plan en travertin à 97 cm.
- Vase en terre cuite de branches sèches, bol couleur sable vide.
- Appareil à 30° à droite, soleil rasant venant de la gauche.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02`, deux tabourets dans une cuisine ;
- 3 : `galerie/06`, recadrée sur le profil ;
- 4 : `galerie/09`, recadrée sur la vue de dos (vraie vue arrière) ;
- 5 : `galerie/05`, cotes ;
- 6 : `galerie/04`, recadrée sur le velours.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos festonné.
- **Hauteur fixe** : un panneau, « Assise fixe à 70,5 cm : pour un plan de 95 à 100 cm ».
- **Cotes :** 97 cm (hauteur totale), 70,5 cm (assise) et 52 cm (largeur au dossier), du fournisseur. Le repose-pieds à 24 cm et l'encombrement de 54 × 55 cm ne sont pas tracés.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`).
- Prise de l'image 12 (floue, sans broche, alvéole décentrée) : même greffe, puis flou gaussien de 1,6 sur la plaque, parce que le mur est flou.
- Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours vert foncé ;
- dossier en pétales surpiqués, bord festonné, dos lisse ;
- assise ronde épaisse à passepoil ;
- quatre pieds fuselés en acier noir, cadre repose-pieds noir.

## Sur la fiche Shopify (2026-11-22)

- 12 images sur `tabouret-de-bar-velours-vert-petale-70-cm-lot-de-2` (`gid://shopify/Product/16373670936901`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
