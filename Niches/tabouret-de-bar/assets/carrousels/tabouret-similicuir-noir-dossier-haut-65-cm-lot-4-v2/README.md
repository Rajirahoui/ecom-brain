---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en similicuir noir, dossier haut à surpiqûres horizontales, pieds fins en métal noir, repose-pieds en H, assise fixe à 65 cm — lot de 4"
fournisseur: "Temu 608866557367536"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar noir en similicuir à dossier haut, 65 cm

Nouveau produit N65 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16, îlot bleu ciel cannelé et marbre blanc. Le noir ressort.
- Pichet en céramique blanche avec des roses blanches, coupe en verre de pommes vertes.

**Références** :
- 1 : `galerie/04`, trois-quarts sur fond blanc ;
- 2 : `galerie/03`, de face ;
- 3 : `galerie/02`, quatre tabourets ;
- 4 : `galerie/05`, trois-quarts arrière (vraie vue de dos) ;
- 5 : `galerie/03`. Il n'y a pas de schéma : les cotes, 100 cm et 65 cm, viennent du texte du fournisseur ;
- 6 : `galerie/06`, assise de près (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos (dossier lisse).
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N62, pour les pieds en métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, au-dessus et au-dessous de la barre.
- **Cotes :** 100 cm (hauteur totale) et 65 cm (assise), toutes deux du texte fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque et nom de modèle** de l'annonce : jamais cités.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 2, 3, 6 et 10 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (point au centre, marques sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 312,166,365,218. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- similicuir noir satiné, dossier haut et droit à surpiqûres horizontales, dos lisse ;
- assise surpiquée, quatre pieds fins noirs, repose-pieds en H ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-noir-similicuir-dossier-65-cm-lot-de-4`, 12 images, `gid://shopify/Product/16412820767045`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
