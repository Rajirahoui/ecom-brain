---
type: decision
niche: "Tabouret de bar"
created: 2026-11-17
tags: [ecom, design, panier]
---

# Panier et effets, d'après Maison Pavane

## La demande

Le 2026-11-16, Raji a demandé de reprendre exactement les couleurs de maisonpavane.com, surtout pour le header et les boutons du panier. Il voulait aussi le même panier qu'eux, avec les mêmes transitions et les mêmes effets.

Toutes les valeurs ci-dessous ont été relevées sur leur site le 2026-11-16, dans un Chrome sans fenêtre. Elles viennent des styles calculés, de leur `theme.css` et de leur `theme.js` (thème Sleek 2.4.0). Aucune n'est devinée. Comparaison en images :
- `screenshots/panier-pavane-vs-nous-2026-11-17.jpg`
- `screenshots/page-panier-pavane-vs-nous-2026-11-17.jpg`

## Décision sur les couleurs

Les couleurs de Pavane s'appliquent à tout le site, pas seulement au header et au panier. Avec deux palettes, le bouton « Ajouter au panier » de la fiche (`#171717`) n'irait pas avec ceux du panier (`#281C12`).

Cette décision remplace la palette A choisie le 2026-11-11. Les variables sont écrasées dans `assets/tb-pavane.css`. `tb-tokens` n'est pas touché.

| Rôle | Avant (palette A) | Maintenant (Pavane) |
|---|---|---|
| Texte, header, boutons, pied de page | `#171717` | `#281C12` |
| Fonds crème | `#F2F1E7` | `#F3EFEB` |
| Texte secondaire | `rgba(23,23,23,.62)` | `#78706A` |
| Bordures | `rgba(23,23,23,.16)` | `#CFC8C4` |
| Bandeau d'annonce | `#171717` | `#202020` |
| Point du panier dans le header | chiffre sur fond noir | point de 7 px, `#93907D` |

## Ce qui est copié

- **Panier latéral** :
  - tiroir de 460 px qui glisse en 0,6 s `cubic-bezier(.7,0,.2,1)` ;
  - voile `rgba(40,28,18,.5)` qui apparaît en 0,8 s, curseur loupe ;
  - croix qui fait un demi-tour au survol ;
  - contenu : « Votre panier • », les articles (photo, titre, prix, croix, sélecteur − 1 +), « Ajouter un code de réduction » (fenêtre qui monte du bas), Total estimé, « Livraison à domicile offerte », Voir le panier / Procéder au paiement, 4 réassurances ;
  - panier vide : message et 4 collections.
- **Ajout au panier** : on reste sur la page. Une roue de chargement tourne dans le bouton (1,4 s), puis le tiroir s'ouvre. La barre d'achat collante fait pareil.
- **Page panier `/cart`** : même dessin que la leur. Avant, c'était la page d'Horizon, avec le titre « Cart » en anglais.
- **Boutons** : au survol, deux couches balaient de gauche à droite en 0,3 s `cubic-bezier(.75,0,.125,1)`, la seconde décalée de 0,175 s. Bouton foncé : la couche est blanche. Bouton clair : une couche `#6E4D32`, puis une couche `#281C12`.
- **Header** : toujours collé en haut. Dès qu'on défile, une ombre `0 4px 18px rgba(40,28,18,.1)` apparaît. Le bandeau, lui, part avec la page.
- **Menu** :
  - liens soulignés de gauche à droite (0,5 s) ;
  - méga-menu : la page s'assombrit et les colonnes arrivent de la droite une par une (1,5 s, 0,25 s puis 0,1 s par colonne) ;
  - menu mobile : il glisse depuis la gauche.
- **Apparition au défilement** :
  - titres et boutons montent de 25 px en 0,5 s ;
  - cartes et tuiles montent de 35 px, avec 0,1 s entre deux ;
  - photos : de 102 % à 100 % en 1 s ;
  - seul ce qui est sous l'écran au chargement est animé, donc la grande photo n'est jamais masquée.
- **Cartes produits** : au survol, la 2e photo apparaît en fondu avec un zoom de 1,08 à 1. **Tuiles** : zoom de 1,08.
- **Accordéons** : la barre verticale du + pivote de 270° et le contenu s'ouvre en 0,5 s.
- **Bandeau** : on peut mettre plusieurs messages, séparés par `|` dans le réglage. Ils défilent toutes les 5 s, avec une pause au survol.
- **Réduire les animations** : quand le visiteur l'a activé, tout s'arrête.

## Ce qui n'est pas copié, exprès

- Leurs promesses (« Retours gratuits 60 jours », « Service client français »). Les réassurances du panier reprennent celles de notre fiche : Livraison offerte, 14 jours pour changer d'avis, Une vraie personne répond, Garantie légale 2 ans.
- La date de livraison par article : le délai du fournisseur n'est pas encore fixé.
- Leur logo, leurs textes et leurs photos.

## Fichiers

Tous dans `theme-src/manuel/`, puis copiés par `_Scripts/tb_theme_build.py` :
- `assets/tb-pavane.css` et `assets/tb-pavane.js`
- `sections/tb-panier.liquid` et `sections/tb-panier-page.liquid`
- `snippets/tb-panier-*.liquid`
- `templates/cart.json`
- modifiés : `layout/tb.liquid` et `sections/tb-header.liquid`

Mise en ligne : pousser **seulement ces fichiers**, pas un `--push` complet. Le `--push` réécrit `templates/index.json`, qui a des réglages faits dans l'éditeur.

## Tests (2026-11-17, copie « TEST panier Pavane » 211596411205)

Tous les contrôles ont été faits sur ordinateur (1440 px) et sur mobile (390 px), sans aucune erreur JavaScript :
- ajout depuis la fiche et depuis la barre collante ;
- + / −, suppression, panier vide ;
- code faux refusé, avec message ;
- fermeture par la croix, par le voile et par Échap ;
- clavier gardé dans le panier ;
- méga-menu, ombre du header, apparitions, accordéons ;
- aucun débordement horizontal, aucune erreur Liquid.
