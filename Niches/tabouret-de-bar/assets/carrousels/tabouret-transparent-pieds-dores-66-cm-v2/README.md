---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque transparente avec dossier, quatre pieds en métal doré, anneau repose-pieds doré à 21,5 cm, assise fixe à 66 cm — lot de 2"
fournisseur: "Temu 606466761178192"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar transparent, pieds dorés, 66 cm

Nouveau produit N5 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D8 « Enduit arrondi et zellige vert ».
- Îlot aux angles arrondis en enduit blanc, plan en noyer, à 92 cm ; crédence en zellige vert bouteille.
- Petit bol en noyer vide, vase en verre de branches de cerisier blanc.

**Références :**
- 1 : `galerie/08`, recadrée sur le tabouret. L'encart hexagonal et ses traits ont été effacés en blanc, sans toucher la coque.
- 2 : `galerie/01`, deux tabourets devant un îlot ;
- 3 : `galerie/04`, deux tabourets de face ;
- 5 : `galerie/06`, cotes ;
- 6 : `galerie/10`, recadrée sur le dessous de la coque (cadre doré).

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds dorés et anneau.
- **Hauteur fixe** : un panneau, « Assise fixe à 66 cm : pour un plan de 90 à 96 cm ». Masque au seuil 6 : la coque transparente est fermée par ses bords et reste pleine.
- **Cotes :** 102 cm (hauteur totale), 66 cm (assise) et 41,5 cm (entre les pieds avant), du fournisseur.
- **Un seul avis, 1 étoile et négatif** : non utilisé ; l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (broches en haut et en bas) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`) ; sur l'image 12, flou de 1,3 comme le mur. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8 et 9 ramenées à 80 % ; l'image 11 était déjà à 78 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque monobloc transparente à dossier ;
- quatre pieds fuselés dorés, petit cadre doré sous la coque ;
- anneau repose-pieds doré, patins noirs.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-transparent-pieds-dores-66-cm-lot-de-2` (`gid://shopify/Product/16403508855109`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
