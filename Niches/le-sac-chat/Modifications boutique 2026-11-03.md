---
type: journal-boutique
niche: le-sac-chat
date: 2026-11-03
---

# Modifications boutique 2026-11-03

## Montant économisé sur les produits de la page d'accueil

Ordre de Raji, suite au retour vidéo de Ramzi (point 8 de `Audit Ramzi 2026-10-28/Retour vidéo Ramzi — page d'accueil (2026-11-03).md`).

- `sections/grille-produit.liquid` (utilisée seulement par `templates/index.json` : « Nos sacs bestsellers » et « Pour les grands chats ») : une ligne « Économisez X € » sous le prix, quand l'écart entre le prix barré et le prix fait au moins 10 €. Montant = prix barré affiché moins prix affiché, au format monétaire de la boutique.
- Couleur : le violet foncé déjà utilisé par le bouton au survol (`btn_hover_color`, #2e2b55). Aucune nouvelle couleur.
- Poussé sur le thème en ligne (194385117524). Relu sur la page : 8 produits sur 8 affichent la ligne (17,50 €, 25,00 € ou 15,00 €), aucune erreur Liquid, rendu vérifié en capture ordinateur et mobile.
- Prix barrés et bannière -20 % non touchés.
- Retour arrière : `outils-boutique/sauvegardes-2026-11-03/theme-avant-economise/sections/grille-produit.liquid`.

## Corrections Ramzi validées par Raji (page d'accueil)

Réponses de Raji : 1, 2, 3, 6, 7, 9, 10, 11, 12, 13, 14 oui ; 4 et 8 non ; 5 plus tard. Plan : `PLAN corrections Ramzi accueil 2026-11-03.md`. Texte SEO du bas non touché.

- **Hero** (`sections/herodepro.liquid`, `templates/index.json`) : sous-titre « Du chaton au gros chat ». Le H1 « Sac de transport pour chat » est maintenant le titre visible : même texte qu'avant, même rendu, plus de H1 caché. Les étoiles 4.8 sont un bouton qui fait défiler jusqu'aux avis (`#avis`), sans changer de page. Le badge « Livraison gratuite » et les étoiles sont moins hauts (marges 25 → 15 px, mobile 20 → 10 px : le réglage n'accepte que des pas de 5).
- **Avis** (`sections/testimonials.liquid`) : ancre `id="avis"`, titres des avis en `<p>` au lieu de `<h4>`.
- **Cartes produits** (`sections/grille-produit.liquid`) : un seul lien par carte, qui englobe toute la carte. Bouton « Voir le sac ».
- **Blog** (`snippets/article-card.liquid`) : un seul titre et un seul lien par article. Le doublon était caché par le CSS de Dawn. Vaut aussi pour la page du blog : 48 articles, 48 liens au lieu de 96.
- **Ordre** : « Pour les grands chats (7-10 kg) » est remonté entre « Confort et ventilation » et « Le meilleur sac… ».
- **Bloc « Le meilleur sac… »** : surtitre « NOTRE HISTOIRE », bouton en contour violet (#2e2b55) pour ne plus ressembler aux boutons des collections.
- **Bouton du bloc grand chat** → `/collections/sac-de-transport-pour-chat-xxl`.
- **Bouton du bloc confort** → `/collections/tous-nos-sacs`. La collection extensible était déjà liée par sa carte, et la règle est d'un lien par page. Le texte du bloc n'est pas touché (point 8 refusé).
- **Quiz** : « Voir ce sac » n'a plus de lien vers l'accueil avant la réponse. Le titre du résultat (un H3 vide) devient un `<p>`.
- **Panier vide** (`snippets/cart-drawer.liquid`, `sections/main-cart-items.liquid`) : « Continuer les achats » → `/collections/tous-nos-sacs` au lieu de `/collections/all`.
- **Cartes collections** (`sections/carrousel-sacs.liquid`) : correction d'un bug qui écrivait « center center » en texte après chaque image. Ajout de `sizes`, pour que le navigateur charge l'image en 300-600 px au lieu de 800.
- **Images « 2 chats » et « Caisse »** : originaux recompressés (776 Ko → 63 Ko, 439 Ko → 31 Ko), même texte alternatif. À savoir : Chrome recevait déjà 25 à 68 Ko en WebP. Le « 779 Ko » de l'extension de Ramzi est le PNG que Shopify envoie aux outils qui ne demandent pas le WebP, et ce PNG reste lourd (même nombre de pixels).

Vérification : `outils-boutique/verif_accueil.py` passe sur la page en ligne (et donne 27 échecs sur la page d'avant). Clic réel sur les étoiles : la page descend jusqu'aux avis. Captures ordinateur et mobile vérifiées. Pages collection, blog, panier et produit sans erreur Liquid.

Liens encore en double, tous à cause du texte SEO (question en attente) : `sac-a-dos-pour-chat` (hero + texte), `sac-de-transport-pour-chat-xxl` (bloc grand chat + texte), `sac-transport-chat-extensible` (carte + texte).

Retour arrière : `outils-boutique/sauvegardes-2026-11-03/theme-avant-ramzi/` (les 8 fichiers du thème et les 2 images d'origine).

### Correction après relecture

- `sections/grille-produit.liquid` : depuis que la carte entière est un lien, glisser à la souris ne faisait plus défiler les produits (le navigateur déplaçait le lien). Ajout de `draggable="false"` sur la carte et l'image. Un glissé n'ouvre plus la fiche, un clic simple l'ouvre toujours. Testé : glissé de 300 px → la grille défile de 349 px, on reste sur la page, le clic ouvre la fiche.
- Retour arrière de ce seul correctif : `outils-boutique/sauvegardes-2026-11-03/theme-avant-ramzi/grille-produit-avant-fix-glisser.liquid`.

## Badge, étoiles réelles, liens du texte SEO, bouton « Notre histoire » (en ligne)

Réponse de Raji « okok » aux trois questions (étoiles HALAL, liens du texte SEO, méthode de nettoyage), plus deux demandes : badge « Économisez » en haut de l'image, bouton « Notre histoire » de la même couleur que les autres.

Préparé dans `outils-boutique/a-pousser-2026-11-03/`, poussé par `python3 a-pousser-2026-11-03/pousser.py` :
- **Badge** : « Économisez 17,50€ » en haut à gauche de l'image du produit, pastille violette (#2e2b55, texte blanc). La ligne sous le prix est retirée. Le haut à droite reste libre pour le badge « vente rapide ».
- **Étoiles (gate HALAL)** : affichées seulement si le produit a de vrais avis Judge.me, avec leur nombre. Plus de 5 étoiles par défaut ni de note manuelle. Une ligne vide de même hauteur garde les cartes alignées. Concerne aujourd'hui le « Sac de transport zippé pour chaton » et le « Sac transport avion chat ventilé - Bleu ».
- **Texte SEO du bas** : texte identique mot pour mot (vérifié après retrait des balises). Seuls les 3 liens en double sont retirés : XXL, extensible, sac à dos. Les liens avion, 7 kg et 10 kg, qui ne sont qu'une fois sur la page, restent.
- **Bouton « Notre histoire »** : retour au rose plein, comme les autres. Le surtitre « NOTRE HISTOIRE » reste.

Le script refuse de pousser si la version en ligne a bougé depuis la préparation (sauvegardes : `sauvegardes-2026-11-03/theme-avant-badge/`).

D'abord refusée par le mode auto, la poussée est passée après « je t'autorise à modifier le thème » de Raji. `verif_accueil.py` passe, avec des contrôles en plus : chaque collection liée une seule fois, texte SEO compris ; 8 badges « Économisez » ; aucune étoile sans vrais avis ; bouton « Notre histoire » rose. Glisser les produits à la souris marche toujours. Captures ordinateur et mobile vérifiées.

Correctif d'alignement : la ligne vide qui remplace les étoiles était masquée par `div:empty { display: none }` de Dawn, ce qui remontait les titres de 25 px. Elle est maintenant forcée en `display: block; height: 17px`. Titres alignés (372 px sur les 8 cartes en 1440 de large, 318-319 px en 390). Sauvegarde : `sauvegardes-2026-11-03/theme-avant-badge/grille-produit-avant-fix-alignement.liquid`.

## Nettoyage du code, phase 1 (sur la copie de test, pas encore en ligne)

Méthode validée par Raji : travail sur une copie, comparaison automatique avant/après, aperçu regardé par Raji, puis seulement la même opération sur le thème en ligne.

- Copie de test : thème 207795257684 « NETTOYAGE 2026-11-03 (copie de test) ». Aperçu : https://le-sac-chat.com/?preview_theme_id=207795257684
- Script : `outils-boutique/nettoyer_theme.py`. Liste des fichiers morts : `outils-boutique/nettoyage-2026-11-03/morts.json`. Sauvegarde de tout ce qui a été touché : `outils-boutique/nettoyage-2026-11-03/sauvegarde-207795257684/`.
- **35 sections et 35 snippets supprimés.** Rien ne les utilisait : aucun gabarit, aucun groupe, aucun appel, et leur nom ne figure dans aucun JS ni CSS. On y trouvait par exemple un compte à rebours, des sections « Lumin » et PageFly d'anciens thèmes, et un `seo-jsonld` jamais branché. Les sections que le panier et la recherche appellent par leur nom sont gardées.
- **jQuery (162 Ko, chargé en bloquant) et popup.js ne se chargent plus que sur les fiches produit**, les seules pages qui s'en servent.
- **lozad.min.js retiré** : chargé en bloquant depuis jsdelivr, aucun code ne l'initialisait.
- **Police Quicksand chargée une fois au lieu de trois** : texte-image la rechargeait à chaque bloc.

Vérifications :
- `comparer_seo.py` : 15 pages sur 15 identiques au thème en ligne. Accueil, 4 collections, 3 fiches, blog, article, notre histoire, contact, recherche, panier, page 404. On compare le titre, la meta description, le canonical, les H1-H6, les liens, les données structurées, les images avec leur texte alternatif, et le texte visible.
- `comparer_rendu.mjs` : 0,00 % de pixels différents sur 8 pages × 2 tailles d'écran, aucune nouvelle erreur JavaScript.
- Scripts bloquants dans le `<head>` : 2 → 0 sur l'accueil, les collections, le blog et les pages ; 2 → 1 sur les fiches produit.

Piège trouvé pendant la vérification : l'aperçu d'un thème passe par une redirection qui pose un cookie. Sans les cookies, Shopify sert le thème en ligne, et la comparaison « avant/après » compare alors le thème en ligne avec lui-même. `comparer_seo.py` garde les cookies et vérifie l'identifiant du thème servi.

Pour mettre en ligne, après le OK de Raji : `python3 nettoyer_theme.py 194385117524 --ecrire`. Le script relit les fichiers en ligne au moment de l'écriture et s'arrête si un texte attendu a changé.
