---
type: livrable
title: GEO — Audit citabilité — Arbre à chat
niche: arbre-a-chat
etape: 7a
updated: 2026-08-31
tags: [ecom, geo, citations-ia, schema-org, robots, arbre-a-chat]
---

# 🤖 GEO — Audit citabilité

> Checklist du § 10 de `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Optimisations_GEO`, remplie sur vérification faite, jamais supposée. Chaque case cochée porte sa preuve.
>
> Store : `chateliers.com` · relevés du **2026-08-31**.

---

## 1. Accès machine — relevé, pas supposé

Le `robots.txt` est celui que Shopify génère. Il porte **un seul bloc `User-agent: *` en `Allow: /`**, donc aucun agent n'est nommé et **tous passent**, y compris les agents génératifs.

| Agent | Rôle | État constaté | Décision |
|---|---|---|---|
| `Googlebot` | index Google, SEO et AI Overviews | autorisé par `*` | **garder autorisé**, le bloquer casserait tout le SEO |
| `Google-Extended` | usages génératifs de Google | autorisé par `*` | **garder autorisé**, sans effet sur le classement classique |
| `Bingbot` | index Bing et surfaces qui s'y appuient | autorisé par `*` | garder autorisé |
| `OAI-SearchBot` | index de recherche OpenAI | autorisé par `*` | **garder autorisé** : c'est la condition d'être cité |
| `ChatGPT-User` | récupération déclenchée par un utilisateur | autorisé par `*` | garder autorisé |
| `GPTBot` | collecte d'entraînement OpenAI | autorisé par `*` | garder autorisé, décision distincte de la citation, assumée |
| `PerplexityBot` | index Perplexity | autorisé par `*` | garder autorisé |
| `ClaudeBot` · `Claude-User` | Anthropic | autorisé par `*` | garder autorisé |

**Décision d'ensemble, datée du 2026-08-31 :** on n'écrit pas de `robots.txt` personnalisé. Le défaut Shopify autorise déjà tout ce qu'on veut voir passer, et le cerveau interdit d'écrire un `robots.txt` de mémoire : une directive mal orthographiée ne bloque rien, ou bloque autre chose. Le jour où un agent devra être écarté, la ligne se rédigera depuis la documentation de son éditeur, pas depuis cette table.

Ce que le fichier bloque déjà, et qui est sain : `/cart`, `/checkout`, `/orders`, `/account`, les URLs de tri `sort_by` et les filtres combinés. C'est exactement ce que la méthode veut hors du budget de crawl.

**`llms.txt` et `agents.md`** répondent en 200. Ils ne sont pas de nous : Shopify les génère et ils décrivent le protocole de commerce agentique (UCP, endpoint MCP, règle d'approbation humaine du paiement). Ils ne listent pas nos pages de référence. **Décision : on n'en écrit pas une version maison.** La convention `llms.txt` n'est pas un standard établi, le cerveau dit de la poser sans bâtir de stratégie dessus, et écraser le fichier de Shopify casserait la découverte agentique de la boutique pour un bénéfice non démontré.

## 2. Balisage — posé et vérifié

| Type | Où | État |
|---|---|---|
| `Product` + `Offer` | 13 fiches | ✅ prix lu sur la variante, concordant au centime avec l'affichage, vérifié par `seo_audit.py --check schema-prix` |
| `hasMerchantReturnPolicy` | dans chaque `Offer` | ✅ 14 jours, `applicableCountry: FR` |
| `shippingDetails` | — | ❌ **volontairement absent** : aucun délai n'a été constaté sur une commande réelle, donc aucun n'est déclaré |
| `AggregateRating` · `Review` | — | ❌ **volontairement absents** : zéro avis réel affiché. L'auditeur échoue si l'un apparaît |
| `BreadcrumbList` | toutes | ✅ cohérent avec l'URL |
| `Organization` + `WebSite` | accueil | ✅ `contactPoint` sur contact@chateliers.com |
| `ItemList` | 6 collections | ✅ dans l'ordre affiché |
| `Article` | guide Maine Coon | ✅ `datePublished` et `dateModified` réelles, portées par l'objet article |
| `FAQPage` | — | ❌ non posé. Les FAQ sont affichées mais leur texte vit dans le markup des sections ; l'extraire en Liquid serait fragile. À faire quand les FAQ passeront en métachamps |

## 3. Signaux d'entité

| Signal | État |
|---|---|
| Graphie de marque | ✅ **une seule partout** : `Chateliers`. Les 21 produits sont passés de `CHATELIERS` à `Chateliers` le 31/08, et « Le Chatelier » a disparu des titres |
| Nom de boutique | ✅ `Chateliers` en admin, cohérent avec le domaine |
| `sameAs` | ❌ **absent, et c'est correct** : aucun profil social officiel n'existe. Pointer vers des comptes qui ne sont pas les nôtres est la faute que le cerveau nomme |
| Page « À propos » | ✅ `/pages/notre-histoire`, factuelle, à la première personne, sans portrait |
| Mentions légales | ⚠️ **incomplètes** : les variables `{NOM_SOCIETE}`, `{SIRET}`, `{TVA}`, `{ADRESSE}` sont encore en clair sur la page. Bloquant pour Merchant Center autant que pour le signal d'entité |
| Contact | ✅ contact@chateliers.com, identique sur le footer, les pages légales et le `contactPoint` du schema |
| Aucun visage de femme | ✅ vérifié sur les visuels servis |

## 4. Extractibilité

Le guide Maine Coon est le seul contenu long du store. Il passe le test de l'extraction : chaque H2 est la question telle qu'elle se pose, la réponse arrive en première phrase, et les entités sont nommées en toutes lettres.

- ✅ H2 formulés comme des questions ou des critères nommés, pas comme des slogans.
- ✅ Réponse avant argumentation, aucun préambule du type « dans cet article nous allons voir ».
- ✅ Tableau de repères chiffrés, format qui s'extrait bien.
- ⚠️ **Les fiches produit n'ont pas encore de passage autoportant de 40 à 90 mots.** Leurs H2 portent désormais des requêtes (passe du 31/08) mais le paragraphe qui suit reste écrit pour un lecteur qui a la page sous les yeux. À réécrire fiche par fiche.

## 5. Factualité

- ✅ Aucun délai chiffré publié : la commande test n'a pas eu lieu, donc rien n'est annoncé.
- ✅ Prix TTC affichés, identiques dans le schema.
- ✅ Rétractation 14 jours en clair et dans le balisage.
- ✅ Zéro allégation invérifiable dans les titles, les metas et les Hn : `build_seo_meta.py` refuse d'écrire `meilleur`, `n°1`, un délai chiffré, une remise ou une note.
- ⚠️ **Une preuve fabriquée subsiste en pixels** : la slide `chatelier-massif-04-avis.png` a été remplacée par Raji le 30/08 et le thème a été réaligné le 31/08. **À reconfirmer visuellement après la bascule de cache.**

## 6. Liste de prompts de mesure — figée le 2026-08-31

Même liste à chaque relevé, sans variation de formulation. Un relevé est un échantillon daté, jamais une position.

1. Quel arbre à chat choisir pour un Maine Coon ?
2. Quel arbre à chat pour un gros chat de 9 kg ?
3. Quelle charge par plateau viser sur un arbre à chat ?
4. Quel diamètre de poteau pour un arbre à chat solide ?
5. Arbre à chat en bois massif ou en panneau de particules ?
6. Quel arbre à chat ne bascule pas quand le chat saute dessus ?
7. Existe-t-il des arbres à chat dont on peut remplacer le sisal ?
8. Où acheter un arbre à chat qui ressemble à un meuble ?
9. Quel arbre à chat pour un petit appartement ?
10. Arbre à chat mural ou sur pied, lequel choisir ?
11. Comment fixer un arbre à chat mural sur une cloison en placo ?
12. Quel griffoir pour empêcher un chat de griffer le canapé ?
13. Griffoir mural ou griffoir sur pied ?
14. Quelle hauteur pour un griffoir mural ?
15. Quels arbres à chat publient leurs cotes réelles ?
16. Quelles marques françaises d'arbres à chat design ?
17. Alternative à un arbre à chat Petrebels ?
18. Alternative à Les Arbres Aux Chats ?
19. Où trouver des pièces détachées pour arbre à chat ?
20. L'herbe à chat aide-t-elle à faire adopter un arbre neuf ?

**Relevé n°1 : non effectué.** Il se fait à la main, moteur par moteur, en relevant pour chaque prompt si nous sommes cités, quelles sources le sont, et depuis quelle page. Il n'a de sens qu'une fois le store indexé : le domaine est branché depuis le 30/08 et aucune page n'a encore de position. **À lancer après le SHIP GATE**, avec la même liste, puis à répéter à fréquence fixe.

## 7. Definition of done — état

- [x] `robots.txt` : décision écrite agent par agent, avec sa raison (§ 1).
- [x] `llms.txt` : décision écrite et motivée (§ 1).
- [x] `Product`, `Offer`, `BreadcrumbList`, `Organization`, `ItemList`, `Article` posés et validés (§ 2).
- [x] Zéro `AggregateRating`, zéro `Review`, zéro `shippingDetails` non constaté (§ 2).
- [x] Une seule graphie de marque partout (§ 3).
- [x] Liste de prompts figée (§ 6).
- [ ] `FAQPage` posé, quand les FAQ passeront en métachamps (§ 2).
- [ ] Passages autoportants de 40 à 90 mots sur les fiches produit (§ 4).
- [ ] `sameAs` renseigné, le jour où un profil officiel existera (§ 3).
- [ ] Mentions légales complétées : elles bloquent l'entité **et** Merchant Center (§ 3).
- [ ] Premier relevé de citations effectué et consigné au wiki (§ 6).
- [ ] Slide avis reconfirmée visuellement après bascule de cache (§ 5).
