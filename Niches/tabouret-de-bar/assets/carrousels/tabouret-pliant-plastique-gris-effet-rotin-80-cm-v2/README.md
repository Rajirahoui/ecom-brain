---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant sans dossier, assise ronde en plastique gris effet rotin avec poignée, pieds croisés en acier gris, deux barres repose-pieds, assise fixe à 80 cm — lot de 2"
fournisseur: "Temu 604041161595902"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar pliant en plastique gris effet rotin, 80 cm

Nouveau produit N70 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D26, cuisine en bois chaud avec plan et crédence en travertin, îlot en noyer, lumière du soir. Toujours en intérieur. Le gris ressort.
- Cruche en grès foncé avec des herbes sèches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/10`, un tabouret sur fond blanc ;
- 3 : `galerie/06`, moitié gauche, presque de profil, déplié ;
- 5 : `galerie/04`, cotes : 80 cm, 45 x 34 cm ;
- 6 : `galerie/08`, tressage et poignée de près (macro).
- `galerie/11` (logo de la marque) : jamais utilisée. Les photos en jardin et en terrasse avec des personnes ne sont pas jointes.
- Certains JPEG du fournisseur sont tronqués : ils ont été lus avec `ImageFile.LOAD_TRUNCATED_IMAGES`.

**Cas particuliers :**
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 105 à 110 cm, fiche) avec la phrase « Assise fixe à 80 cm : pour un plan de 105 à 110 cm. »
  - Script repris du N59, pliant à pieds en X (`_travail/guide_hauteurs.py`).
  - Près du sol, le test est « min < 205 » : les tubes gris sont peu saturés.
  - Graines dans les triangles du X et sous la barre.
- **Cotes :** 80 cm (assise), du fournisseur.
- **Quantité** : la variante Temu dit « 1 », le titre et le texte disent lot de 2. À vérifier au panier (voir la fiche, `a_valider`).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite).

**Retouches :**
- Prise de l'image 1 (sans terre) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1003,109,1053,163. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 1124,65,1182,123, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- assise ronde en plastique gris tressé avec poignée découpée ;
- pieds croisés en X en tubes gris, deux barres repose-pieds basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-plastique-gris-effet-rotin-pliant-80-cm-lot-de-2`, 12 images, `gid://shopify/Product/16413541925189`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
