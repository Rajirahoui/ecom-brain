---
type: concept
title: SEO e-commerce — le canal de capitalisation
created: 2026-07-20
updated: 2026-07-20
tags: [seo, canaux-adjacents, long-terme, revente]
sources: [[05_CERVEAU_META_ADS/wiki/sources/2026-07-20-qamar-canaux-adjacents|2026-07-20-qamar-canaux-adjacents]]
---

# SEO e-commerce

Source : module 6 SEO de la formation Qamar (4 lecons, 1 h ; formateur distinct de celui des Ads). ⚠️ Niveau de confiance **asserted** plutot que cited : transcription degradee par endroits, formateur qui tatonne dans les interfaces en direct, et plusieurs contradictions internes (voir plus bas).

## Le principe : capitaliser, pas decouvrir

**Le SEO ne teste rien.** Il n'apporte aucun signal rapide ni aucun apprentissage produit — il capitalise sur ce qui est deja valide. Le module le presente d'ailleurs comme le mouvement que font les marques **deja stables en paid** : « pourquoi toutes les marques qui sont stables sur Facebook Ads, TikTok Ads... se dirigent vers le SEO ? Parce qu'entre **30 et 50 % de leur trafic** finit par en provenir » [00:36].

**Quand y aller** — trois conditions cumulatives, deduites de la logique du module :
1. La boutique tourne de facon **stable en paid** (produit valide, marge prouvee).
2. Il existe un **catalogue reel a indexer** — le module pose ~**100 produits** comme base.
3. On veut **reduire la dependance au CPM Meta** ou **preparer une revente**.

**L'argument financier no 1 : la revente.** Un site organique se revend a un multiple **d'environ x22 le benefice mensuel** (cas cite : 2 000-2 500 EUR/mois de benefice revendu 55 000 EUR ; projection a 10 000 EUR/mois → ~250 000 EUR). « Tu ne pourras jamais faire ca avec du Facebook, a part si tu fais vraiment des chiffres exceptionnels » [10:43].

Autres reperes : trafic SEO = **chaud/transactionnel** (contre froid sur Meta) · position 1 = **30-50 % des clics** du mot-cle · maintenance une fois positionne = quelques heures/mois · les positions ne se perdent que sur une grosse update Google ou apres 1-3 ans d'abandon · repartition de l'effort **50 % SEO / 50 % branding-conversion**.

## Recherche de mots-cles

| Type | Mots | Volume | Concurrence | Ou le placer |
|---|---|---|---|---|
| Courte traine | 1-2 | tres eleve | tres forte | **Page d'accueil** |
| Moyenne traine | 3-4 | moyen | moyenne | **Collections** |
| Longue traine | 4+ | bas | faible, tres qualifiee | **Fiches produits** |

Pipeline outils : **Google Suggest** (gratuit, point de depart) → Keywordtool.io (questions pour les blogs) → **SEMrush** (volumes, difficulte, Keyword Magic Tool) → **analyse des concurrents** via Recherche organique + export CSV → clusterisation pour batir le mega-menu et decider des collections. Alternatives : Ahrefs, Ubersuggest, Google Keyword Planner.

Criteres : **`NA` (jamais recherche) = a jeter, `0` (recherche de temps en temps) = a garder** s'il appartient au cocon semantique · difficulte « non definie » = opportunite · un volume bas n'est pas disqualifiant (170 de volume a suffi a ranker 1er en quelques semaines) · ~1 000 recherches/mois pour justifier une collection, sinon en faire un produit · **exclure les noms de marques et les produits sous licence**.

⚠️ **Une lettre ou un accent change le mot-cle** : « vetement japonais » et « vetements japonais » sont deux mots-cles distincts (1re page sur l'un, 2e page sur l'autre) → les traiter comme tels, sur des H2 separes.

## Optimisation on-site (Shopify)

- **Un seul H1 par page**, contenant le mot-cle principal. « Si tu n'as pas de H1, ta page ne vaut rien. » ⚠️ Sur Shopify, **une mise a jour de theme peut vider le H1** → verifier apres chaque update (extension SEO Meta in 1 Click).
- Hierarchie : H1 = mot-cle principal · H2 = sections de la home, collections mises en avant, titres de la description de collection (3-4 minimum) · H3 = titres produits et articles.
- **Home** : 700-1 000 mots minimum, ajuste sur les concurrents deja ranked.
- **Collection** : H1 = nom exact, puis 3-4 H2 portant chacun une variante du cocon (« kimono japonais femme », « homme », « traditionnel »...) → 5 mots-cles rankes avec une seule collection. Ordre des H2 = ordre des volumes.
- **Fiche produit** : H2 (mot-cle proche du titre) → paragraphe → H3 (autre mot-cle) → paragraphe → bullet points → paragraphe final de **maillage interne**.
- **Images** : alt text avec une variante differente par image → ranker dans Google Images.
- **URL (handle)** : pas d'accent, pas de majuscule, pas de chiffre. ⚠️ Shopify **supprime** les lettres accentuees au lieu de les translitterer (le « e » disparait) → corriger manuellement.
- **Maillage interne** : home → collections (5-10 liens max) · collections en **boucle fermee** (la derniere renvoie a la mere) · produits en **chaine ouverte**.
- **Blog** : methode **PAA** (People Also Ask) — article court repondant directement a une question du bloc « Autres questions posees » de Google, qui peut ranker en quelques jours. Inserer des fiches produits avec bouton d'achat plutot qu'un simple lien de collection.

## SEO off-site (backlinks)

Nuance importante du module : **avant, ranker sans backlinks etait impossible ; aujourd'hui un bon on-site suffit — les backlinks accelerent**.

Regles : « mieux vaut 10 liens de 10 sites differents que 100 liens d'un seul » (la diversite des sources prime) · 5 criteres d'un bon lien (pertinence thematique, autorite du site source, lien contextuel, ancre naturelle, trafic reel) · **les ancres sont la partie la plus risquee** : viser ~95 % d'ancres naturelles/generiques (« voir ici ») et une minorite d'ancres exactes — « si tu te loupes ici, tu peux litteralement te faire ban par Google » [07:44].

Gratuit et sans risque : creer des comptes reseaux sociaux et y poster du contenu (fait monter l'Authority Score). Inutile : les annuaires gratuits. Deconseille : l'achat de trafic.

## ⚠️ Reserves a porter au dossier

1. **Contradiction interne sur l'achat de backlinks** : le formateur classe l'achat de liens **dans le black hat** puis, une minute plus tard, affirme « c'est tout a fait en regle, Google ne banne pas les sites de vente de liens ». **C'est factuellement contestable** : les *link schemes* (liens achetes transmettant du PageRank) sont explicitement une violation des Spam Policies de Google, sanctionnable. Les deux claims sont conservees ; en pratique, prudence.
2. **Techniques datees et risquees** : le « pate de 300 mots en bas de home bourre de mots-cles en gras » et la consigne « ChatGPT, mets un maximum de mots-cles dans la meta description » relevent du **keyword stuffing**, liste dans les Spam Policies. Le module se contredit d'ailleurs (« tu ne mets pas des mots-cles pour mettre des mots-cles » en lecon 1).
3. **☪️ GATE HALAL — le meta title superlatif** : le module recommande des accroches type « **Le meilleur siwak de France** » parce que « ca ramene beaucoup de clics ». Superlatif non prouvable = claim mensonger → **a proscrire tel quel** ([[dropshipping-halal]] : claims vrais uniquement).
4. Point positif : le formateur qualifie lui-meme le black hat de « la plupart du temps haram, parce que tu essaies de contourner les regles » — cadrage coherent avec notre gate.
