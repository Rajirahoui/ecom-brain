---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar bistro : haut dossier droit et assise épaisse en simili cuir noir, quatre pieds en bois massif teinté noir avec traverses, assise fixe à 75 cm — lot de 2"
fournisseur: "Temu 601099657799116"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bistro bois et simili cuir noir, 75 cm

Nouveau produit N15 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21 « Vert forêt laqué ».
- Îlot en lattes de chêne, plan en pierre claire, à 101 cm ; meubles laqués vert forêt, crédence en marbre clair.
- Pichet blanc d'eucalyptus, planche ronde en chêne vide.

**Références** (photos du fournisseur) :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/07`, un tabouret contre un comptoir ;
- 3 : `galerie/02`, deux tabourets de face ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/01`, recadrée sur le dossier et l'assise.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds et traverses.
- **Hauteur fixe** : un panneau, « Assise fixe à 75 cm : pour un plan de 100 à 105 cm ».
- **Cotes :** 110 cm (hauteur totale), 75 cm (assise) et 41 cm (entre les pieds avant), du fournisseur.
- **Image 12 = avis réel** : n° 4 de `refs/temu-601099657799116/avis.json`, 5 étoiles, coloris Noir, 16 févr. 2026. Texte d'origine : « vraiment super qualité je suis étonnée ». La carte porte « « Vraiment super qualité je suis étonnée » » : mots inchangés, seule la majuscule initiale est ajoutée. Les autres avis du coloris Noir parlent du prix (n° 3), de la livraison (n° 2) ou sont négatifs. Script : `_travail/carte_avis.py`.

**Moteur :** Codex compte 2, tout au premier essai.
- Image 9 sortie du même côté que l'image 11. Le modèle est symétrique : elle est retournée en miroir. Avant : `_travail/09-trois-quarts-droite-avant-miroir.png`.

**Retouches :**
- Prise de l'image 1 (prise allemande) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 1,4. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : conforme, laissée.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- simili cuir noir, haut dossier droit, assise épaisse ;
- quatre pieds carrés en bois noir, traverses basses.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-bistro-bois-simili-cuir-noir-75-cm-lot-de-2` (`gid://shopify/Product/16403525632325`), 12 images.
- Vérifié à la création : statut DRAFT, 12 médias.
