---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir noir, dossier surpiqué, quatre pieds fuselés et repose-pieds dorés, assise fixe d'environ 65 cm — lot de 2"
fournisseur: "Temu 604251329790160"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar simili noir, pieds dorés

Brouillon B7 de `../_production-v2.md`. Prompts : `_travail/ecrire_prompts.py`.

**Décor :** D26 « Travertin et bois du soir ».
- Îlot en lattes de noyer, plan en travertin à 92 cm.
- Vase blanc de palmes séchées, petit plateau en laiton avec un verre vide.
- Appareil à 25° à gauche, lumière dorée du soir venant de la droite.

**Références** (photos du fournisseur, recadrées sans textes ni main ; aucun avis) :
- 1 : `galerie/09`, tabouret seul, encarts et texte « Stabil & Kratzfest » retirés ;
- 2 : `galerie/10`, deux tabourets ;
- 3 et 6 : `galerie/07`, dossier surpiqué.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds dorés et repose-pieds.
- **Hauteur fixe** : un panneau, « Assise fixe d'environ 65 cm : pour un plan de 90 à 95 cm ». L'assise est estimée sur photo ; le fournisseur ne donne que la hauteur totale de 100 cm.
- **Cotes :** 42 cm (largeur) et 100 cm (hauteur totale), du fournisseur. Pas de « Ø ».
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point entre les trous) : même greffe. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.
- Guide : graines de remplissage sous le repose-pieds (`620,1000;620,1150`), pour rouvrir le vide entre les pieds.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- simili cuir noir ;
- dossier enveloppant à canaux verticaux et surpiqûres en chevrons ;
- assise épaisse à passepoil ;
- quatre pieds fuselés dorés, cadre repose-pieds doré sur les quatre côtés ;
- patins noirs.

## Sur la fiche Shopify (2026-11-22)

- 12 images sur `tabouret-de-bar-simili-noir-pieds-dores-lot-de-2` (`gid://shopify/Product/16373799551301`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
