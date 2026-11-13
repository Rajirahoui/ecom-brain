# Plan — base Tildane copiée de lekverk.no (2026-11-13)

**Demande de Raji (2026-11-13)** : sur Tildane, une base de site copiée de `lekverk.no` (accueil + fiche « ardoise lumineuse LED + 12 feutres »). Même opération que le clone Benny & Bailey du 10/11 : voir [[Plan — clone Benny & Bailey (2026-11-10)]]. Raji réécrit tout ensuite.

**Précision de Raji (13/11, soir)** : pour les photos, « change juste la couleur des humains », il les refera toutes. Lecture retenue : même photo, même cadrage, mêmes gestes ; seule la couleur de peau (et des cheveux) des personnes change. Restent obligatoires : aucun logo ni nom Lekverk dans les images, textes de l'image en français.

**Cible** : Tildane `6373wj-0j.myshopify.com` (tildane.com), sous mot de passe. Jeton Admin par `~/.shopify-tildane.env` (application « Claude Tildane PC »), client `gql.py`.

## Règle n° 1 : ne rien casser du site chien

- Thème MAIN « Tildane — base B&B (2026-11-10) » (`201567764824`) : on n'y touche pas.
- Produit « Jouet de stimulation interactif » (balle), catalogue Meta, pixel : on n'y touche pas.
- Le nouveau thème est une **copie** du Horizon vierge non publié (`201553379672`) par `themeDuplicate`, nommée « Tildane — base lekverk (13/11) ». Il reste non publié.
- Le nouveau produit est créé en **DRAFT**, avec son propre template (`product.ardoise-lumineuse`), pour que la balle garde son rendu dans tous les thèmes.

## Choix techniques (pris par Claude)

- Thème du concurrent : « ecomplaybook » 1.2.0, sur mesure. Son code n'est pas copié. Seuls le rendu, l'ordre des sections, les couleurs, les polices et les textes servent de modèle. Sections maison préfixées `tdn-` (Tildane), poussées par `themeFilesUpsert` (texte, et images en BASE64).
- Scripts du clone dans `Niches/jouet-interactif-chien/lekverk/`, pour ne pas écraser ceux du clone B&B. `gql.py` est réutilisé tel quel.
- Captures par Chrome sans fenêtre (Python Playwright), une page à la fois, avec des pauses : les requêtes directes reçoivent des 429.
- Images : `_Scripts/codex_image_cli.sh`, une image par appel, l'image du concurrent en référence. Les bandeaux avec logo sont recomposés au script.

## Étapes

1. **Capture** → `raw/concurrents/lekverk-2026-11-13/`
   - Accueil et fiche : HTML rendu, captures pleine page en 1440 px et 390 px, liste des sections dans l'ordre, couleurs et polices calculées, `product.js` (options, variantes, prix, ordre des médias).
   - Images téléchargées par le navigateur, numérotées dans l'ordre de la page.
   - Inventaire écrit : `inventaire.md` (section par section : textes norvégiens, images, puces).
2. **Images** → `lekverk/images/`
   - Une image Codex par photo du concurrent : même composition, peau des personnes changée, textes en français, aucun logo Lekverk.
   - Contrôle de chaque image (logique, anatomie, produit fidèle). Régénérer seul si raté.
3. **Logo** → `lekverk/logo/`
   - « Tildane » dans l'esprit du logo Lekverk (même famille de typo, mêmes couleurs), redessiné au script avec la police libre la plus proche.
   - Versions fond clair et fond foncé, plus le favicon.
4. **Thème**
   - `themeDuplicate` du Horizon vierge, puis : réglages (couleurs, polices), en-tête, pied de page, `templates/index.json`, `templates/product.ardoise-lumineuse.json`, sections `tdn-*`, images.
   - Textes traduits du norvégien et adaptés. Angles des pubs repris : pause sans écran, jeu créatif qui s'illumine (on efface, on redessine), du trait de feutre au dessin qui brille (le dinosaure).
5. **Produit (DRAFT)** « Ardoise lumineuse LED + 12 feutres »
   - Mêmes options et variantes que Lekverk, prix provisoire (Raji le fixe), aucun prix barré.
   - Galerie dans le même ordre que Lekverk. Template `ardoise-lumineuse`.
   - Fournisseur AliExpress par recherche d'image (sans juger la marge).
6. **Contrôle**
   - Aperçu `?preview_theme_id=` en 1440 et 390 px, côte à côte avec lekverk.no, dans `screenshots-lekverk/`.
   - Thème MAIN et produit balle relus après coup : inchangés.
   - Note de session dans `_index.md` : fait, id du thème, lien d'aperçu, reste manuel pour Raji.

## Interdits (refus de l'opérateur)

- Pas de faux avis, de faux compteurs d'urgence, ni de prix barré jamais pratiqué. Là où la source en a : emplacement vide et marqué « [À REMPLIR] ».
- Aucun logo ni nom Lekverk, nulle part (textes, images, noms de fichiers, alt).
- Le thème reste non publié. La boutique reste sous mot de passe.
