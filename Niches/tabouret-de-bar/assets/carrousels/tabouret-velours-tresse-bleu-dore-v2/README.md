---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours bleu roi, dossier tressé en demi-lune, assise ronde cerclée d'or, vérin, repose-pieds et socle dorés, assise réglable de 56 à 77 cm — lot de 2"
fournisseur: "Temu 604165178808964 (coloris « BLU »)"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours tressé bleu, pied doré

Brouillon B9 de `../_production-v2.md`. Prompts : `_travail/ecrire_prompts.py`.

⛔ **Pivot :** la fiche Temu annonce une rotation à 360°. Elle n'est ni montrée ni écrite, conformément à la règle de Raji.

**Décor :** D3 « Bois cannelé miel ».
- Îlot en chêne cannelé, plan en quartz blanc.
- Planches à découper, théière blanche, fougère en pot.

**Références :**
- 1 : `galerie/14`, deux tabourets bleus sur fond blanc ;
- 2 : photo client de l'avis n° 11, coloris BLU, vue de dessus (vraie couleur) ;
- 3 : `galerie/02`, vérin et repose-pieds dorés ;
- 5 : `galerie/05`, cotes ;
- 6 : recadrage de la photo client (velours et cerclage doré).

⚠ **Erreur de référence corrigée en cours de route (22-11) :** `refs/1` contenait `galerie/13` (velours vert, main et texte italien) au lieu de `galerie/14`. Les images 1 et 2 ont été faites avec. Elles sont sorties bleues et fidèles, et sont gardées. Les images 3 à 12 ont été faites avec la bonne référence. L'ancienne est dans `_travail/ref1-erreur-galerie13-vert.jpg`.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : vérin, manette, repose-pieds et socle dorés.
- **Réglable de 56 à 77 cm** : le guide a deux panneaux.
  - Îlot d'environ 90 cm : assise de 60 à 65 cm.
  - Table haute d'environ 102 cm : assise de 72 à 77 cm.
  - Échelle prise sur le cerclage de l'assise (40 cm). Détail en tête de `_travail/guide_hauteurs.py`.
  - Sous-titres des bandeaux en 24 au lieu de 26 : « Table haute » et « plan d'environ 102 cm » ne laissaient que 12 px.
- **Cotes :** 81 à 102 cm (hauteur totale), 56 à 77 cm (assise) et 39 cm (socle), du fournisseur. Pas de « Ø ». Le 40 cm de l'assise n'est pas tracé : le dossier, plus large, l'aurait rendu trompeur.
- **Aucun avis français** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.
- Image 8 sortie en portrait (1024 × 1536) : remise sur une toile carrée de 1254 px, tabouret à 80 % de la hauteur. Brut : `_travail/08-face-brut-portrait-1024x1536.png`.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (points en haut et en bas, prise non française) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours bleu roi ;
- dossier en bandes tressées, en demi-lune, sur un cadre doré à deux montants terminés par une boule ;
- assise ronde cerclée d'or ;
- vérin doré avec manette, anneau repose-pieds et socle rond dorés.

## Sur la fiche Shopify (2026-11-22)

- 12 images sur `tabouret-de-bar-velours-bleu-tresse-dore-lot-de-2` (`gid://shopify/Product/16373668675909`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
