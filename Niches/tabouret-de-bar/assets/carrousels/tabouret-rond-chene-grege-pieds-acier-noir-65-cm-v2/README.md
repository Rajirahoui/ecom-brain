---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar rond sans dossier, assise effet chêne grège (Ø 32 cm), quatre pieds en tube d'acier carré noir, repose-pieds en cadre, assise fixe à 65 cm — lot de 2 à monter"
fournisseur: "Temu 603805206811746"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rond à assise effet chêne grège, 65 cm

Nouveau produit N96 : la fiche existait dans le vault, pas sur la boutique. Même annonce Temu pour trois finitions (N94 noir, N95 bois vieilli, N96 chêne grège), trois fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n94_n96.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D26, cuisine en bois chaud, plan et crédence en travertin, îlot en noyer à lames verticales, lumière dorée du soir. Le chêne grège et le noir ressortent.
- Pichet en céramique crème avec des herbes sèches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/14`, tabourets chêne grège autour d'une table ;
- 2 : `galerie/13`, tabourets chêne grège dans un salon ;
- 3 : `galerie/12` recadrée, assises chêne grège ;
- 5 : `galerie/03`, cotes : 65,1 cm, Ø 32,1, 32,1 x 32,1 au sol, repose-pieds à 18,1 cm ;
- 6 : `galerie/12` recadrée, assise de près (macro).

**Cas particuliers :**
- **Assise** en panneau d'aggloméré décor bois : la fiche dit « effet bois », jamais « bois massif ».
- **Aucune photo sur fond blanc** chez le fournisseur : les références sont des photos en situation (décor ignoré).
- **Sans dossier**, rond : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N91, pour le métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds et sous le repose-pieds. Sol y = 1174, assise y = 95.
- **Cotes :** « 65 cm » (hauteur d'assise) et « Ø 32 cm » (assise), du fournisseur.
- **Avis** : carte sur l'image 12, avis réel de ce coloris (« Couleur café et noir » = chêne grège, 36,53 € et 264 lots comme la fiche ; Rosetta LEGGERI, 18-06-2026, 5 étoiles) : « Très bien ». Mots inchangés. La carte est posée en haut, sur les meubles hauts, loin des assises.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 pour les images 1 à 4 (le 25-11 après-midi). Puis quota des deux comptes : les images 6 à 12 ont été faites par le compte 1 à son retour, le soir du 25-11. Image 10 récupérée dans `generated_images` (Codex bloqué après la génération).

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise du fond de l'image 12 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 62,201,116,256, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`. Carte : `_travail/carte_avis.py`, y = 6.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde plate, assise effet chêne grège ;
- quatre pieds en tube d'acier carré noir mat, petit cadre sous l'assise ;
- repose-pieds en cadre carré, patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-rond-chene-grege-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417259946309`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
