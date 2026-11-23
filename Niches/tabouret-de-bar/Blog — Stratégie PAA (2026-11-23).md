---
type: seo
niche: "Tabouret de bar"
etape: "9 lancement (organique Google)"
page: "Blog « Actualités » (/blogs/actualites)"
created: 2026-11-23
updated: 2026-11-23
statut: "stratégie à valider par Raji — aucun article écrit"
tags: [tabouret-de-bar, seo, blog, paa]
---

# Blog — stratégie PAA (Google France)

> **Ce que c'est** : la liste des articles du blog, tirée des « Autres questions » (PAA) que Google France affiche sur nos sujets, avec leur ordre de publication et la page de la boutique vers laquelle chacun envoie.
>
> **État de la boutique au 2026-11-23** : vitrine ouverte, 131 produits actifs, 59 collections, blog « Actualités » créé et vide (0 article). Aucun risque de doublon entre articles pour l'instant.
>
> **Données** : `blog/_donnees-paa-2026-11-23/` (relevé brut `paa.json`, liste triée `questions.csv`, scripts).

## 1. La méthode

Source : formation La Meute, module Blogs, leçons 4 (« Trouver des sujets d'article ») et 9 (« Les PAA, une technique sous-cotée »).

- **Une PAA = un article.** Les questions viennent des données de Google : elles sont réellement tapées, et Google les juge liées au sujet.
- **L'entonnoir** : d'abord les PAA. Quand elles sont toutes traitées, les suggestions Google, puis les questions SEMrush, puis les idées d'IA. Ce document couvre la première marche.
- **Le but** : prendre la place du site qui répond aujourd'hui dans le bloc PAA. On note donc qui tient chaque question (colonne « Tient la place »).
- **Le relais vers la vente** : chaque article met en avant 1 ou 2 vrais produits et envoie vers une collection. Le trafic et le temps passé sur l'article renforcent la page liée.

### Comment le relevé a été fait

- Google France (`google.fr`, `hl=fr`, `gl=fr`), Chrome dédié, le 2026-11-23.
- **Sur « tabouret de bar » seul, Google France n'affiche pas de bloc PAA** : seulement Shopping et l'aperçu IA. On est donc parti de 46 requêtes en forme de question (hauteur, choix, matières, entretien, déco, usage, prix).
- Sur chaque page, les questions ont été cliquées une à une pour en faire apparaître d'autres, 14 clics par page : c'est la « technique de l'infini » de la leçon 9.
- Le relevé du 2026-11-11 (`04_CERVEAU_NICHE_ET_SOURCING/Recherches/_donnees-semantique-tabouret-2026-11-11/google_paa.json`) n'a pas été repris. Il mélangeait les vraies PAA avec des questions lues dans les extraits de résultats (peinture, linge, canapé…).

### Le tri

1. **Hors sujet retiré** : une question qui ne parle ni de tabouret, ni de chaise de bar, ni de bar, d'îlot ou de comptoir.
2. **Doublons fusionnés** : même question, autre tournure (« bar de 90cm » et « bar de 90 cm »). Pour les hauteurs, une question par hauteur de plan, parce que la réponse change (65 cm d'assise sous un plan de 90 cm, 75 à 80 cm sous un bar de 105 à 110 cm).
3. **Déjà en titre sur une collection** : 406 questions sont déjà posées en H2, H3 ou FAQ sur les 58 collections et l'accueil. Si une PAA y figure, l'article va plus loin que la section de la collection et envoie vers elle. Il ne la répète pas.
4. **Ordre de priorité** : d'abord les questions que Google affiche sur le plus de recherches, puis celles qui ont un volume SEMrush connu (onglet Blog du tableur du 2026-11-02), puis celles tenues aujourd'hui par de petits sites plutôt que par Leroy Merlin ou IKEA.

## 2. Le format d'un article

Le format déjà en place sur Le Sac Chat (`Personal-AI-Wiki/07-AI-Prompts-and-Workflows/Blog-SEO-Creation-Workflow.md` et `Personal-AI-Wiki/04-Content-and-SEO/Le-Sac-Chat-Blog-Editorial-Spec.md`), avec les règles du store tabouret :

- **H1 = la question PAA**, reformulée seulement si elle ne porte pas le mot-clé.
- **« tabouret de bar » dans chaque Hn, du H1 au H4**, accordé ou coupé (« tabourets de bar », « tabouret haut de bar »), sans commencer tous les H2 par le mot-clé suivi de deux-points.
- **Intro de 80 mots au plus**, qui donne la réponse dès la première phrase. Environ 6 H2 centrés sur la question du H1. FAQ finale de 5 vraies questions d'acheteurs (on peut y mettre les PAA voisines trop proches pour mériter leur propre article).
- **1 ou 2 vrais produits** de la boutique, placés juste après l'intro : image, alt, bénéfice court, bouton.
- **3 liens cliquables au plus**, boutons produits compris. Le lien principal est dans l'intro, vers la collection la plus proche de la question (colonne « Lien »).
- **`<strong>`** utiles au SEO : 2 ou 3 par grande section, bien répartis.
- Aucune section « Sources » visible, pas de tiret long, pas de lien TikTok.
- Couleurs de la boutique (celles de Maison Pavane depuis le 17/11) : liens et encadrés « Conseil » en `#281C12`, fond des encadrés `#F3EFEB`.
- **Image principale** générée pour l'article, sans visage visible, avec un tabouret qui ressemble au vrai produit mis en avant.
- **Jeu des devinettes** passé sur chaque texte avant publication (mot-clé « tabouret de bar » caché sous toutes ses coupures).
- Publication directe sur le blog « Actualités », sans date programmée. Indexation demandée dans la Search Console le jour même.

## 3. Les articles, par famille

> **Le relevé** : 71 recherches en deux passes (la 2e après un captcha), dont **34 ont affiché un bloc PAA**, ce qui donne **848 questions uniques**, dont 381 dans le sujet. Les 37 autres n'ont pas affiché de bloc. C'est le cas sur une formulation commerciale comme « tabouret de bar avec ou sans dossier », et aussi sur enfant, vérin, montage, déco industrielle, tendances, coin bar, pas cher, bar pro, table haute, velours, bois, petit espace et banc. Ces sujets passent à la marche suivante, celle des suggestions Google.
>
> **Ce que montre le relevé** : quelle que soit la question de départ sur le tabouret de bar, Google ressort **le même noyau** : quel tabouret choisir, la bonne hauteur, le prix, la taille idéale, la hauteur pour un bar de 90 ou de 110 cm. Ce noyau fait les premiers articles.

**Comment lire les tableaux**

- **Signal** : sur combien des 34 recherches Google a affiché la question (« 11 rech. »). « Rang 1 » veut dire que la question est affichée d'emblée, sans clic. On ajoute le volume SEMrush quand le tableur du 2026-11-02 en donne un.
- **Tient la place** : le site qui répond aujourd'hui dans le bloc, la place à prendre.
- **Lien** : la page de la boutique vers laquelle envoie le lien principal de l'intro. C'est une collection (`/collections/<handle>`), ou l'accueil avec l'ancre « tabouret de bar ».
- **Déjà sur la boutique** : la question est déjà posée en titre sur cette collection. L'article va plus loin et envoie vers elle.
- **P1** à écrire d'abord, **P2** ensuite, **P3** à la fin ou si le temps le permet.
- Les variantes notées sous un article ne font pas d'article à part. Elles vont en H2 ou dans la FAQ.

### 3.1 La hauteur (la plus grosse famille)

| # | Article (H1) | Signal | Tient la place | Lien | Déjà sur la boutique | P |
|---|---|---|---|---|---|---|
| 1 | Quelle hauteur de tabouret de bar choisir ? | 9 rech. pour « Quelle est la bonne hauteur pour un tabouret de bar ? », 10 tournures sans chiffre de plan au total · SEMrush « hauteur tabouret de bar » 1 460, « tabouret de bar quelle hauteur » 400, « hauteur assise tabouret de bar » 110 | delavelle-design.fr | accueil | — | P1 |
| 2 | Quelle hauteur de tabouret pour un bar de 90 cm ? | 17 rech., rang 2 (« table de 90 cm de haut ») + 9 rech. (« bar de 90cm ») · variantes 88 cm (8 rech.), 92 et 93 cm, plan de travail de 90 cm · SEMrush « tabouret de bar 90 cm hauteur » 40 | delavelle-design.fr, 4-pieds.com | tabouret-de-bar-65-cm | — | P1 |
| 3 | Quelle hauteur de tabouret pour un bar de 110 cm ? | 14 + 10 rech. · variante 105 cm (4 rech.) | delavelle-design.fr, jmf-mobilier.com, drawer.fr | chaise-de-bar | H2 « Quelle hauteur de chaise de bar pour un bar de 110 cm ? » (chaise-de-bar) | P1 |
| 4 | Quelle hauteur de tabouret pour un îlot central ? | recherche de départ (37 questions) · îlot de 92 cm (10 rech.), îlot de 90 cm (3 rech.) · « hauteur de tabouret idéale pour un îlot central », rang 1 | maisonpavane.com, chaisier.fr, 4-pieds.com | tabouret-de-bar-cuisine | angle chaise traité en H2 sur chaise-de-bar-cuisine | P1 |
| 5 | Quelles sont les dimensions standard d'un tabouret de bar ? | 12 rech. + 10 rech., rang 1 (« taille idéale d'un tabouret de bar ») · SEMrush « dimension tabouret de bar » 190 | osaupt.com, delavelle-design.fr | tabouret-de-bar-avec-dossier | — | P1 |
| 6 | Comment rehausser des tabourets de bar ? | 10 rech. · variante « chaises de bar » (2 rech.) | 4-pieds.com | tabouret-de-bar-reglable | — | P1 |
| 7 | Quelle hauteur de tabouret pour un bar de 100 cm ? | 7 + 3 rech. · SEMrush 30 | 4-pieds.com, chaiseprivee.fr | tabouret-de-bar-sans-dossier | H3 « comptoir de 100 cm » (tabouret-de-bar-sans-dossier) | P2 |
| 8 | Quelle hauteur de tabouret pour un bar de 95 cm ? | 6 rech., rang 1 | 4-pieds.com | tabouret-de-bar-reglable | — | P2 |
| 9 | Quelle hauteur de tabouret pour un bar de 85 cm ? | 7 rech. · variantes 80 cm (9 rech., rang 3), table de 85 cm (4 + 3 rech.) | delavelle-design.fr, 4-pieds.com | chaise-de-bar-reglable | — | P2 |
| 10 | Quelle hauteur pour un bar de cuisine ? | 9 rech., rang 2 (« taille idéale pour un bar ») + 5 rech. · comptoir de bar | ynspir.com, lafabriqueabois.com | tabouret-de-bar-cuisine | H2 hauteur de chaise de bar de cuisine (chaise-de-bar-cuisine) | P2 |
| 11 | Quelle est la hauteur standard d'un bar professionnel ? | 7 rech. | barcircus.com | tabouret-de-bar-professionnel | — | P2 |
| 12 | Quelle hauteur pour un plan snack ? | recherche de départ (41 questions) | lafabriqueabois.com | chaise-de-bar-65-cm | — | P2 |
| 13 | Quelle hauteur pour une table mange-debout ? | 7 rech. · « C'est quoi un mange-debout ? », « Quelle hauteur de tabouret pour mange-debout ? » (2 rech. chacune) | ynspir.com, matelpro.com | tabouret-de-bar-pliant | — | P2 |
| 14 | Quelle hauteur de table pour un tabouret de 75 cm ? | 1 rech., rang 2 | 4-pieds.com | tabouret-de-bar-metal | — | P3 |

### 3.2 Choisir et acheter

| # | Article (H1) | Signal | Tient la place | Lien | Déjà sur la boutique | P |
|---|---|---|---|---|---|---|
| 15 | Comment bien choisir son tabouret de bar ? | 14 rech., rang 1 (« Quel tabouret de bar choisir ? ») + 12 + 5 + 4 rech. · SEMrush « comment choisir hauteur tabouret de bar » 50, « choisir tabouret de bar » 40 | leroymerlin.fr | accueil | angle chaise traité en H2 sur chaise-de-bar | P1 |
| 16 | Quel est le prix d'un tabouret de bar ? | 17 rech. | ikea.com, mondedutabouret.fr | accueil | — | P1 |
| 17 | Où acheter une chaise de bar de 65 cm de hauteur ? | 11 rech., rang 3 · « Où trouver une chaise pour table haute de 90 cm ? » (11 rech.) · SEMrush « chaise de bar hauteur 65 cm » 350 | maisonpavane.com, la-galette-de-chaise.fr | chaise-de-bar-65-cm | — | P1 |
| 18 | Quelle différence entre un tabouret de bar et un tabouret de comptoir ? | recherche de départ (40 questions) · « hauteur standard d'un tabouret de comptoir », rang 1 | ikea.com | tabouret-de-bar-65-cm | — | P1 |
| 19 | Quel poids supporte un tabouret de bar ? | recherche de départ (43 questions) · « Quelles sont les chaises les plus solides ? » (4 rech.) | 4-pieds.com | tabouret-de-bar-metal | H3 sur chaise-de-bar, tabouret-de-bar-metal et tabouret-de-bar-pivotant | P2 |
| 20 | Où trouver un tabouret de bar pas cher ? | 7 rech. | idmarket.com | tabouret-de-bar-plastique | — | P2 |
| 21 | Chaise de bar ou tabouret de bar : quelle différence ? | 2 rech., rang 1 | dekoflix.com | chaise-de-bar | H2 « Chaise de bar ou tabouret : quelle différence ? » (chaise-de-bar) | P3 |
| 22 | Où trouver un lot de 4 tabourets de bar ? | 1 rech. | cdiscount.com | accueil | — | P3 |
| 23 | Qui fabrique les tabourets de bar ? | 6 rech. | chaises-nicolle.com | tabouret-de-bar-design-italien | — | P3 |

### 3.3 Confort et santé

| # | Article (H1) | Signal | Tient la place | Lien | Déjà sur la boutique | P |
|---|---|---|---|---|---|---|
| 24 | Un tabouret de bar fait-il mal au dos ? | recherche de départ (44 questions) · « Est-ce que le siège assis debout est bon pour les maux de dos ? », rang 1 · « Quelle chaise pour ne pas avoir mal au dos ? » (2 rech.) | pstformation.com, 4-pieds.com | tabouret-de-bar-avec-dossier | H3 sur tabouret-de-bar-sans-dossier et tabouret-de-bar-avec-dossier | P2 |
| 25 | Quel est le tabouret de bar le plus confortable ? | « Quelles sont les chaises les plus confortables ? », « Comment savoir si une chaise est confortable ? », « Quelle chaise est la plus confortable ? » (2 rech.) | ameublier.com, novomeuble.com, diotti.com | chaise-de-bar-confortable | H2 « Comment savoir si une chaise de bar est confortable ? » (chaise-de-bar-confortable) | P2 |
| 26 | Quelle hauteur d'assise pour une personne âgée ? | 5 rech., rang 2 · « Quelle chaise haute est adaptée aux personnes âgées ? », rang 1 | autonomia.org, aidealautonomie.net | chaise-de-bar-avec-accoudoir | H2 sur chaise-de-bar-avec-accoudoir | P2 |
| 27 | Quel tabouret de bar ergonomique choisir ? | 5 rech., rang 2 (« Quel est le meilleur tabouret ergonomique ? ») · tabouret selle, bienfaits d'un tabouret ergonomique | passionteletravail.fr, postureassise.com, wearewobblez.com | tabouret-de-bar-bois | — | P2 |

### 3.4 Entretien et réparation

| # | Article (H1) | Signal | Tient la place | Lien | Déjà sur la boutique | P |
|---|---|---|---|---|---|---|
| 28 | Pourquoi mon tabouret de bar descend-il tout seul ? | recherche de départ (42 questions), rang 1 · SEMrush « réparer vérin tabouret de bar » 60, « réparer tabouret de bar qui descend tout seul » 40 | 4-pieds.com | tabouret-de-bar-reglable | H3 « descend tout seul : est-ce réparable ? » (tabouret-de-bar-reglable) | P1 |
| 29 | Comment nettoyer des tabourets de bar ? | 5 rech., rang 2 | by-crea.com | tabouret-de-bar-tissu | — | P1 |
| 30 | Comment nettoyer un tabouret de bar en velours ? | recherche de départ (43 questions) · « Quel produit utiliser pour nettoyer du velours ? », rang 1 · « Comment protéger des chaises en velours ? » | madeintissus.fr, 4-pieds.com | tabouret-de-bar-velours | — | P1 |
| 31 | Comment nettoyer un tabouret de bar en simili cuir ? | recherche de départ (40 questions) · « meilleur nettoyant pour le simili cuir », rang 1 | materiel-tapissier.com, chaisebureau365.fr | tabouret-de-bar-cuir | H2 simili cuir blanc (chaise-de-bar-cuir) | P1 |
| 32 | Comment refaire l'assise d'un tabouret de bar ? | 6 rech., rang 3, + 4 rech. (« Comment recouvrir un tabouret de bar avec dossier ? », rang 1) · rénover un tabouret de bar · SEMrush « comment recouvrir un tabouret de bar avec dossier » 50, « comment changer assise » 40, « réparer assise » 40 | 4-pieds.com, manomano.fr | chaise-de-bar-tissu | — | P2 |
| 33 | Comment entretenir un tabouret de bar en rotin ? | recherche de départ (43 questions) · « Quel produit pour entretenir le rotin ? », rang 1 · rotin noirci, redonner vie | brindouest.com, fauvette.com | tabouret-de-bar-rotin | — | P2 |
| 34 | Comment changer le vérin d'un tabouret de bar ? | « Comment enlever un vérin ? », remplacement du piston · SEMrush « comment démonter un tabouret de bar » 60 | jungheinrich-profishop.fr | chaise-de-bar-reglable | — | P2 |
| 35 | Quels sont les inconvénients d'un tabouret de bar en simili cuir ? | 1 rech. (2 au relevé du 11/11) | fr.microfiber-leather.com | chaise-de-bar-cuir | — | P3 |

### 3.5 Extérieur

| # | Article (H1) | Signal | Tient la place | Lien | Déjà sur la boutique | P |
|---|---|---|---|---|---|---|
| 36 | Quelle matière pour un tabouret de bar d'extérieur ? | recherche de départ (41 questions) · « matière la plus résistante pour un salon de jardin », rang 1 | oviala.com, gammvert.fr | tabouret-de-bar-exterieur | angle chaise traité en H2 sur chaise-de-bar-exterieur | P2 |
| 37 | Comment faire un bar extérieur ? | 1 rech. | youtube.com | chaise-de-bar-exterieur | — | P3 |

### 3.6 Aménagement, couleurs et tendances

| # | Article (H1) | Signal | Tient la place | Lien | Déjà sur la boutique | P |
|---|---|---|---|---|---|---|
| 38 | Quels sont les tabourets de bar tendance en 2026 ? | 5 rech. au relevé du 11/11 · « chaises tendance 2026 », « chaise tendance du moment » (2 rech. chacune) · pics de recherche en novembre et janvier | boizar.com, rhinov.fr | tabouret-de-bar-design | — | P1 |
| 39 | Quel tabouret de bar pour une cuisine blanche ? | recherche de départ (42 questions) · « Comment rendre plus chaleureuse une cuisine blanche ? », rang 1 | so-deco.fr, 4-pieds.com | tabouret-de-bar-blanc-et-bois | un titre « cuisine blanche » sur 13 collections, aucune page qui les rassemble | P2 |
| 40 | Quelle couleur de tabouret de bar choisir ? | recherche de départ (44 questions) · « couleur tendance pour un bar », rang 1 | rhinov.fr | tabouret-de-bar-moderne | H3 couleur sur tabouret-de-bar-moderne | P2 |
| 41 | Comment aménager un bar dans sa cuisine ? | 3 rech. · profondeur d'un bar de cuisine | leroymerlin.fr, hemea.com | tabouret-de-bar-cuisine | — | P2 |
| 42 | Quel espace entre deux tabourets de bar ? | recherche de départ (42 questions) · « espace idéal entre chaque chaise » | — | tabouret-de-bar-sans-dossier | « combien de tabourets autour de l'îlot » en H2 ou H3 sur 4 collections : l'article parle d'espace, pas de nombre | P2 |
| 43 | Comment aménager une cuisine avec un îlot central ? | 1 rech. | — | chaise-de-bar-cuisine | — | P3 |

### 3.7 Enseignes et « où trouver » (comme les articles Zooplus, Jardiland ou Centrakor du Sac Chat)

Une question par enseigne, qui montre ce qu'on y trouve et ce que nous proposons à la place. Les faits restent vérifiables et aucune enseigne n'est dénigrée.

| # | Article (H1) | Signal | Tient la place | Lien | P |
|---|---|---|---|---|---|
| 44 | Où trouver des chaises de bar chez IKEA ? (+ tabourets de comptoir, tabouret blanc, tables de bar IKEA) | 9 + 4 rech. | ikea.com | tabouret-de-bar-scandinave | P2 |
| 45 | Où trouver un tabouret de bar chez Brico Dépôt ? | 7 rech. | — | tabouret-de-bar-industriel | P3 |
| 46 | Où trouver des tabourets de bar chez JYSK ? | 6 rech. | — | tabouret-de-bar-bois | P3 |
| 47 | Où trouver des tabourets de cuisine ? (question générale, tenue par La Redoute) | 6 rech. | laredoute.fr | tabouret-de-bar-cuisine | P2 |
| 48 | Où trouver des tabourets de bar chez Conforama ? | 2 rech. | conforama.fr | tabouret-de-bar-moderne | P3 |
| 49 | Où trouver des tabourets de bar réglables chez Maxi Bazar ? | 2 rech. | — | tabouret-de-bar-reglable | P3 |
| 50 | Où trouver un tabouret chez Gifi ? | 1 rech. | — | tabouret-de-bar-plastique | P3 |

### 3.8 Définitions

| # | Article (H1) | Signal | Tient la place | Lien | P |
|---|---|---|---|---|---|
| 51 | Quel est l'autre nom du tabouret de bar ? (+ « C'est quoi un tabouret ? », tabouret à trois pieds) | 2 rech. | dictionnaire.lerobert.com | accueil | P3 |

### 3.9 Écartées

- **Hauteur de chaise pour une table de 70 à 80 cm** (6 rech. pour la table de 80 cm) : ce sont des chaises de table classiques, à 45-50 cm d'assise. Nos réglables ne descendent pas sous 53 cm : l'article n'aurait aucun produit à proposer.
- **Chaises de bureau et ergonomiques** (vérin de chaise de bureau, meilleure chaise ergonomique 2026) : hors produit. Le remplacement du vérin passe dans la FAQ de l'article 34.
- **Plan de travail** (épaisseur, matière, profondeur), **peinture et couleurs de cuisine en général**, **table à manger** : hors sujet.
- **Couvre-tabouret de bar** (6 rech.) : la boutique n'en vend pas.
- **Chaises hautes pour bébé** (âge maximum, chaise évolutive, équivalent Stokke) : le « chaise haute » de ces questions est celui de l'enfant à table.
- Questions sans rapport (le poisson « bar », la rentabilité d'un bar).

## 4. Ordre de publication et rythme

**Décision de Raji (2026-11-23)** : un article par jour, en commençant par les P1 dans cet ordre. L'image principale se fait avec ChatGPT, dans le Chrome connecté (port 9280).

1. Quelle hauteur de tabouret de bar choisir ? (#1) : l'article pilier, qui envoie vers l'accueil.
2. Quelle hauteur de tabouret pour un bar de 90 cm ? (#2)
3. Comment bien choisir son tabouret de bar ? (#15)
4. Quels sont les tabourets de bar tendance en 2026 ? (#38) : à publier avant le pic de janvier.
5. Quel est le prix d'un tabouret de bar ? (#16)
6. Quelle hauteur de tabouret pour un bar de 110 cm ? (#3)
7. Pourquoi mon tabouret de bar descend-il tout seul ? (#28)
8. Où acheter une chaise de bar de 65 cm de hauteur ? (#17)
9. Quelle hauteur de tabouret pour un îlot central ? (#4)
10. Quelles sont les dimensions standard d'un tabouret de bar ? (#5)
11. Quelle différence entre un tabouret de bar et un tabouret de comptoir ? (#18)
12. Comment rehausser des tabourets de bar ? (#6)
13. Comment nettoyer des tabourets de bar ? (#29)
14. Comment nettoyer un tabouret de bar en velours ? (#30)
15. Comment nettoyer un tabouret de bar en simili cuir ? (#31)

Ensuite les P2 dans l'ordre des familles, puis les P3. À un article par jour, les 51 articles prennent environ 7 semaines. Ceux du second relevé s'insèrent selon leur priorité.

**Après les PAA**, la marche suivante de l'entonnoir est celle des suggestions Google (« comment tabouret de bar… », « quel tabouret de bar… »). Les 5 218 suggestions relevées le 2026-11-11 (`_donnees-semantique-tabouret-2026-11-11/suggest.json`) servent de point de départ, après retrait de celles déjà traitées.

## 5. Suivi

| Délai | Geste |
|---|---|
| J+0 à J+3 | Vérifier l'indexation, la demander dans la Search Console |
| J+7 à J+14 | Attendre les premières impressions, ne rien modifier |
| J+30 | Première lecture Search Console : la question apparaît-elle, à quelle position ? |
| J+60 à J+90 | Décider : enrichir, fusionner ou laisser |
