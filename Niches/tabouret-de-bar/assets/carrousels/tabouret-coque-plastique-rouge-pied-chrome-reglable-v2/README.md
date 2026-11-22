---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque monobloc en polypropylène rouge, vérin, repose-pieds et socle rond chromés, assise réglable de 59 à 80 cm — lot de 2"
fournisseur: "Temu 603566550949622"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar coque rouge, pied chromé, réglable

Nouveau produit N11 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

⛔ **Pivot :** non montré, non écrit (règle de Raji).

**Décor :** D13 « Chêne clair et chevrons », choisi pour que le rouge ressorte.
- Îlot en chêne clair, plan blanc épais, à 92 cm ; parquet en chevrons.
- Pichet blanc de branches d'olivier, planche ronde en chêne clair vide.

**Références** (photos du fournisseur ; aucun avis, pas de photo de cotes) :
- 1 : `galerie/08`, deux tabourets sur fond blanc ;
- 2 : `galerie/01`, face ;
- 3 : `galerie/02`, profil ;
- 4 : `galerie/03`, vraie vue de trois-quarts arrière ;
- 6 : `galerie/04`, coque de près.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos.
- **Réglable de 59 à 80 cm** : le guide a deux panneaux.
  - Îlot d'environ 90 cm : assise de 60 à 65 cm.
  - Table haute d'environ 105 cm : assise de 75 à 80 cm.
  - Échelle : la fiche donne 84-104 cm au total pour 59-80 cm d'assise, donc un dossier qui dépasse l'assise d'environ 24,5 cm à toute hauteur ; le profil en est mesuré (assise vers 73 cm). Repose-pieds supposé fixe. Détail en tête de `_travail/guide_hauteurs.py`.
- **Cotes :** 84 à 104 cm (hauteur totale) et 59 à 80 cm (assise), de la fiche.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : conforme, laissée.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque monobloc rouge satinée, profil en S ;
- vérin chromé avec manette, repose-pieds en boucle, socle rond chromé avec la petite pièce rouge au pied de la colonne.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-rouge-coque-plastique-pied-chrome-lot-de-2` (`gid://shopify/Product/16403510526277`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
