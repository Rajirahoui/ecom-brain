# Prompt à coller dans une nouvelle discussion — base « ardoise LED » copiée de lekverk.no

> Copier tout le bloc ci-dessous dans une nouvelle conversation Claude Code ouverte dans `Ecom Brain Reda`.

---

Ordre de Raji : construire sur la boutique **Tildane** une base de site copiée de **lekverk.no**. Il réécrira tout ensuite. C'est la même opération que la base Tildane copiée de bennyandbailey.com le 10/11 : reprends sa méthode et ses scripts.

**À lire d'abord**
- `Niches/jouet-interactif-chien/Plan — clone Benny & Bailey (2026-11-10).md` : la méthode complète, à suivre.
- Les scripts du même dossier : `build_theme.py`, `contenu.py`, `creer_produit.py`, `pousser_fichiers.py`, `gql.py`, `apercu.mjs`, `theme-overlay/`.
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md`.

**La boutique cible**
- Tildane, `6373wj-0j.myshopify.com` (tildane.com), sous mot de passe.
- Jeton Admin : `~/.shopify-tildane.env`. Pour le renouveler : `SHOPIFY_ENV_FILE=~/.shopify-tildane.env _Scripts/shopify_token.sh`. Client GraphQL : `gql.py`.
- Sur le PC Windows, `~/.shopify-tildane.env` existe depuis le 13/11. Il contient les identifiants de l'application Dev Dashboard **« Claude Tildane PC »**, qui a les 149 portées Admin API et est installée sur Tildane. Testé : le jeton se renouvelle et `gql.py` lit la boutique. Sur le Mac, c'est l'application « Claude Tildane ». Ne JAMAIS écrire ces identifiants dans le vault.
- Avant toute écriture, vérifie que tu es bien sur cette boutique (infos de la boutique).

**Règle n° 1 : ne rien casser du site chien.** Le thème actuel, le produit « balle interactive », le catalogue Meta et le pixel restent intacts. Crée un **NOUVEAU thème non publié**, nommé « Tildane — base lekverk (13/11) ». Raji le publiera lui-même. Le nouveau produit est créé en **DRAFT**.

**La source à copier**
- Accueil : https://lekverk.no/ ; thème sur mesure « ecomplaybook » 1.2.0, avec une grande section maison `lekverk_home`.
- Fiche produit : https://lekverk.no/products/lystavle-led-tegnetavle-med-12-fargepenner (ardoise lumineuse LED, 12 feutres).
- Shopify renvoie des **429** aux requêtes directes depuis ce poste. Capture plutôt par un navigateur Playwright, une page à la fois. Range les captures brutes dans `raw/concurrents/lekverk-2026-11-13/`.

**Ce qu'on copie, et comment**
- **Structure** : mêmes sections, dans le même ordre, sur l'accueil et sur la fiche. Même code couleur, mêmes polices (ou les plus proches), mêmes puces. Même ordre des images de la galerie : c'est le résultat de leurs tests.
- **Textes** : traduits du norvégien en français et adaptés. Ne garde aucune allégation qu'on ne peut pas prouver.
- **Images** : ne jamais reprendre leurs photos telles quelles. Refais-les avec `_Scripts/codex_image_cli.sh` : une image par appel, l'image du concurrent en référence, notre ardoise à la place, les textes de l'image en français. Les bandeaux avec logo se recomposent au script, pour un texte net.
- **Logo, comme d'habitude** : un logo **Tildane** dans l'esprit du logo Lekverk (même famille de typo, mêmes couleurs), mais **redessiné**, jamais copié. Livre une version pour fond clair et une pour fond foncé, plus le favicon.
- **Produit (DRAFT)** : « Ardoise lumineuse LED + 12 feutres », avec les mêmes variantes et options que la fiche Lekverk. Le prix reste provisoire : Raji le fixera. Le fournisseur AliExpress est à chercher par recherche d'image, sans juger la marge.

**Angles publicitaires du concurrent** (Bibliothèque Meta, 13/11), à reprendre dans les textes de la page :
- n° 1 : « une raison lumineuse de poser l'écran », une pause sans écran pour l'enfant ;
- n° 2 : un jeu créatif qui s'illumine, on efface et on redessine ;
- n° 3 : du trait de feutre au dessin qui brille (exemple du dinosaure).
Lekverk a 79 pubs actives, dont 60 de plus d'1 mois. Pubs : https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&media_type=all&search_type=keyword_unordered&q=lekverk.no

**Interdits** (refus de l'opérateur, `00_CERVEAU_MERE/01_Constantes_Operateur.md`)
- Pas de faux avis, de faux compteurs d'urgence, ni de prix barré jamais pratiqué. Quand la source en a, mets un emplacement vide et marque-le.
- Pas de logo ni de nom Lekverk, nulle part.
- Le thème reste non publié, et la boutique sous mot de passe.

**Contrôle avant de dire « fini »**
- Aperçu `?preview_theme_id=` sur ordinateur (1440 px) et sur mobile (390 px), comparé côte à côte avec lekverk.no.
- Captures dans `Niches/jouet-interactif-chien/screenshots-lekverk/`.
- Dans `Niches/jouet-interactif-chien/_index.md`, ajoute une note de session : ce qui est fait, l'id du thème, le lien d'aperçu, et ce que Raji doit faire à la main.

Méthode de travail : plan écrit d'abord (étapes : capture, images, logo, thème, produit, contrôle), puis exécution étape par étape. Montre à Raji la capture comparée avant de livrer.
