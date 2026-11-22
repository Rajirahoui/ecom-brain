---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours orange, haut dossier capitonné à boutons, clous argentés, anneau décoratif au dos, quatre pieds en bois massif noir avec traverses, assise fixe d'environ 66 cm — lot de 2"
fournisseur: "Temu 608863872983776"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours orange capitonné, pieds en bois

Nouveau produit N7 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11 « Blanc lumineux ».
- Îlot blanc minimal, plan blanc fin, à 92 cm ; parquet de chêne clair.
- Grand vase blanc de pampas séché, petit bol noir en grès vide.

**Références.** La fiche Temu n'a que 5 photos, toutes avec texte, personne ou extérieur. Elles ont été recadrées :
- 1 : `galerie/02`, tabouret de gauche, de trois-quarts face ;
- 2 : `galerie/02`, les deux tabourets. Le texte « Perfekt für Terrasse » a été remplacé par la couleur du sol.
- 3 : `galerie/04`, sous le titre (capitonnage et clous) ;
- 4 : `galerie/01`, tabouret de droite vu de dos, sans la femme (vraie vue arrière, anneau) ;
- 6 : `galerie/04`, bord cloué.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan de l'anneau.
- **Hauteur d'assise estimée** (environ 66 cm, la fiche ne donne que 103 cm au total) : un panneau, « Assise fixe d'environ 66 cm : pour un plan de 90 à 95 cm ».
- **Cotes :** seule la hauteur totale de 103 cm est tracée. Pas de photo de cotes ; l'encombrement de 60 × 50 cm ne dit pas quelle dimension est laquelle.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (trois trous) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`) ; sur l'image 12, flou de 1,1 comme le mur. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours orange vif, haut dossier capitonné à boutons, coins évasés ;
- clous argentés sur les côtés du dossier et le bas de l'assise ;
- anneau argenté au dos ;
- quatre pieds carrés en bois noir, traverses basses.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-velours-orange-capitonne-bois-lot-de-2` (`gid://shopify/Product/16403510100293`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
