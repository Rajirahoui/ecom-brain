---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar rond sans dossier, assise effet bois vieilli (Ø 32 cm), quatre pieds en tube d'acier carré noir, repose-pieds en cadre, assise fixe à 65 cm — lot de 2 à monter"
fournisseur: "Temu 603805206811746"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rond à assise effet bois vieilli, 65 cm

Nouveau produit N95 : la fiche existait dans le vault, pas sur la boutique. Même annonce Temu pour trois finitions (N94 noir, N95 bois vieilli, N96 chêne grège), trois fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n94_n96.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24, îlot en pierre grise brute à plan assorti, mur à tasseaux verticaux de chêne, sol en pierre claire. Le bois vieilli et le noir ressortent.
- Pichet en céramique blanche avec des brins d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/08`, deux tabourets bois vieilli devant un îlot ;
- 2 : `galerie/04`, deux tabourets bois vieilli dans une cuisine ;
- 3 : `detail/06`, deux tabourets bois vieilli ;
- 5 : `galerie/03`, cotes : 65,1 cm, Ø 32,1, 32,1 x 32,1 au sol, repose-pieds à 18,1 cm ;
- 6 : `galerie/08` recadrée, assise de près (macro). `galerie/10` (une table ronde du même décor) : écartée.

**Cas particuliers :**
- **Assise** en panneau d'aggloméré décor bois : la fiche dit « effet bois », jamais « bois massif ».
- **Aucune photo sur fond blanc** chez le fournisseur : les références sont des photos en situation (décor ignoré).
- **Sans dossier**, rond : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N91, pour le métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds et sous le repose-pieds. Sol y = 1182, assise y = 92.
- **Cotes :** « 65 cm » (hauteur d'assise) et « Ø 32 cm » (assise), du fournisseur.
- **Avis** : carte sur l'image 12, avis réel de ce coloris (« couleur vintage » = bois vieilli, 660 lots comme la fiche ; sy***rt, 13-11-2026, 5 étoiles) : « Parfait, bon rapport qualité prix, montage très facile. Emballage soigné. Très satisfaite du produit. » Mots inchangés ; seul l'accent de « Trés » a été corrigé. La carte, sur trois lignes, est posée en haut, sur le mur (posée au milieu, elle touchait le bord des deux assises).
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (légères marques sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1053,128,1125,200. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (prise allemande à clips) : même greffe, boîte 1101,161,1156,217, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`. Carte : `_travail/carte_avis.py`, y = 6.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde plate, assise effet bois vieilli ;
- quatre pieds en tube d'acier carré noir mat, petit cadre sous l'assise ;
- repose-pieds en cadre carré, patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-rond-bois-vieilli-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16416104120645`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
