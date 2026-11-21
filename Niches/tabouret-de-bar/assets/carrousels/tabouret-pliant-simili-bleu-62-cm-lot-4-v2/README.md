---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant à dossier, simili cuir bleu, structure en tube de métal blanc, assise à 62 cm — lot de 4"
fournisseur: "Temu 609603144261114 (coloris bleu)"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar pliant en simili cuir bleu, 62 cm

Brouillon B5 de `../_production-v2.md`. Prompts : `_travail/ecrire_prompts.py`. Le tabouret est montré déplié partout.

**Décor :** D25 « Damier beige ».
- Comptoir en enduit à 88 cm, étagères en bois foncé.
- Cruche crème de lavande séchée, petit olivier.
- Appareil à 25° à droite.

**Références** (photos du fournisseur, coloris bleu) :
- 1 : `galerie/09`, recadrée avant les encarts ;
- 2 : `galerie/08` ;
- 3 : `galerie/10`, recadrée sans les cotes ;
- 5 : `galerie/10`, cotes ;
- 6 : encart « Padded Seat » de `galerie/09`.

Les quatre avis portent sur le gris et le beige : ce sont des notes seules, plus un « sehr gut ».

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts vers la droite ;
  - image 10 : pieds croisés et repose-pieds.
- **Hauteur fixe** : un panneau, îlot de 85 à 90 cm.
- **Cotes :** 62 et 90 cm. L'encombrement de 37 × 26,6 cm n'est pas tracé.
- **Aucun avis utilisable** : l'image 12 est une situation.
- **Lot de 4** : l'image 1 montre deux tabourets.

**Moteur :** Codex compte 2, tout au premier essai, sauf l'image 11.
- 1er essai de l'image 11 : pieds trop courts, on aurait dit une chaise basse. Il est gardé dans `_travail/11-trois-quarts-avant-essai1-trop-bas.png`.
- Refaite avec la consigne « TALL BAR STOOL… same proportions as image 3 ».

**Retouches :**
- Prises des images 1 et 12, avec point et marques : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Sur l'image 12, la plaque a été légèrement floutée, parce que le mur est flou.
- Marges des images 8, 9 et 11 ramenées à 80 %. Le profil était déjà à 83 %.
- Guide : masque au seuil 6, pour garder les tubes blancs.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- tubes blancs croisés en ciseaux ;
- assise ronde bleue avec cerclage blanc ;
- petit dossier bleu sur deux tubes ;
- barre repose-pieds, embouts noirs.

## Sur la fiche Shopify (2026-11-22)

- 12 images sur `tabouret-de-bar-pliant-simili-bleu-62-cm-lot-de-4` (`gid://shopify/Product/16373588132165`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
