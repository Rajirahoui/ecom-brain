---
type: source
title: "Jotaroo SEO, neuf threads X (2023-2024)"
created: 2026-11-08
updated: 2026-11-08
tags: [seo, threads-x, debutant, canonique, images, longue-traine, emd, cannibalisation, pbn, 301]
sources: "[[raw/web/2026-11-08-seo-jotaro/jotaroo-x-canonique-2024-01-14]]"
auteur: "Jotaroo SEO (@JotaroSeo), consultant SEO, Head of SEO TrendTrack, agence seostronaute.io"
publie: "neuf threads du 2023-08-27 au 2024-08-10, clippings capturés par Raji en juin 2026, déposés le 2026-11-08"
conflit_interet: "faible sur les threads eux-mêmes (pédagogie gratuite), fort sur l'auteur (vend du conseil SEO). Deux threads sont tronqués par la capture : PBN après l'étape 3, bookmarklets avant le premier code."
---

# Jotaroo SEO, neuf threads X (2023-2024)

> [!note] Neuf fichiers, une page
> Même auteur, même format (threads de 300 à 600 mots), même niveau (débutant). Chaque claim porte l'URL de son thread. Les fichiers bruts sont dans `raw/web/2026-11-08-seo-jotaro/jotaroo-x-*.md`. La source dense du même auteur, « gros résultats en SEO sans backlinks » (2026), a sa propre page : [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks]].

## Résumé

Neuf rappels de fondamentaux : canonique, images, longue traîne et cocon, EMD, redirections 301, erreurs HTTP, cannibalisation, PBN, bookmarklets. Rien n'est mesuré, tout est affirmé. La valeur pour le vault tient dans deux contradictions (canonique sur Shopify, définition de la cannibalisation) et une convergence chiffrée (poids d'image). Le reste est déjà couvert par les concepts existants.

## Claims

### Canonique (2024-01-14, x.com/JotaroSeo/status/1746588502442061978)

- `asserted` : deux fiches produit au contenu et aux zones chaudes proches (slug, Hn) risquent d'être lues comme une seule page, « une des deux ne sera pas indexée », d'où une canonique « sur les deux ». Nuancé par l'auteur lui-même : « tu seras notifié en cas de potentiel problème sur la Search Console ». → concepts : [[Cannibalisation]]
- `asserted` : sur Shopify, poser la canonique via une app (SEO Manager). **Périmé** : Shopify émet `rel=canonical` sur chaque page nativement, relevé ce jour sur chateliers.com et calinuage.com (collections, fiches, articles). Aucune app n'est nécessaire.

### Images (2023-11-23, x.com/JotaroSeo/status/1727747607299072420)

- `asserted` : images « à 100 Ko maximum », WebP, nom de fichier descriptif (`glace-vanille.jpg`, pas `IMG001.jpg`), alt concis avec mot-clé naturel, compression via Squoosh, texte SEO autour de l'image, sitemap image limité aux images sur lesquelles on veut ranker. → concepts : [[Optimisation des images]]
- Convergence : La Meute 9.6 donne ~100 Ko cible, 200 Ko max, 300 Ko à la rigueur ([[wiki/sources/2026-08-14-la-meute-09-9-seo-on-site-05-6-optimisation-des-images|La Meute 9.6]]). Jotaroo est la borne la plus stricte du corpus. Obsess AI dit 500 Ko pour la source téléversée ([[wiki/sources/2026-11-08-obsessai-quatre-guides-shopify-seo|Obsess AI]]), voir la contradiction là-bas.

### Longue traîne et cocon (2023-09-19, x.com/JotaroSeo/status/1704180315529367915)

- `asserted` : tête trop concurrentielle (« café ») → viser une niche de la thématique (« tasse de café »), créer le contenu qui la capte, puis lier la fiche produit (« page mère ») en fin de chaque article (« page fille »), même thématique obligatoire. → concepts : [[Longue traîne]], [[Cocon sémantique]], [[Maillage interne]]

### EMD (2023-09-10, x.com/JotaroSeo/status/1700911646284116216)

- `asserted` : un domaine à mot-clé exact « n'a plus le même impact qu'avant mais reste très intéressant », deux mots-clés maximum, court et lisible, exemple de la SERP « taxis Paris » où le top 5 porte l'un des deux mots sauf G7 (marque). → concepts : [[EMD]]
- Position dans le vault : troisième voix pro-EMD, sur une question déjà réduite par [[wiki/sources/2026-08-14-la-meute-09-9-seo-on-site-03-4-choix-du-nom-de-domaine|La Meute 9.4]] (filtre Google 2012, bonus léger et décroissant, le vrai argument est le branding). Chateliers et Calinuage sont des marques, pas des EMD : décision prise, ce thread ne la rouvre pas.

### Redirections 301 (2023-10-08, x.com/JotaroSeo/status/1711073190003265965) et erreurs HTTP (2023-08-27, x.com/JotaroSeo/status/1695874054735982687)

- `asserted` : la 301 conserve le « jus de lien » d'une URL déplacée ; à poser lors d'une refonte, d'un changement d'URL, d'une fusion de pages ou de domaine. Un lien entrant vers une 404 ne transmet rien. « Toutes les pages 404 ne doivent pas être redirigées », il est parfois normal de laisser tomber une page. Outils : Screaming Frog, Search Console. → concepts : [[Maillage interne]]
- Application vault : les 18 collections Calinuage dépubliées le 04/11 sont volontairement laissées en 404 (0 impression sur 28 jours), conforme à cette réserve.

### Cannibalisation (2023-09-23, x.com/JotaroSeo/status/1705650658504745226)

- `asserted` : « plusieurs pages qui ciblent les mêmes mots-clés » = concurrence interne, dilution ; diagnostic : deux pages du site dans le top 10 du même mot-clé ; remède : maillage et cocon (page mère + satellites, exemple Core Web Vitals / LCP / FID). → concepts : [[Cannibalisation]], [[Cocon sémantique]]
- **Contradiction** avec [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page|SEO On-Site 1-21]] : la cannibalisation vient de l'intention partagée, pas du mot-clé commun. Deux pages sur le même mot avec deux intentions (guide et collection) ne se cannibalisent pas. Le vault garde la définition par l'intention ; la claim 2023 est conservée comme définition faible.

### PBN (2023-12-30, x.com/JotaroSeo/status/1741162519681511878, tronqué)

- `asserted` : réseau de sites thématiques pointant vers un site mère, « un véritable banger » pour l'e-commerce ; méthode : objectif, thématique commune, domaines expirés à historique propre. Capture interrompue à l'étape 3. → concepts : [[PBN]]
- Position dans le vault : l'achat de liens relève de l'axe 3 (risque assumé, écrit au dossier), voir `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite` § 3. Ce thread n'écrit ni le risque ni le coût : il ne change rien à l'arbitrage.

### Bookmarklets (2024-08-10, x.com/JotaroSeo/status/1822339825929703607, tronqué)

- Aucune claim : la capture s'arrête avant le premier bookmarklet. Seul reste le mode d'emploi (favori contenant du JavaScript, cliqué sur la page cible). À recapturer si le besoin apparaît.

## Contradictions repérées

| Sujet | Thread | Vault | Statut |
|---|---|---|---|
| Canonique sur Shopify | app nécessaire | native, vérifiée sur deux stores | thread périmé |
| Cannibalisation | mot-clé commun | intention commune | vault maintenu, claim gardée comme définition faible |
| Poids d'image | 100 Ko max | 100 à 300 Ko (La Meute), 500 Ko source (Obsess) | trois chiffres, le plus strict est ici |
| EMD | intéressant | bonus léger et décroissant | déjà tranché, décision marque |

## Hook opérationnel

`knowledge_domain: ecommerce` · cerveaux : INTENTION (canonique, cannibalisation, images), TECHNIQUE (images, 301). Rien à router vers un cerveau sous forme de règle nouvelle : les deux contradictions sont des confirmations de l'existant.
