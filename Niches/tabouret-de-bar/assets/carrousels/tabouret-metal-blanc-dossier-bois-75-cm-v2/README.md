---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en métal blanc, petit dossier en bois clair sur deux tubes, assise ronde blanche, anneau repose-pieds à 29 cm, assise fixe à 75,5 cm — lot de 2"
fournisseur: "Temu 603446023422195"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar métal blanc, dossier en bois, 75 cm

Nouveau produit N2 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6 « Bois foncé et suspensions bois ».
- Îlot de bar en chêne fumé à 102 cm, plan en cascade, quatre suspensions bois et blanc.
- Vase noir de tulipes blanches, planche ronde en chêne vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : deux tabourets sur fond blanc ;
- 2 : en situation ;
- 3 : en cuisine, de côté ;
- 5 : cotes ;
- 6 : dossier de près.

**Cas particuliers :**
- **Pas de vue de dos propre** (la seule photo arrière montre une personne assise) :
  - image 9 : trois-quarts vers la droite ;
  - image 10 : pieds et anneau repose-pieds.
- **Hauteur fixe** : un panneau, « Assise fixe à 75,5 cm : pour un plan de 100 à 105 cm ». Masque au seuil 6 pour garder les tubes blancs.
- **Cotes :** 99,5 cm (hauteur totale), 75,5 cm (assise) et 34 cm (dossier), du fournisseur. Le diamètre d'assise (« Φ30 cm ») n'est pas tracé : jamais de « Ø ».
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (broches en haut et en bas, prise non française) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`).
- Prise de l'image 12 (floue, même défaut) : même greffe, puis flou gaussien de 2,2, parce que le mur est flou.
- Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.
- Image 7 : le motif blanc du décor chêne ressemble de loin à des traits. Il figure aussi sur la photo du fournisseur ; ce n'est pas du texte. Gardé.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- panneau de dossier en bois clair sur deux tubes blancs ;
- assise ronde blanche ;
- quatre pieds en acier blanc, anneau repose-pieds blanc.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-metal-blanc-dossier-bois-75-cm-lot-de-2` (`gid://shopify/Product/16403507216709`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
