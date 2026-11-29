---
type: niche
niche: "Tabouret de bar"
statut: build
etape_suivante: "Build v1 fait (nuit du 12-13/11) : thème maquette publié, méga-menu, 58 collections, 36 produits DRAFT avec carrousel + fiche SEO (17 ajoutés dans la nuit du 13 au 14/11, dont 6 pliants et 4 extérieurs ; 11 fiches de plus écrites, carrousels en attente de Codex). SEO de l'accueil en ligne le 13/11 (SEO — Accueil.md) ; prochaine étape : SEO des 58 collections. Reste : bloquants de « Build — reste manuel » (photos provisoires, cartes inventées de l'accueil, prix réels, provenance de l'avis), sourcing de toutes les catégories du méga-menu en cours (lot de 8 annonces en cours sur Temu, Chrome debug 127.0.0.1:9271), puzzle Temu à résoudre par Raji à chaque blocage."
store_url: "nkzpcw-1y.myshopify.com"
live_depuis: ""
conv_pct: ""
aov: ""
dernier_feedback: ""
raison_abandon: ""
created: 2026-11-11
updated: 2026-11-17
tags: [ecom, niche]
---

# 🎯 Tabouret de bar — Le Tabouret de Bar

> [!abstract] Record card — source de l'état
> Le frontmatter ci-dessus est la source unique de l'état de cette niche.

## Boutique

- Shopify : `nkzpcw-1y.myshopify.com`, nom « Le Tabouret de Bar », domaine principal `le-tabouret-de-bar.com` (OVH). Le `www` redirige en 301 vers le domaine principal. Vitrine ouverte : mot de passe retiré (confirmé par Raji le 2026-11-23).
- E-mail : `contact@le-tabouret-de-bar.com`, redirection OVH gratuite vers `tabouretofficial@gmail.com`, sans copie conservée.
- Accès API : app Dev Dashboard « Claude API Tabouret de Bar », toutes les portées, jeton `client_credentials` (24 h). Les identifiants sont dans `~/.shopify-tabouret.env` sur le PC Windows, et sur le Mac depuis le 2026-11-17 (donnés par Raji), jamais dans le vault. Renouvellement : `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env _Scripts/shopify_token.sh`.

## Notes de session

- 2026-11-11 — Configuration complète « comme Estrora et Tildane » sur demande de Raji. Détail dans le `📜 Journal sessions` du même jour. Livraison offerte en France et en Belgique, sans minimum : expédition sous 2 jours, puis livraison en 2 à 4 jours, comme les pages légales d'Estrora. Ces délais sont à revoir quand le fournisseur des tabourets sera choisi.
- Persona et verbatims : [[Persona et verbatims (2026-11-11)]].
- 2026-11-11 — Maquette d'accueil v1 : `maquette-src/accueil-v1.html` (captures `accueil-v1-ordinateur.jpg` et `accueil-v1-mobile.jpg`). Choix de Raji : structure des sections de Maison Pavane, couleurs de Kave Home, **palette A** = blanc `#FFFFFF`, crème `#F2F1E7`, noir `#171717`. Police provisoire : Hanken Grotesk. 17 sections, croisées avec la leçon « Page d'accueil » de La Meute (un seul H1, 3 catégories, un badge par produit, FAQ sans Hn). Photos empruntées à Monde du Tabouret et Maison Pavane, prix et noms fictifs : tout est à remplacer avant le build.
- 2026-11-11 — **Maquette v2 (celle qui compte)** : `maquette-src/accueil-v2.html`. Sur demande de Raji, les 17 sections de maisonpavane.com sont calquées à l'identique, dans le même ordre et aux mêmes dimensions, y compris la carte produit et les polices (Tenor Sans + DM Sans). Les bruns de Maison Pavane sont remplacés par la palette A. Ajouts La Meute : un seul H1 dans le héros, une FAQ sans Hn. Retraits par conformité : pas de prix barrés ni de badges de remise, avis et photos clients prévus mais cachés au lancement. Les textes sont les nôtres, pas ceux de Maison Pavane. La v1 reste en archive.
- 2026-11-11 — **Fiche produit v1** : `maquette-src/fiche-produit-v1.html`, sur l'exemple du tabouret Henrik. Structure calquée sur la fiche Henrik de Maison Pavane : galerie en mosaïque avec colonne d'achat collante, « Vous hésitez sur la hauteur d'assise ? », Vous aimerez aussi, Le produit en détail, photos clients, avis, Complétez votre sélection, Découvrez la collection, barre d'achat collante. Ajouts tirés des 4 leçons La Meute « page produit qui convertit » :
  - 4 puces avec icônes ;
  - un seul bouton noir, avec livraison, retours et garantie dessous ;
  - bandeau défilant, bloc « 3 étapes », tableau comparatif sans concurrent nommé ;
  - 4 accordéons (Caractéristiques ouvert) ;
  - FAQ par thème ;
  - vignettes sous la galerie sur mobile.
  
  Écartés : prix barré, avis importés, compteur de clients, date de livraison (délai décomposé à la place), logos de paiement.
  - Retouches de Raji le même jour :
    - couleurs en pastilles ;
    - premier écran mobile resserré (photo, titre, prix et puces visibles, bouton à environ 100 px de défilement) ;
    - prix seul, sans détail ni éco-participation, à remettre au build car c'est une obligation légale en France ;
    - ligne des cotes retirée ;
    - délai de livraison déplacé dans le bandeau du haut ;
    - accordéons en cartes juste sous la réassurance ;
    - retirés : « Poser une question », « Le produit en détail », les avis, « Complétez votre sélection » et « Découvrez la collection ».
  - 2026-11-12 — **Puces réécrites** depuis le persona : hauteur, tenue, confort pour manger, montage, dans cet ordre. Chiffre en tête, mots du client, une ligne chacune sur mobile (vérifié à 360 et 390 px). La puce 1 suit le choix 65/75 cm. Texte, sources et variantes : `Copy.md`. **Plan du carrousel en dix images** (leçon 12 de Ramzi, ordre des puces de Mimine, recette du vault, 42 photos concurrentes analysées) : `Carrousel — plan fiche type (2026-11-12).md`. Planches d'analyse dans `refs/galeries-concurrents/`. Décision ouverte pour Raji : cover fond blanc ou scène d'îlot.
  - 2026-11-12, la nuit — **Premier carrousel produit livré** : `assets/carrousels/tabouret-velours-pivotant-marron-v1/`, 10 images.
    - **Produit :** tabouret velours pivotant marron, Temu `601101906944196`. Fiche et photos dans `refs/temu-601101906944196/`.
    - **Fabrication :** dans l'app ChatGPT de bureau, onglet Chat, « Créer une image », une seule conversation, à la demande de Raji. Pilote : `_Scripts/chatgpt_app_windows.ps1`.
    - **Cotes :** valeurs du fournisseur, pas de mesure sur échantillon. 150 kg ; assise de 53 à 73 cm ; pivot à 360° ; assise 41 × 38 cm, 51 cm accoudoirs compris ; dossier 37 cm ; socle Ø 41 cm.
    - **Décor :** un seul logement Houzz, dont les droits restent à trancher.
    - **Coloris :** le marron n'est vendu qu'en lot de 4 chez le fournisseur.
    - **Puces de `Copy.md` :** à réaligner sur ce modèle (hauteur réglable, 150 kg, manger midi et soir, pivot).
  - **Logo et pied de page communs aux deux pages** : logo en 3 étages sur le modèle de Maison Pavane (« LE » / « Tabouret » en Gloock / « DE BAR ») ; pied de page sur le modèle de harnais-chien-expert.fr, en palette A. Les `[crochets]` sont à remplir au sourcing : éco-participation, charge admise, mousse, pays d'expédition, frais de retour, pièces de rechange.

- 2026-11-13, nuit (Raji absent, ordre : « continue toute la nuit »). Plan : `docs/superpowers/plans/2026-11-12-tabouret-build-nuit.md`.
  - **Thème « Le Tabouret de Bar — maquette » publié** (`211229081925`). Horizon d'origine gardé (`211074908485`).
    - Accueil et fiche produit à l'identique des maquettes : mêmes polices auto-hébergées, palette A, photos provisoires dans Fichiers.
    - Méga-menu à 3 niveaux et 58 collections automatiques par tag.
    - Sources : `theme-src/`. Scripts : `_Scripts/tb_*.py`.
  - 2026-11-13 matin — **10e produit** : velours vert à coque en losanges (Temu 601099664204268), données lues dans `window.rawData` de la page Temu. **Texte SEO de l'accueil** écrit pour validation : `SEO — Accueil.md` (1 H1, 8 H2, 13 H3, 3 H4, 14 mots sémantiques sur 14, 4 questions de la carte). Captcha Temu revenu à la 2e navigation.
  - **9 produits DRAFT**, chacun avec un carrousel de 9 images (`assets/carrousels/`) et une fiche SEO (`fiches-produits/`) : velours marron, simili cognac, lin gris clair, coussins vert, coque beige, velours bleu, simili noir ajouré, velours gris à accoudoirs, simili gris chromé à accoudoirs.
  - **Écartés** pour cotes contradictoires ou doublon de forme : 5 fiches Temu (raisons dans le registre `.superpowers/sdd/2026-11-12-tabouret-build-nuit/progress.md`).
  - 2026-11-13 après-midi — **13 produits DRAFT** : + velours gris matelassé, velours noir matelassé (Temu 601100684549472), velours crème tressé doré (Temu 601103039285958). Sourcing de toutes les catégories du méga-menu lancé (ordre de Raji), bloqué par la vérification Temu sur les fiches produits.
  - 2026-11-13 fin d'après-midi — **19 produits DRAFT** : + industriel noir et bois 71 cm, industriel carré lot de 4, selle bois à l'unité, rotin naturel 66 cm, pliant noir 80 cm, scandinave bois et simili blanc 65 cm (Temu 601099677866368). Sourcing repris sur un nouveau Chrome debug.
  - 2026-11-14 nuit — **36 produits DRAFT** : + 17 (velours noir accoudoirs, 2 transparents, scandinave coque blanche, chenille terracotta par 4, bleu canard, cannage, osier tressé lin, acacia, plastique ajouré, empilable par 4, simili rouge, velours bordeaux, 3 pliants, extérieur résine tressée à l'unité). 11 fiches écrites en attente de carrousel. Détail et points à vérifier : `📜 Journal sessions.md`, entrée du 14/11.
  - **Ce qui bloque le retrait du mot de passe** : `Build — reste manuel.md`. **Temu en captcha** depuis 04h30 environ : à résoudre à la main dans le Chrome du port 9251.
- 2026-11-17, nuit — **Couleurs, panier latéral et effets de Maison Pavane**, sur demande de Raji. Toute la boutique passe à leurs couleurs (`#281C12`, `#F3EFEB`, `#202020`) à la place de la palette A. Le panier s'ouvre maintenant sur le côté, et la page `/cart` reprend leur dessin. Les boutons, le header, le méga-menu, les apparitions au défilement et les accordéons ont les mêmes durées et les mêmes courbes que chez eux. Testé sur la copie de thème « TEST panier Pavane » (211596411205). **Mis en ligne le 2026-11-17 sur demande de Raji** (11 fichiers poussés sur le thème principal, contrôlés en ligne sur ordinateur et mobile). Détail, valeurs et tests : `Panier et effets (d'après Maison Pavane).md`.
- 2026-11-17, nuit — **Premier carrousel v2 sur Shopify** : les 12 images du velours crème tressé remplacent les 9 du v1 sur sa fiche en ligne, à la demande de Raji (« pour voir »). Les 3 copies de ce produit et tous les autres produits gardent le v1 en attendant son avis. Détail : `assets/carrousels/tabouret-velours-tresse-creme-dore-v2/README.md`.
- 2026-11-17, nuit — **Carrousel v2 du tabouret tissu vert fait de bout en bout et mis en ligne** (« refais un carrousel pour voir comment tu t'en sors »). Décor D3, 12 images. Générées dans ChatGPT web parce que la limite Codex était atteinte. Elles remplacent les 9 du v1 sur `tabouret-de-bar-vert-confortable-reglable-lot-de-2`. Détail : `assets/carrousels/tabouret-coussins-tissu-vert-v2/README.md`.
- 2026-11-23 — **Stratégie de blog par les PAA** (Raji : « commence par une stratégie grâce aux PAA, de France »). Vitrine ouverte, blog « Actualités » vide. Relevé des « Autres questions » de google.fr, déroulées en cascade (20 recherches avec bloc PAA, 538 questions uniques), triées en 51 articles, avec la collection liée à chacun et l'ordre de publication. À valider par Raji : `Blog — Stratégie PAA (2026-11-23).md`. Données : `blog/_donnees-paa-2026-11-23/`. Second relevé de 28 recherches lancé après un captcha Google.
- 2026-11-23, soir — **Robot blog** : un article par jour (ordre de Raji). 1er publié : « Quelle hauteur de tabouret de bar choisir ? » (`/blogs/actualites/quelle-hauteur-de-tabouret-de-bar-choisir`). Recette : `blog/Recette robot blog.md` ; prochain : « Quelle hauteur de tabouret pour un bar de 90 cm ? ».
- 2026-11-23, soir — **Blog dans la DA de la boutique**, publié avec le feu vert de Raji : layout `tb` sur blog et article (logo, pied de page), sections `tb-article` et `tb-blog`, `assets/tb-blog.css` ; H2 de l'accueil à 22 px (20 px mobile) ; produits des articles sans description ; encadré auteur « Lucka Tart » (nom de plume de Raji) en fin d'article. Thème principal : « Auteur Lucka Tart (2026-11-23) » (`212187087173`). Sources : `theme-src/build/`.
- 2026-11-24 — **Robot blog, article n° 2** : « Quelle hauteur de tabouret de bar pour un bar de 90 cm ? » (`/blogs/actualites/quelle-hauteur-de-tabouret-de-bar-pour-un-bar-de-90-cm`). Prochain : « Comment bien choisir son tabouret de bar ? ».
- 2026-11-24 — **Produit du jour n° 1** (étape 12 du robot blog, ordre de Raji) : tabouret tissu bleu canard à accoudoirs, réglable, en ligne dans `tabouret-de-bar-bleu-canard` (collection la plus vide). Description portée à 288 mots, devinettes 6/6. Maillage à refaire : la vitrine répondait 429. Outil : `_Scripts/tb_produit_du_jour.py`, registre `blog/produits-du-jour.json`.
- 2026-11-24, soir — **Collections épurées en ligne** (feu vert de Raji) : coins arrondis, étoiles réelles sous le nom (metafields `tbar.note`), en-tête compact, bandeau sur une ligne qui défile, bouton du texte SEO fin. Thème MAIN : `212278772037`.
- 2026-11-24, nuit — **Plan du site** : page `/pages/plan-du-site` créée (collections, modèles, articles, pages d'aide), lien dans le pied de page, colonne « Aide » (Raji, 25/11 : footer, pas l'en-tête ; en-tête revenu tel qu'en ligne). Publié le 2026-11-25 avec le carrousel PC des fiches (thème MAIN `212286079301`, « go » de Raji), vérifié en ligne.
- 2026-11-25, nuit — **Indexation Google des produits** : plan du site + 4 produits demandés, 4 déjà sur Google, 124 restants. Une fournée par 24 h (quota de la Search Console), étape 13 du robot blog ; registre `indexation-google.tsv`.
- 2026-11-25 — **Robot blog, article n° 3** : « Comment bien choisir son tabouret de bar ? » (`/blogs/actualites/comment-bien-choisir-son-tabouret-de-bar`), lien vers l'accueil, 2 produits (dossier lombaire vert, acacia sans dossier). Prochain : « Quels sont les tabourets de bar tendance en 2026 ? ».
- 2026-11-25 — **Produit du jour n° 2** : tabouret industriel bois et métal à dossier, 74 cm, en ligne dans `tabouret-de-bar-bois-et-metal`. Description portée à 411 mots, devinettes 7/7, maillage fait, vérification ok. Indexation du jour reportée (dernière demande il y a moins de 24 h).
- 2026-11-26 — **Robot blog, article n° 4** : « Quels sont les tabourets de bar tendance en 2026 ? » (`/blogs/actualites/quels-sont-les-tabourets-de-bar-tendance-en-2026`), lien vers `tabouret-de-bar-design`, 2 produits (cannage teinte noyer, transparent chromé). Prochain : « Quel est le prix d'un tabouret de bar ? ».
- 2026-11-26 — **Produit du jour n° 3** : tabouret vert olive à coque et coussin en lin, réglable, en ligne dans `tabouret-de-bar-vert`. Description portée de 143 à 380 mots environ, devinettes 7/7 du premier coup, maillage fait, vérification ok.
- 2026-11-27 — **Robot blog, article n° 5** : « Quel est le prix d'un tabouret de bar ? » (`/blogs/actualites/quel-est-le-prix-d-un-tabouret-de-bar`), lien vers l'accueil, 2 produits (velours bleu à dossier haut, coque noire à dossier ajouré). Prochain : « Quelle hauteur de tabouret pour un bar de 110 cm ? ».
- 2026-11-27 — **Produit du jour n° 4** : tabouret velours bleu roi à dossier coquille, réglable, en ligne dans `tabouret-de-bar-bleu`. Description portée de 158 à 300 mots environ, devinettes 7/7 du premier coup, maillage fait, vérification ok. Indexation du jour reportée (dernière demande il y a moins de 24 h).
- 2026-11-27 — **Étoiles et 4 avis sur les fiches produit** (Raji) : étoiles sous le titre (note réelle, rien sans note), section `tb-p-avis` sous le bandeau qui défile avec les 4 avis choisis par Raji, les mêmes sur toutes les fiches. Copie de thème `212551172421` prête et vérifiée, publication en attente du « go » de Raji.
- 2026-11-27 — **Avis du modèle en bas de chaque fiche** (Raji) : section `tb-p-avis-produit` (façon Tildane), metafield `tbar.avis` sur 128 fiches par `_Scripts/tb_avis_fiches.py`, avis traduits et relus un par un, sans réserve. Sur la même copie `212551172421` que les étoiles et les 4 avis : publication en attente du « go » de Raji.
- 2026-11-28 — **Sélecteur de lots « Combien de tabourets ? » EN LIGNE** (Raji : « met en ligne ce bundle »), thème `212600521029` MAIN. Paliers selon le format de vente (unité 1/2/4, lot de 2 → 2/4/6 tabourets, lot de 4 → 4/8). Remises automatiques PROVISOIRES « Promo d'hiver » −10 % dès 2 articles, −15 % dès 3 (Raji les choisira, ne pas le relancer). Le panier affiche le même prix que la fiche (vérifié sur 8 cas). Bandeau « Promo d'hiver ». Prix toujours au prix fournisseur × 2,5. Détail : `📜 Journal sessions` du 28/11. Maquette : `maquette-src/selecteur-lots-v1.js`.
- 2026-11-28 — **Sections image + texte de la fiche** (hauteur + nouvelle « solidité ») sur la copie `212593967429`, photos provisoires de l'accueil. Raji attend Codex (gratuit) : compte 2 libre le 28/11 après 23 h 06. Ensuite : 2 photos, envoi dans Files, préversion, « go ».
- 2026-11-28 — **Robot blog, article n° 6** : « Quelle hauteur de tabouret de bar pour un bar de 110 cm ? » (`/blogs/actualites/quelle-hauteur-de-tabouret-de-bar-pour-un-bar-de-110-cm`), lien vers `chaise-de-bar`, 2 produits (chaise verte confortable réglable, chaise beige à dossier coquille, toutes deux de 63 à 85 cm). Prochain : « Pourquoi mon tabouret de bar descend-il tout seul ? ».
- 2026-11-28 — **Produit du jour n° 5** : tabouret de bar en bouclette blanc cassé, pieds noirs, assise fixe à 75 cm, en ligne dans `tabouret-de-bar-blanc` (1 seul actif avant lui). Description portée de 138 à 450 mots environ, devinettes 8/8 (texte « entretien » renforcé après une réponse hésitante), maillage fait, vérification ok.
- 2026-11-29 — **Robot blog, article n° 7** : « Pourquoi mon tabouret de bar descend-il tout seul ? » (`/blogs/actualites/pourquoi-mon-tabouret-de-bar-descend-il-tout-seul`), lien vers `tabouret-de-bar-reglable`, 2 produits (velours gris à accoudoirs 63-84 cm, vert à double coussin 63-85 cm). Vérin qui fuit ou levier resté appuyé, test au mètre, tableau des symptômes, parade du tube PVC ; le changement de vérin n'y tient qu'en une ligne (article n° 34 de la file). Prochain : « Où acheter une chaise de bar de 65 cm de hauteur ? ».
- 2026-11-29 — **Produit du jour n° 6** : tabouret de bar avec accoudoirs effet rotin, coussin en lin beige, pied bronze, réglable de 65 à 85 cm, en ligne dans `tabouret-de-bar-avec-accoudoir` (1 seul actif avant lui). Description portée de 166 à 452 mots, sémantique de 1 à 9 mots sur 12 ; devinettes 8/8 après renfort (accroche « Accoudoirs tressés où poser les coudes, de 65 à 85 cm », intro, section réglage, 2 réponses de FAQ), maillage fait, vérification ok.
- 2026-11-27 — **Publié** (« go » de Raji) : thème `212551172421` « Fiche : étoiles + 4 avis (2026-11-27) » en ligne, avec étoiles carrées façon Tildane, 4 avis sous la bande et avis du modèle en bas. Aucun avis ne cite Temu ou la Chine (2 172 relus). Ancien thème : `212286079301`.
