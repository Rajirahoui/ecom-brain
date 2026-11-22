---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert, coque à couture courbe, petites oreilles à l'avant de l'assise, vérin, anneau repose-pieds et socle rond chromés, assise réglable de 61 à 82 cm — lot de 2"
fournisseur: "Temu 604116306726411"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours vert, pied chromé, réglable

Nouveau produit N8 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D12 « Blanc et trois globes ».
- Îlot en chêne clair, plan blanc épais, à 92 cm, trois suspensions globes plissées.
- Pichet blanc d'anémones blanches, plateau rond en chêne clair vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/03`, face ;
- 3 : `galerie/04`, profil ;
- 4 : `galerie/06`, vraie vue de dos ;
- 5 : `galerie/02`, cotes ;
- 6 : `galerie/07`, velours et couture.
- La petite étiquette noire cousue sur le côté (photo `galerie/08`, marque) n'est pas montrée ; l'étiquette noire sans texte qui reste sur l'image 2 vient de la photo du fournisseur.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos.
- **Réglable de 61 à 82 cm** : le guide a deux panneaux.
  - Îlot d'environ 90 cm : assise de 61 à 65 cm.
  - Table haute d'environ 105 cm : assise de 75 à 80 cm.
  - Le profil montre le vérin en bas ; l'échelle en est tirée (61 cm d'assise, 83 cm au total, proche des 85 cm du fournisseur). Repose-pieds supposé fixe : la colonne est rallongée au-dessus de lui. Détail en tête de `_travail/guide_hauteurs.py`.
- **Cotes :** 85 à 106 cm (hauteur totale), 61 à 82 cm (assise) et 45 cm (dossier), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2.
- Image 4, 1er essai : la matière ressemblait à du cuir froissé. Refaite avec une consigne « velours » ajoutée à la fin de `prompts/04-macro-velours-vert.txt`. Ancien essai : `_travail/04-macro-velours-vert-essai1-aspect-cuir.png`. ⚠ Cette consigne est dans le prompt, pas dans `config.json`.

**Retouches :**
- Prise de l'image 1 : conforme, laissée.
- Prise de l'image 12 (trou en bas, marque au centre) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours vert émeraude ;
- dossier à couture courbe en travers, petites oreilles évasées à l'avant de l'assise ;
- vérin chromé avec manette, anneau repose-pieds et socle rond chromés.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-velours-vert-pied-chrome-reglable-lot-de-2` (`gid://shopify/Product/16403510362437`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
