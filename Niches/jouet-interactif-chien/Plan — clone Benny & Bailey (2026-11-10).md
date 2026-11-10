# Plan — base Tildane copiée de Benny & Bailey

**Demande de Raji (2026-11-10)** : copier `bennyandbailey.com` (accueil + fiche `/products/interactive-stimulation-toy`) comme base : même code couleur, mêmes sections et puces, textes traduits en français, mêmes images avec les mêmes races de chien mais un pelage d'une autre couleur, même logo avec le nom Tildane. Raji remodifie tout après.

**Cible** : boutique Tildane `6373wj-0j` (tildane.com), sous mot de passe. Pas de jeton Admin API : tout passe par l'admin, dans le Chrome de Raji (profil « Default »), via le relais Playwright 8766.

## Choix techniques (pris par Claude)

- Thème : **Horizon** (celui de Tildane et d'Estrora), récupéré depuis le dépôt public `Shopify/horizon`, plus des sections maison préfixées `tdl-` qui reproduisent les sections du concurrent. Le thème est importé en **zip, non publié** (« Tildane — base B&B »). Raji le publie lui-même.
- Le code du thème Shrine PRO du concurrent n'est pas copié (thème payant). Seuls le rendu, les couleurs, les textes et le HTML de leurs sections « custom liquid » servent de modèle.
- Code couleur relevé : corail `#EF5C57` (accent), rouge bouton `#DD1D1D`, texte `#2C2C2C`, fonds `#FFFFFF`, `#F3F3F3`, `#2E2A39`, rose pâle des pilules. Police **Poppins** 400/500/600/700/800.
- Images : `_Scripts/codex_image_cli.sh`, une image par appel, référence = l'image du concurrent, même race, pelage changé, textes en français dans l'image. Les bandeaux avec logo sont recomposés au script (texte net).
- Prix : mêmes chiffres en euros. Produit en `DRAFT`, deux variantes « Pack de 2 » 39 € (barré 78 €) et « Pack de 4 » 59 € (barré 156 €).

## Étapes

1. Capture : accueil, fiche, images (fait le 10-11, la fiche par l'onglet Chrome de Raji car Shopify renvoyait 429 à la machine).
2. Images : 4 images de galerie, 2 bannières collage (ordinateur et mobile), photo « les deux chiens », logo Tildane.
3. Thème : `settings_data` (couleurs, Poppins), `templates/index.json`, `templates/product.json`, sections `tdl-*`, images en `assets/`.
4. Import du zip dans l'admin, création du produit (médias, variantes, prix, brouillon), template produit appliqué.
5. Contrôle : aperçu `?preview_theme_id=` ordinateur et mobile, comparé côte à côte avec le concurrent.

## À reprendre avant toute mise en ligne (SHIP GATE)

- Faux compteurs copiés tels quels : « 30 personnes regardent », « Plus que 8 en stock », « Dernières heures », « VENTE FLASH » permanente. Urgence non réelle : interdite.
- Preuves sociales du concurrent : 70 000+ clients, 4,9/5, 7 388 avis, témoignages nominatifs, pourcentages « 98 % / 97 % / 99 % ». Ce ne sont pas les nôtres : faux avis = pratique commerciale trompeuse (Code de la consommation, art. L121-4).
- Promesses non décidées : garantie 90 jours, garantie 3 ans, cadeau offert « d'une valeur de 19 € », livraison 1-4 jours.
- Textes et photos traduits ou retouchés à partir de ceux du concurrent, logo très proche : risque de contrefaçon ou de parasitisme. À réécrire et à redessiner.
