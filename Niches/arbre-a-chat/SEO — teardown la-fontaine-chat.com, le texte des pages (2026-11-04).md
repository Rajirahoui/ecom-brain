---
type: livrable
title: "SEO : teardown la-fontaine-chat.com, le texte des pages"
niche: arbre-a-chat
etape: 7a
releve: 2026-11-04
tags: [ecom, seo, teardown, concurrents, copy, collections, fiches, arbre-a-chat]
---

# SEO : teardown la-fontaine-chat.com, le texte des pages

> Boutique mono produit (fontaine à eau pour chat), Shopify, annoncée à au moins 1 vente par jour.
> Objet du relevé : ce que ses pages collection et ses fiches **écrivent**, mesuré, puis comparé mot pour mot à Chateliers.
> Ne refait pas `SEO : Carte mots-clés.md` ni `SEO : audit pages money et canonical (2026-10-13)` : il les prolonge sur le volet texte.

## 0. Sources et méthode

- Inventaire d'URL : `sitemap.xml` des deux domaines, 2026-11-04. la-fontaine-chat 245 URL, chateliers 106.
- Texte concurrent : `/collections.json?limit=250` et `/products.json?limit=250`, champs `description` et `body_html` intégraux. 16 collections, 45 fiches.
- Texte Chateliers : Admin API 2025-07, `descriptionHtml`, `seo`, métachamps `custom.h1` et `custom.texte_seo`. 9 collections, 38 fiches actives.
- Le métachamp `custom.texte_seo` est du **rich text (JSON)** : ses titres et son gras se comptent sur l'arbre JSON, pas sur du HTML. Un comptage de balises dessus rend 0 et fait croire à un texte plat.
- Non mesuré ici : le rendu des pages servies (les deux storefronts ont renvoyé 429 en série après le crawl) et la longueur de leurs 174 articles.

## 1. Les deux masses de texte, hors blog

| | la-fontaine-chat | Chateliers |
|---|---|---|
| Fiches | **19 315 mots** sur 45 fiches | 5 963 mots sur 38 fiches |
| Collections | **5 484 mots** sur 16 collections | 3 120 mots sur 9 collections |
| Total | **24 799 mots** | 9 083 mots |
| Médiane par fiche | **408 mots** (de 14 à 969) | 143 mots (de 77 à 271) |
| Collections textées | 11 sur 16 (322 à 1 165 mots) | 5 sur 9 (507 à 605 mots) |

Facteur 2,7 sur la masse, facteur 2,9 sur la fiche médiane. Sur les collections textées, la longueur est comparable : ce n'est pas là que l'écart se joue.

## 2. Le gabarit de leur fiche, bloc par bloc

Relevé sur les 45 fiches, exemple intégral : `fontaine-inox-3-2l-bec-robinet-dome-hublot-led-ronde`, 79,90 €.

1. **Trois lignes d'accroche** qui nomment les trois pièces visibles (bec robinet, dôme, hublot LED) et la contenance.
2. **Bloc specs en liste**, 7 lignes, une par champ : matière, capacité, sortie d'eau, niveau d'eau, alimentation, filtration, « idéale pour ».
3. **H2 « Comment ça marche ? (tout simplement) »** : le mécanisme en langage de cuisine, trois gestes en gras (« Vous remplissez le bac », « Vous branchez la prise », « L'eau monte au bec robinet et nappe le dôme »).
4. **Trois H3 de bénéfice** adossés à une matière réelle : inox 304 contre plastique, pompe submersible, entretien.
5. **Deux liens vers des fiches sœurs**, ancre descriptive (« la fontaine inox à bec robinet 2,2 L », « la fontaine inox 4 L sans fil »), posés dans le corps du texte.
6. **H2 « Que contient la boîte ? »**, 5 lignes. Présent sur **26 fiches sur 45**.
7. **H2 « Questions fréquentes »**, 5 H3 en questions, réponses de 2 lignes. Présent sur **26 fiches sur 45**.

Mesures : 4 à 7 H2, 6 à 8 H3, 14 à 22 items de liste, **gras médiane 4**, liens internes dans le corps médiane 1 (max 2).

Deux choses à noter, parce qu'elles contredisent l'idée qu'on se fait d'un store qui ranke :

- **Leur gras de fiche ne porte pas le mot-clé.** Il porte les gestes de l'utilisateur. Le mot-clé, lui, est déjà dans le titre du produit.
- **Aucune fausse urgence, aucun chiffre inventé, aucun avis fabriqué** dans le texte. La fiche vend par le mécanisme et par le contenu du colis.

## 3. Le gabarit de leur collection, bloc par bloc

Relevé sur les 11 collections textées, exemples : `fontaine-a-eau-pour-chat` (487 mots, 37 produits) et `fontaine-a-eau-pour-chat-en-ceramique` (475 mots, 9 produits).

- **5 H2, tous en question**, formulés comme des PAA : « Pourquoi utiliser une fontaine à eau pour chat ? », « Est-ce qu'une fontaine à eau est utile pour un chat ? », « Les chats préfèrent-ils une fontaine à eau ? », « Une fontaine à eau incite-t-elle le chat à boire ? », « Fontaine à eau ou bol pour chat ? ».
- **6 à 10 gras par texte, tous sur la requête**, déclinée en trois graphies dans la même page : `fontaine à eau pour chat`, `fontaine à eau chat`, `fontaine à eau chats`.
- **6 items de liste** qui tranchent un comparatif (bol contre fontaine, céramique contre inox).
- **1 lien vers une collection sœur**, ancre = le nom exact de la collection visée (« fontaine à eau pour chat en acier inoxydable »). Les 11 collections textées se maillent ainsi en chaîne.
- Collection `automatique` à part : 1 165 mots, 13 H2, un tableau. C'est leur page pilier.

Le texte lui-même est faible : tout est au conditionnel (« peut attirer », « souvent appréciée », « généralement adaptée »), aucun chiffre, aucune cote. Visiblement produit par IA, et bâclé par endroits (gras ouvert au milieu d'une phrase, espace avant la virgule : « une fontaine à eau chat , d'autres »). **La structure porte, pas la rédaction.**

## 4. Leur architecture de mots-clés, qui est la vraie réponse

- **16 collections sur un seul head term.** `fontaine a eau pour chat` plus un attribut : céramique, inox, plastique ABS/PP, sans électricité, silencieuse, automatique, électrique USB, sans fil, grande capacité, filaire. Plus 4 collections de consommables (filtres, pompes, kits de nettoyage, tapis anti-flaques) et une meilleures ventes.
- **45 fiches qui sont le même produit**, différenciées au titre : forme, capacité, bec, hublot, capteur. Titre médiane **73 caractères**, 26 titres sur 45 commencent par « Fontaine à eau pour chat ».
- **174 articles sur un seul blog `/blogs/infos`**, tous autour de l'hydratation du chat (longueur non mesurée).
- **Une page guide** (`/pages/guide-fontaine-chat`) et un **plan de site HTML** (`/pages/plan-du-site-la-fontaine-chat`), exactement les deux livrables que `Mots_Cles_SEO_GEO` § 6 prescrit.
- Prix : 42 fiches payantes, médiane **69,90 €**, de 12,90 à 129,90 €. Trois produits à 0 € servent de cadeaux (« Ebook : guide du propriétaire », « Kit de nettoyage offert »).

`fontaine a eau chat` pèse 27 100 recherches par mois (relevé du 13/10, carte de mots-clés § 9.3). Ils ont découpé ce volume unique en 16 pages d'atterrissage et 174 articles. **1 vente par jour sur un panier de 70 €, c'est le rendement d'une couverture de requêtes, pas d'une page bien écrite.**

## 5. Chateliers, la même mesure

| | la-fontaine-chat | Chateliers |
|---|---|---|
| H2 dans le texte de collection | 5 par texte, en questions | 5 par texte, en conseils |
| H3 dans le texte de collection | 0 (sauf pilier) | **4 à 8** |
| Gras dans le texte de collection | 6 à 10, sur la requête | **1** |
| Liens sortants du texte de collection | 1, vers une collection sœur | 3 à 4 |
| Collections sans aucun texte | 5 sur 16 (les dernières créées) | **4 sur 9** : `accessoires`, `hamac-chat`, `niche-pour-chat`, `frontpage` |
| FAQ dans la fiche | 26 sur 45 | **37 sur 38** (corrigé le 2026-11-04 après revue : la FAQ n'est pas dans la description mais dans une bande `fiche.bandes` rendue par `ch-fiche-socle.liquid`. Le relevé lisait le champ, pas la page) |
| Contenu du colis dans la fiche | 26 sur 45 | **17 sur 38** (corrigé le 2026-11-04 après revue : le relevé disait 0, le motif cherché ne voyait pas « Ce que vous recevez » ; 2 fiches de plus portent « Ce que c'est ») |
| Liens internes dans la description de fiche | médiane 1 | **0 sur 38** |
| Gras dans la fiche | médiane 4, sur les gestes | médiane 2 |
| Longueur de titre produit | médiane 73 c | médiane 45 c |

Deux réserves à tenir, sinon la comparaison ment :

- Notre fiche **rendue** porte des blocs que la description ne contient pas (formules, avis, caractéristiques, panneau conseils). Le « 0 FAQ » se lit sur le champ description, pas sur la page. À confirmer en page servie.
- Notre maillage entrant est déjà meilleur que le leur : 42 pages sources distinctes vers `arbres-a-chat`, dont 25 articles (audit du 13/10 § 4).

## 6. Ce qu'on prend, ce qu'on refuse

**On prend, dans cet ordre :**

1. **Le lien vers la fiche sœur, et lui seul.** ~~Le gabarit de fiche : contenu du colis, FAQ de 5 questions, mécanisme.~~ **Révisé le 2026-11-04 après revue.** Le contenu du colis et la FAQ sont déjà sur nos pages : 17 fiches portent une liste « Ce que vous recevez » dans leur description, et 37 sur 38 portent une bande `faq` rendue par `ch-fiche-socle.liquid` depuis le métachamp `fiche.bandes`. Les ajouter dans la description a posé une seconde FAQ, une seconde liste de colis et une contradiction sur le contenu du carton, corrigées le même jour. Ce qui manquait vraiment, et que la section générique ne rend pas, ce sont les deux liens internes du § 6 de `Mots_Cles_SEO_GEO` : zéro `/products/` et zéro `/collections/` dans les 38 descriptions. C'est la seule chose qui a été posée.
2. **Le gras sur la requête dans les textes de collection.** Nous en posons 1, la zone chaude est vide. Le plafond du vault est de 2 à 6 par texte, jamais dans un Hn.
3. **La chaîne de liens entre collections sœurs**, ancre = le nom de la collection visée.
4. **Les 4 collections nues.** `accessoires` et `frontpage` ont une ligne dans la carte de mots-clés, `hamac-chat` et `niche-pour-chat` n'en ont aucune : deux collections en ligne sans requête attribuée, donc hors contrat.

**On refuse :**

- Les trois graphies du mot-clé en gras dans la même page. C'est du bourrage, et notre règle dit que chaque occurrence doit avoir une utilité de lecture.
- Leur rédaction au conditionnel. Interdite par les règles anti IA et par la règle « zéro aveu d'ignorance » de la fiche produit.
- Leur découpage de collections par attribut mécanique appliqué tel quel : chez eux l'attribut est le critère d'achat (matière, capacité, alimentation), chez nous le critère est le gabarit du chat et la place au sol. Le découpage se juge sur le volume relevé, pas sur leur plan.

## 7. Ce qui reste à mesurer

- Longueur et plan de leurs 174 articles : c'est leur moteur principal, et il n'est pas chiffré ici.
- Nos fiches en page servie, pour trancher le « 0 FAQ » et le « 0 lien interne » sur le rendu et non sur le champ.
- Leur trafic réel : aucune donnée, la vente par jour est déclarative.
