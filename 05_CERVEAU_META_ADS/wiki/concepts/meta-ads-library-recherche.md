---
type: concept
title: Meta Ads Library comme outil de recherche
created: 2026-07-19
updated: 2026-11-03
tags: [meta-ads, ads-library, spy-tools, recherche-produit]
sources: [[05_CERVEAU_META_ADS/wiki/sources/2026-07-19-qamar-recherche-produit-module|2026-07-19-qamar-recherche-produit-module]], [[2026-11-03-qamar-v2-recherche-produit]], [[2026-11-03-qamar-v2-analyse-concurrentielle]]
---

# Meta Ads Library comme outil de recherche

La bibliotheque publicitaire Meta = la source de verite : elle contient TOUTES les pubs actives (les spy tools en ratent). Source : module 1 Qamar Ecom (videos 011, 014, 023). Claims cited.

<!-- v2:2026-11-03-qamar-v2-analyse-concurrentielle -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> Analyse de marché v2 (vidéo 023, 52 min) :
> - **Toujours trier par impressions décroissantes** ; piège des « 20 ads en impression » mises en tête pour leurrer [023 03:48-04:15].
> - Mots-clés anglais en **tous pays**, puis repérer où vend chaque annonceur, puis vérifier en **pays exclusif** ; en langue nationale, la langue cible déjà le pays (FR = France, Belgique, Suisse) [023 15:04 ; 43:23].
> - Compter les inactives **du produit** (vérifier ce qu'elles vendent) [023 44:35-46:24].
> - **Signal de marché vide** : en tri par impressions sur un pays, si la pub en tête n'a que quelques jours, personne ne dépense sur ce pays [023 41:07-42:06].
> - À doubler avec TrendTrack (Explorer > Ads > Meta, tri Launch Date, Meta Analytics > Landing Page) [024].
> Source : [[2026-11-03-qamar-v2-analyse-concurrentielle]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


<!-- v2:2026-11-03-qamar-v2-recherche-produit -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> En v2, l'Ads Library **n'est plus une méthode de découverte** (TrendTrack : « 4 h vs 30 min » [010 01:56]) mais l'outil de **vérification** de chaque candidat :
> - compter les **ads actives depuis plus d'un mois** : filtre actif, tri **« plus récentes »**, descendre et compter [012 04:12] ;
> - ads inactives : filtre « inactive » ;
> - enregistrer le lien trié par **impressions** (les meilleures pubs en haut) [012 07:30] ;
> - additionner les ads de toutes les pages Meta d'un annonceur (Angle Switch) [015 08:56].
> Source : [[2026-11-03-qamar-v2-recherche-produit]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## Techniques

- Recherche par **domaine nettoye** (sans https:// ni slash final), puis « View Ads » sur la page de la marque : le compte d'ads peut passer de 40 a 150 car certaines pubs renvoient vers des advertorials (ClickFunnels) et non la page produit.
- Recherche par **mots-cles** : generiques e-com (free shipping, % off, get yours, click below) + mots-cles de niche (doc fourni par la formation ; en generer via ChatGPT). Multi-langues (fr/en/de) pour couvrir les marches.
- Filtres : ads **actives** + **date de creation > 2 semaines** (une pub active depuis 2 semaines+ ramene des ventes, sinon elle aurait ete coupee — [01:08]).
- Mention « **4+ publicites utilisent ce contenu** » = crea dupliquee dans plusieurs ad sets car elle performe.
- Recherche SANS filtre actif (023) : verifier ce qui s'est passe recemment — si les lancements recents bien executes ont toutes leurs ads inactives, le produit ne prend plus.
- Espionner le leader : reperer ses mots-cles → les chercher dans la Library → recenser qui tourne et sur quels marches (concurrents surtout anglophones = opportunite France).

## Seuils de lecture

- Ad active > 1 mois = concurrent forcement rentable (011, [01:28]).
- Pub > 3 semaines-1 mois = phase de testing du concurrent validee (023).
- Ratios actives/inactives : [[ratio-ads-actives-inactives]].

## ⚠️ Le hack anti-espionnage : les pubs « objectif Impressions » (coaching 148)

Piege tendu volontairement par certains annonceurs : ils lancent des pubs en **objectif Impressions a ~10 EUR/jour**. Ces pubs ne vendent rien, mais elles **remontent en tete du tri par impressions decroissantes** — et les copieurs repliquent la mauvaise crea.

> « Les gens vont croire que c'est elle la winneuse, alors qu'en fait la winneuse elle est peut-etre trois ou quatre publicites derriere » [13:40].

**Parade : croiser DEUX tris.**
1. **Impressions decroissantes** dans la Library (disponible si la page n'est pas US).
2. **Anciennete de diffusion** via TrendTrack — une pub qui tourne **depuis longtemps** a forcement de la traction, personne ne finance une perte dans la duree.

C'est le recoupement des deux qui identifie la vraie gagnante.

## Trouver les leaders quand on n'y arrive pas (coaching 135)

Probleme frequent : on tombe sur un produit mais on ne trouve pas ses gros concurrents. Trois methodes, dans l'ordre :

1. **Taper les mots-cles du produit dans la Library** — « c'est la meilleure facon ». Faire l'effort d'en essayer **plusieurs**, et surtout de **reprendre la phrase la plus repetee dans l'ad copy du concurrent connu** et de la chercher telle quelle.
2. **Se faire retargeter volontairement** : aller sur la boutique du concurrent trouve, **ajouter le produit au panier, avancer jusqu'au checkout, puis quitter**. Les autres vendeurs du meme produit apparaitront ensuite dans le feed.
3. Chercher le produit sur Google, Instagram et Facebook — le feed finira par en montrer d'autres.

## Verifier CE que vendent les ads — recherche par URL de destination (session 2026-07-21)

Le comptage d'ads d'une PAGE ne dit pas sur quel PRODUIT elles portent. Sur un site multiproduits, la preuve n'est valable que si la majorite des pubs porte sur LE produit vise (cf [[preuve-concurrent-part-de-zero]]). Methode de verification, plus fiable que juger les videos a l'oeil :

1. Chercher **l'URL exacte de la page produit** en `keyword_unordered` dans la Library (ex. `vitivie.com/products/antivol-pro`) : la Library compte les ads dont le lien de destination contient cette URL.
2. Ajouter `start_date[max]` pour compter combien de ces ads ont plus d'un mois.
3. Si la recherche par URL ne renvoie rien (URL non indexee), ouvrir la page d'ads de l'annonceur et **extraire les liens sortants reels des cartes** (`l.facebook.com/l.php?u=` decode) pour identifier la destination.

**Cas d'ecole (2026-07-21, asserted, verifie en session)** : vitivie.com affichait 180+ ads actives et on lui attribuait l'antivol de volant. Verification par URL : `products/antivol-pro` = **0 ad active**, `products/tracker-gps` = **180 actives dont 130 > 1 mois**. La vraie preuve etait le traceur GPS — l'antivol n'etait qu'un produit secondaire du catalogue. Une pub, quel que soit son contenu video, vend le produit vers lequel elle redirige.

## Regle d'or

Seul Meta compte pour l'analyse concurrentielle — Amazon, Google Shopping, Snap ne sont PAS des concurrents au sens de la methode (coaching 022). « Dans la bibliotheque publicitaire, il faut se perdre, il faut se balader » (014, [14:25]).
