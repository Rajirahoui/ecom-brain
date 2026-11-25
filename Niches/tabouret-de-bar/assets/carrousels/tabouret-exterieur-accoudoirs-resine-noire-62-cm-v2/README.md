---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar d'extérieur à accoudoirs en résine HDPE noire aspect bois, dossier en éventail à lattes, assise à lattes inclinée (62 cm à l'avant), repose-pieds à lattes — à l'unité"
fournisseur: "Temu 603602789749557"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar extérieur noir à accoudoirs, résine, 62 cm

Nouveau produit N69 : la fiche existait dans le vault, pas sur la boutique. C'est le même modèle que le B2 gris (`../tabouret-exterieur-accoudoirs-resine-grise-62-cm-v2/`), dont la description est reprise en noir. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D22, îlot arrondi en enduit beige et suspensions en rotin, toujours en intérieur. Le noir ressort.
- Cruche en grès avec du romarin, planche ronde en olivier vide.

**Références** :
- 1 : `galerie/03`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, deux tabourets en terrasse (décor ignoré) ;
- 3 : `galerie/03` recadrée, assise et accoudoirs ;
- 4 : vue de dos du B2 GRIS (`refs/4-dos-modele-gris-forme.jpg`), même modèle, pour la forme seulement ;
- 5 : `galerie/02`, cotes : 119, 62, 55, 70 x 85, repose-pieds 55 cm ;
- 6 : `galerie/03` recadrée, lattes du dossier (macro).

**Cas particuliers :**
- **Le nom de style** du fauteuil n'est jamais écrit : le texte dit « fauteuil de jardin à dossier en éventail » (en anglais dans les prompts).
- **Dos** d'après le gris : image 9 = dos, image 10 = gros plan du dos.
- **Assise inclinée**, à 62 cm à l'avant et 55 cm à l'arrière.
- **Guide** : script du B2 (`_travail/guide_hauteurs.py`). Il affiche « Assise fixe à 62 cm à l'avant : pour un plan de 85 à 90 cm ».
  - La bande près du sol passe de 40 à 80 px : l'ombre de sol laissait un trait entre les pieds.
  - Graines sous l'accoudoir, entre les pieds et sous la barre basse.
- **Cotes :** 119 cm (hauteur totale) et 62 cm (assise à l'avant), du fournisseur.
- **Vendu à l'unité**, mais l'image 1 montre deux tabourets, comme le B2.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex, le 25-11 : compte 1, puis compte 2 quand le compte 1 a atteint sa limite. Tout est passé au premier ou au deuxième essai.

**Retouches :**
- Prise de l'image 1 (point au centre, terre en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 210,269,255,313. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 50,343,96,395, puis un flou de 0,7. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- résine noire aspect bois, dossier en éventail de cinq lattes, larges accoudoirs plats ;
- assise à lattes inclinée, traverses basses, repose-pieds à lattes à l'avant, vis inox ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-exterieur-noir-accoudoirs-62-cm`, 12 images, `gid://shopify/Product/16413505126725`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
