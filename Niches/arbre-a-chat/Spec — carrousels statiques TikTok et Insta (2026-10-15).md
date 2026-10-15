---
type: spec
title: Carrousels statiques organiques TikTok et Instagram
niche: arbre-a-chat
etape: 9 (lancement, organique)
created: 2026-10-15
tags: [ecom, organique, tiktok, instagram, carrousel, teardown, arbre-a-chat]
---

# Spec : carrousels statiques organiques, TikTok et Instagram

Validée par Raji le 2026-10-15. Flora est résilié (actif jusqu'au 10/11) : on démarre l'organique sur @chatelierss (TikTok, Instagram) avec des statiques, sans budget média.

## 1. Décisions

| Sujet | Choix |
|---|---|
| Produits | Chateliers seul |
| Concurrents | FR (catium, chezchat, arbresauxchats, griffedamour) et international (comptes US/UK de meuble pour chat) |
| Format | Carrousel en mode photo, 4 à 8 slides, texte incrusté |
| Rythme | 1 post par jour, lot de 14 (deux semaines) |
| Publication | Raji, depuis son téléphone. Rien n'est posté par Claude |

## 2. Ce qu'on reprend, ce qu'on ne reprend pas

On reprend des concurrents l'**angle**, l'**accroche de la slide 1**, l'**enchaînement des slides** et la **structure de la légende**. On ne recopie jamais leurs phrases : parasitisme et droit d'auteur, et leur texte décrit leur produit, pas le nôtre (gate HALAL, description vraie). Chaque texte est réécrit avec nos données réelles (cotes, matières, délais, prix) et cite le concurrent source dans le planning.

## 3. Teardown

- Sources : TikTok Creative Center (Top Ads, animaux, FR et US), bibliothèque publicitaire Meta, TrendTrack par l'interface gratuite, recherche TikTok « arbre à chat » et « cat tree » en mode photo.
- Cible : 30 à 40 créas statiques ou carrousels. Le relevé vidéo du 10/10 (`Spec — vidéo Reels « une journée en hauteur » (2026-10-10)` § 1) sert de point de départ pour les angles.
- Relevé par créa : compte, lien, format, nombre de slides, accroche slide 1, angle, enchaînement, légende, appel à l'action, engagement visible, conformité (femme, fausse urgence, faux chiffre).
- Livrable : `Teardown — créas statiques TikTok (2026-10-15).md` dans ce dossier, captures dans `refs/teardown-statiques/`. Dépôt passif d'une synthèse dans le wiki.

## 4. Planning des 14 posts

Une fiche par post : jour, angle et concurrent source, produit, texte de chaque slide, légende, hashtags, champ du [[BRIEF NICHE]] appliqué. Un angle ne revient pas deux jours de suite.

## 5. Production

- Gabarit HTML par type de slide (accroche, bénéfice, preuve, comparatif, appel à l'action), rendu en PNG par Chrome headless : 1080 × 1920 pour TikTok, 1080 × 1350 pour Instagram, même source.
- Images : photos et carrousels produit déjà dans le vault, photos d'avis fournisseur vérifiées (article et cadre), mises en scène via la recette carrousel img2img ChatGPT quand il en manque.
- Polices et couleurs du store (BRIEF § 7).
- Sortie : `statiques/sortie/J01/` à `J14/`, JPEG numérotés par format, `legende.txt`, et une planche par jour pour la relecture.

## 6. Garde-fous

- HALAL : aucune femme, aucun chiffre ni avis inventé, aucune fausse urgence ; une promo seulement si elle est réelle et datée.
- Copy : zéro tiret cadratin, phrases courtes, données fournisseur réelles.
- Contrôle visuel de chaque PNG aux deux formats (texte coupé, zone d'interface TikTok en bas et à droite).
- Raji valide le lot avant toute publication.
