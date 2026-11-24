---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en pin massif laqué blanc, sans dossier, assise carrée en panneau finition chêne doré, quatre pieds droits, barreaux repose-pieds, assise fixe à 80 cm — à l'unité"
fournisseur: "Temu 608990037665220"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois blanc, assise effet chêne, 80 cm

Nouveau produit N32 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Titre** changé le 24-11 : « Tabouret de bar en bois blanc, assise effet chêne, 80 cm — à l'unité » (avant : « en pin blanc »). `tb_produits` refusait le titre, qui ne portait pas le mot « bois » de sa collection `tabouret-de-bar-blanc-et-bois` (règle de Raji du 15-11). Le titre SEO (« Tabouret de bar blanc et bois, assise à 80 cm ») n'a pas changé.

**Décor :** D9 « Chêne vieilli et mosaïque anthracite ».
- Pichet en céramique blanche avec branches d'olivier, planche ronde en chêne vide.

**Références** (seulement quatre photos chez le fournisseur) :
- 1 : `galerie/01`, trois-quarts (`detail/01` = même photo) ;
- 2 : `galerie/04`, face ;
- 3 : `galerie/03`, trois-quarts depuis l'autre côté ;
- 6 : `galerie/02`, décor chêne de l'assise.

**Cas particuliers :**
- **Sans dossier**, **pas de vue de dos** (piètement identique de tous côtés) : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau, Bar (plan de 105 à 110 cm), « Assise fixe à 80 cm : pour un plan de 105 à 110 cm. » Guide copié de la coque blanche N29 ; pieds blancs sur fond blanc : seuil 10 et, près du sol, seulement les colonnes des pieds (l'ombre grise entre les pieds passait sinon).
- **Cotes :** 80 cm seulement (les 32 x 32 cm de l'assise ne se lisent pas sur une base de trois-quarts).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Matière** : assise en panneau finition chêne (pas du chêne massif), piètement en pin massif (fiche, `a_valider`).

**Moteur :** Codex compte 2, le 24-11 (images 1 et 2 au 2e essai, après le refus du compte 1 à sa limite de 5 h).

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 396,122,455,181). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (floue, douteuse) : même greffe, boîte 90,89,151,152, puis flou de 1,6 comme le fond. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise carrée effet chêne doré, piètement en bois laqué blanc, pieds droits ;
- ceinture sous l'assise, barreaux à deux hauteurs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-pin-blanc-assise-chene-80-cm`, 12 images, `gid://shopify/Product/16411682996549`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
