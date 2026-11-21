---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant en bambou, sans dossier, pieds croisés en X, assise ronde à 61 cm — lot de 2"
fournisseur: "Temu 606906374557235"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar pliant en bambou, 61 cm

Brouillon B4 de `../_production-v2.md` (§ Brouillons). Prompts : `_travail/ecrire_prompts.py`. Le tabouret est montré déplié sur toutes les images.

**Décor :** D24 « Pierre grise brute ».
- Îlot en pierre grise à 88 cm, mur à tasseaux de chêne.
- Bouteille en verre avec une branche d'olivier, deux bols mouchetés.
- Appareil à 25° à gauche.

**Références** (`refs/temu-606906374557235/`, photos du fournisseur, aucun avis) :
- 1 et 2 : choisies par l'agent arrêté.
- 3 : croisement des pieds et barreaux, recadré dans `galerie/04`, texte coupé.
- 5 : cotes, `galerie/07`.
- 6 : bord de l'assise, recadré dans `galerie/04`.

**Cas particuliers :**
- **Sans dossier** : l'image 7 est un gros plan de l'assise.
- **Pas de dos** :
  - image 9 : vue plongeante ;
  - image 10 : gros plan du croisement des pieds et des barreaux.
- **Hauteur fixe** : un panneau, « îlot de 85 à 90 cm, assise fixe à 61 cm ».
- **Cotes :** 36 cm (assise) et 61 cm.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2.
- Image 1 : Codex bloqué après la génération. L'image a été reprise automatiquement dans `generated_images` par `../_outils/codex_carrousel.py`.
- Les autres images sont passées au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : conforme, pas de retouche.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise ronde en lamelles de bambou ;
- pieds plats croisés en X, avec une fente de prise ;
- trois barreaux ronds, une barre basse ;
- boulons sombres.

## Sur la fiche Shopify (2026-11-22)

- 12 images à la place des 9 du v1 sur `tabouret-de-bar-pliant-bambou-61-cm-lot-de-2` (`gid://shopify/Product/16373497037125`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
