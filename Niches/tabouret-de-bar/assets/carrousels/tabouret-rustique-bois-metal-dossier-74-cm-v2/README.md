---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel : assise ronde et dossier en panneau aspect bois vieilli, dossier sur une plaque de métal courbe, quatre pieds en métal noir, anneau repose-pieds à 33 cm, assise fixe à 74 cm — lot de 2"
fournisseur: "Temu 607485490518541"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel bois et métal, à dossier, 74 cm

Nouveau produit N13 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D18 « Marbre noir veiné ».
- Îlot blanc mat, plan en marbre noir veiné d'or, à 101 cm ; crédence assortie.
- Vase blanc de branches d'olivier séchées, plateau rond en pierre noire vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/11`, quatre tabourets à un îlot, sans personne ;
- 3 : `galerie/03`, deux tabourets, autre angle ;
- 5 : `galerie/06`, cotes ;
- 6 : `galerie/01`, recadrée sur l'assise et le dossier.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : cerclage riveté, pieds et anneau.
- **Hauteur fixe** : un panneau, « Assise fixe à 74 cm : pour un plan de 100 à 105 cm ».
- **Cotes :** 96 cm (hauteur totale), 74 cm (assise) et 34 cm (dossier), du fournisseur. Codex dessine un dossier un peu plus haut que la fiche ; la cote d'assise est posée sur l'assise réelle de l'image.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.
- Image 9 sortie du même côté que l'image 11. Le modèle est symétrique (assise ronde, plaque centrée) : elle est retournée en miroir. Avant : `_travail/09-trois-quarts-droite-avant-miroir.png`.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`) ; sur l'image 12, flou de 1,3 comme le mur. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise ronde et dossier en panneau aspect bois vieilli ;
- cerclage noir riveté sous l'assise ;
- plaque de métal courbe sous le dossier ;
- quatre pieds carrés noirs, anneau repose-pieds noir.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-industriel-bois-metal-dossier-74-cm-lot-de-2` (`gid://shopify/Product/16403510690117`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
