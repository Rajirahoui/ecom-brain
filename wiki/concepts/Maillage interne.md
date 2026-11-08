---
type: concept
title: Maillage interne
aliases: [Internal linking, Liens internes, Jus SEO, Link juice, Transmission de jus]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, TECHNIQUE]
knowledge_domain: ecommerce
relations:
  - {type: complète, target: "[[Backlink]]"}
  - {type: permet, target: "[[Authority Score]]"}
  - {type: complète, target: "[[Ancre de lien]]"}
created: 2026-08-14
updated: 2026-11-08
tags: [seo, on-site, architecture, liens]
---

# Maillage interne

## Définition synthétique

Les liens d'une page vers une autre **à l'intérieur du même site**. Ce sont des backlinks internes : ils transmettent de la force — le « jus », dans le jargon — d'une page vers celle qu'on veut faire monter.

C'est le levier on-site le plus direct, parce qu'il ne dépend de personne d'autre : contrairement aux [[Backlink|backlinks]] externes, on le contrôle entièrement.

## Points importants

- **Règle centrale : une page qui fonctionne doit alimenter celles qu'on veut faire monter.** Repérer la page qui capte le plus de trafic, et lui faire pointer des liens vers les pages cibles.
- **Le [[Méga menu]] est le premier dispositif de maillage** du site, avant tout lien contextuel.
- **L'ancre compte autant que le lien.** L'ancre est le mot porteur du lien : « gigoteuse à pied » vers la collection gigoteuse à pied transmet un signal, « Tout » vers la même page n'en transmet aucun.
- **Le blog n'existe que par le maillage.** Un article informationnel attire du trafic ; sa raison d'être est de le rediriger vers les pages qui vendent.
- **On-site et off-site en une phrase** : « le on-site, c'est ce que tu dis de toi ; le off-site, c'est ce que les autres disent de toi. »
- **Chaque collection lie les autres de son axe** puis renvoie au niveau supérieur (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-17-preparer-son-mega-menu]] @00:03:28) `asserted`.
- **La bascule article → fiche produit** passe par une phrase de transition et un CTA, pas par un lien nu (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-15-strategie-semantique-2]] @00:02:25) `asserted`.
- **Le lien d'un article vers sa fiche produit a un double rôle** : répondre à la question du client — se poser en solution — et transmettre de la puissance à la page qui vend. (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:00:29) — `asserted`
- **Deux liens répétés vers la même cible dans un même article sont un défaut** — relevé tel quel lors d'une lecture de concurrent. L'ancre doit être descriptive, courte et cohérente avec la destination (cf. [[Ancre de lien]]). (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:03:40) — `asserted`
- Les liens depuis les articles qui rankent vers les pages business font « circuler en permanence » l'autorité vers les pages qui génèrent le chiffre ; « ta page boutique devient plus forte sans que tu aies fait quoi que ce soit dessus ». `asserted` (source: [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks]] § Étape 2)

## Méthodes

1. Identifier la page à plus fort trafic via l'onglet **pages** (et non mots-clés) de la recherche organique d'un outil SEO.
2. En analyser la structure, puis y placer des liens vers les pages à faire monter.
3. Soigner les ancres : le mot-clé cible, jamais un mot générique.
4. Depuis chaque article de blog, renvoyer vers une collection ou une fiche produit.
5. Dans le méga menu, ordonner les collections par volume décroissant — l'ordre est une transmission de force.
- Depuis un article, lier les articles du même univers et toujours la page commerciale ; ancre = sujet de la page cible, « jamais cliquez ici, jamais en savoir plus ». `asserted` (source: [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks]] § Étape 2)

## Chiffres

- 10 liens sortants — comptés dans la description d'une page de collection performante d'un concurrent — 2025-10 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-14-14-espionnage-et-empreinte-seo]] @00:09:04)

## Contradictions / points de vue

- **Structure Hn : la source recommande l'inverse de ce qu'elle observe.** Sur la page analysée, le concurrent place le titre en H1, les produits en H2 et les titres de description en H3. L'auteur recommande l'inverse — produits en H3, titres de description en H2 — tout en admettant que « les deux ça marche » (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-14-14-espionnage-et-empreinte-seo]] @00:07:58) `asserted`. À confronter au module SEO ON-SITE avant d'en faire une règle.

### La règle des deux liens et le plan de site HTML (2026-08-27)

⭐⭐ **Deux liens internes minimum par fiche produit** : un vers la **collection la plus profonde** du méga-menu qui contient ce produit, un vers le **produit suivant** de la même collection. Un troisième si un guide pilier à volume réel le justifie.

Trois précisions qui changent l'application :

- **C'est un minimum, pas une limite.** Un catalogue de 300 références peut justifier quatre liens — « ce n'est pas un chiffre qui, si on le dépasse, fait exploser le SEO ». Un seul lien gaspille la capacité de transmission.
- ⭐ **Chaque page doit recevoir autant de liens qu'elle en émet.** Une fiche reçoit depuis sa collection, les produits connexes et les guides.
- ⚠️ **Les liens du sitemap XML ne comptent pas** — « c'est juste un fichier qui indique à Google les URL à visiter ». Les compter donne l'illusion d'un maillage qui n'existe pas.

**Deux erreurs constatées en audit** : refaire un lien déjà présent des mois plus tard sans relire l'existant, et pointer vers un produit supprimé ou bientôt supprimé. L'ancre reste descriptive, placée haut dans la description, visuellement distincte — jamais un lien sec en fin de contenu.

⭐ **Le plan de site HTML est distinct du sitemap XML** — la traduction française les rend homonymes. Le premier est une **page** en pied de page, faite pour le visiteur ; le second un fichier d'URL à indexer. **Complémentaires, jamais substituables.** Usage tactique du plan de site : y loger les **collections volontairement absentes du méga-menu** (faible volume, qui y dilueraient la puissance), les guides importants et les pages hors menu. Il **réduit la profondeur de clics** et ouvre un second chemin d'accès (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page]] @00:00:30, @00:01:05) `asserted`.

## Sources

- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-14-14-espionnage-et-empreinte-seo]] @00:09:04 — la règle du jus, avec le comptage de liens observé.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-14-14-espionnage-et-empreinte-seo]] @00:06:52 — repérer la page la plus performante via l'onglet pages.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:02:44 — le méga menu comme dispositif de maillage.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:16:03 — le coût d'une ancre générique.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-01-1-vos-premiers-pas-dans-le-seo]] @00:21:59 — la formule on-site / off-site.
- [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:00:29 — le double rôle du lien article → produit.
- [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks (2026)]] § Étapes 2 et 3.5 — maillage article → page business, ancres descriptives.

## Concepts liés

- [[Backlink]] — relation déclarée `complète` : même mécanique, l'un interne et contrôlé, l'autre externe et subi.
- [[Authority Score]] — relation déclarée `permet` : le maillage répartit à l'intérieur du site l'autorité acquise à l'extérieur.
- [[Méga menu]] — voisinage : le principal réseau de liens internes.
- [[Intention de recherche]] — voisinage : c'est le maillage qui convertit le trafic informationnel en trafic transactionnel.
- [[Ancre de lien]] — `complète` : le seul terrain où l'on contrôle entièrement ses ancres.
- [[Mot-clé de collection]] — la page business qui doit recevoir les liens des articles.

