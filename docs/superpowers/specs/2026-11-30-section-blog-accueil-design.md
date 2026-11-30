# Section blog sur l'accueil du tabouret de bar — conception (2026-11-30)

**Demande de Raji (30/11)** : « une section blog dans la page d'accueil, en dessous ». Plan validé le 30/11 (« ok »), avec mise en ligne directe autorisée (« tu peux mettre en ligne maintenant »).

## Pourquoi
Montrer les guides du blog aux visiteurs de l'accueil et donner à Google un lien depuis l'accueil vers chaque nouvel article publié par le robot (un par jour).

## Ce qui est construit
- Nouvelle section `tb-blog-accueil` sur l'accueil, placée après le texte SEO et avant la réassurance et la lettre.
- H2 sans lien, qui porte « tabouret de bar » : « Nos conseils pour choisir votre tabouret de bar ». Aucun texte entre le H2 et les cartes.
- Les 3 articles les plus récents de `blogs.actualites`, mis à jour tout seuls. Ceux déjà liés ailleurs sur l'accueil sont sautés (réglage texte, handles séparés par des virgules : `quelle-hauteur-de-tabouret-de-bar-choisir`, `...-pour-un-bar-de-90-cm`, `...-pour-un-bar-de-110-cm`).
- Carte : photo (non cliquable), date, titre en H3 (non cliquable), résumé tronqué, lien « Lire le guide › » (le seul lien de la carte).
- Bouton noir « Voir tous nos guides » sous les cartes, vers `/blogs/actualites`.
- 3 colonnes sur PC, une colonne sur mobile.

## Règles à tenir (mémoires de Raji)
Un seul H1 ; « tabouret de bar » dans chaque Hn ; aucun Hn cliquable ; aucun lien en double sur l'accueil ; CTA noirs ; aucun `[crochet]` ; aucun style en ligne.

## Approches écartées
- Articles choisis à la main dans l'éditeur : l'accueil ne suivrait pas le robot.
- Carte entièrement cliquable : le titre H3 deviendrait un lien, contraire à la règle des Hn non cliquables.

## Mise en ligne
Copie du thème MAIN `212593967429`, section + `templates/index.json` + CSS, aperçu PC et mobile vérifié, puis publication de la copie (accord de Raji du 30/11). L'ancien MAIN reste dans la bibliothèque pour revenir en arrière.
