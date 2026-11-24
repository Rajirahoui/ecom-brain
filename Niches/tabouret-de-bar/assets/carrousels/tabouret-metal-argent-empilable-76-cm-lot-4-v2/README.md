---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel empilable en acier argent brossé verni, sans dossier, assise carrée à poignée, quatre pieds pliés évasés, assise fixe à 76 cm — lot de 4"
fournisseur: "Temu 604059952058354"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel empilable en métal argent, 76 cm, lot de 4

Nouveau produit N25 : la fiche existait dans le vault, pas sur la boutique. Même dessin que le noir empilable 76 cm (`../tabouret-metal-noir-empilable-76-cm-lot-4-v2/`) : bloc produit, cadrages spéciaux (face par un pied, vue plongeante, profil sans bouts de barreaux) et guide repris. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19 « Brique et bleu nuit » (premier usage pour un nouveau produit).
- Pichet en émail blanc avec branches d'olivier, planche en bois foncé vide.

**Références** :
- 1 : `galerie/01`, quatre tabourets sur fond blanc (`detail/06` = même photo) ;
- 2 : `detail/05`, un tabouret de trois-quarts (lignes de cotes ignorées) ;
- 3 : `detail/02`, coin de l'assise de près ;
- 5 : `galerie/03`, cotes (31 / 31 / 76 / 31 / 43 / 43 cm) ;
- 6 : `detail/02`, matière.
- Photos client `avis-photos/003-*` : avis 1 étoile (rouille), pas utilisées.

**Cas particuliers :**
- **Sans dossier**, **pas de vue de dos** (piètement identique sur les quatre faces) : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : guide du noir empilable repris tel quel (`05-guide-hauteurs.png`, même silhouette, même 76 cm) : Table haute, plan de 100 à 105 cm.
- **Cotes :** 76 cm (assise) et 31 cm (barreau repose-pieds), du fournisseur. La base est de trois-quarts : les 31 cm de l'assise et les 43 cm au sol ne s'y lisent pas, pas tracés.
- **Avis** (image 12) : n° 2 de `refs/temu-604059952058354/avis.json`, 5 étoiles, coloris Argent. Texte d'origine : « Magnifiques ! / Reçus en moins d'une semaine et plus veaux qu'en photo 😍 ». Carte : « Magnifiques ! […] » (mot inchangé, coupé avant la livraison et la faute de frappe). Écartés : n° 1 (prix, autres sites), n° 3 (1 étoile, rouille), n° 4 (« Excellent », rien sur le produit), n° 5 à 7 (sans texte ou autre fiche). Carte posée sur la façade bleu nuit (y = 600).
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (allemande : broches et griffes) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 154,118,212,178). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 46,199,92,245. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- acier argent brossé verni, assise carrée à rebord roulé et poignée découpée ;
- quatre pieds pliés évasés, un barreau par face, trous estampés, patins noirs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-metal-argent-empilable-76-cm-lot-de-4`, 12 images, `gid://shopify/Product/16411584266565`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
