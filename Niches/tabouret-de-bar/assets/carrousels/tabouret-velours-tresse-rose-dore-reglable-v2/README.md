---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours rose, dossier en bandeau de velours tressé sur cadre doré, vérin, repose-pieds et socle rond dorés, assise réglable de 61,5 à 82,5 cm — lot de 2"
fournisseur: "Temu 601099979264347"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rose en velours tressé, pied doré, réglable

Nouveau produit N53 : la fiche existait dans le vault, pas sur la boutique. Coloris Rose. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D2 « Tasseaux noyer et travertin » (le rose et le doré ressortent sur le noyer).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** (photos roses ; le même modèle existe en noir, crème et gris) :
- 1 : `galerie/07`, deux tabourets roses sur fond blanc (`galerie/14` = même photo) ;
- 2 : `galerie/10`, trois tabourets roses en situation ;
- 3 : `galerie/04` côté gauche, même modèle en crème, pour la forme seulement (cotes ignorées) ;
- 5 : `galerie/04`, cotes (83-104 cm, 61,5-82,5 cm, dossier 24,5 cm, assise 48 x 37,5 cm, socle 41,5 cm) ;
- 6 : `galerie/07` recadrée sur le dossier tressé (macro).

**Cas particuliers :**
- **Pas de vue de dos propre** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan de la colonne, du repose-pieds et du socle.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 61,5 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 61,5 à 82,5 cm : il convient aux deux. » Script repris du N50 (`_travail/guide_hauteurs.py`). Échelle prise sur le dossier (21,5 cm au-dessus de l'assise, d'après 83-104 / 61,5-82,5 cm).
- **Cotes :** « 83 à 104 cm » (hauteur totale) et « 61,5 à 82,5 cm » (assise), du fournisseur.
- **Avis** (image 12) : n° 3 de `refs/avis-temu-601099979264347.json`, 5 étoiles, coloris Rose. Texte entier, mots inchangés, sur les deux lignes du client : « Honnêtement magnifiques / Comme sur la photo ». Écartés :
  - n° 14 (rose : « belle couleur. le colis semble complet. », plus faible) ;
  - n° 28 (1 étoile, vérins manquants, espagnol) ;
  - les avis des autres coloris, les avis étrangers et les avis sans texte.

  Carte (`_travail/carte_avis.py`) posée sur la façade de l'îlot (y = 640).
- **Avis négatifs** de l'annonce à surveiller (fiche, `a_valider`) : vérin manquant, manette qui flotte, doré qui s'écaille.
- **Pivot** annoncé par le fournisseur : ni montré ni écrit (règle de Raji).
- La petite pièce métallique au fond de l'assise est la fixation du dossier, visible aussi chez le fournisseur : ce n'est pas une étiquette.

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite). Tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota). La 1re mise en file a échoué : les dossiers avaient disparu pendant un rebase de la synchro git. Ils ont été restaurés puis remis en file.

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 120,132,165,180). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 201,256,243,298, puis flou de 0,5. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours rose, dossier en grosses tresses porté par un cadre doré, assise épaisse ;
- colonne, manette, repose-pieds en demi-anneau et socle rond dorés ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-rose-velours-tresse-dore-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16412192276805`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
