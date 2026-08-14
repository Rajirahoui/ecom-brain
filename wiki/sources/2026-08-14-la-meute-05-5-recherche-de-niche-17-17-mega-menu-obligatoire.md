---
type: source
title: "La Meute 5.17 — Méga menu (obligatoire)"
created: 2026-08-14
updated: 2026-08-14
tags: [la-meute, mega-menu, shopify, architecture, maillage-interne]
sources: "[[raw/transcripts/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]]"
auteur: "La Meute — coach (non nommé dans la leçon)"
publie: 2025-10
duree: 00:17:29
conflit_interet: "lien d'affiliation Shopify (1 €/mois pendant 3 mois) poussé dans la leçon ; formateur vendant l'accès à sa communauté"
---

# La Meute 5.17 — Méga menu (obligatoire)

## Résumé

Construction du méga menu, présentée comme le point de passage entre la recherche de mots-clés et le build Shopify. Changement de voix : la leçon est donnée par un autre coach que le reste du module.

Elle apporte deux choses au vault : la doctrine collections mères / filles, et un **défaut connu du thème Dawn** avec son contournement — et le coût SEO de ce contournement.

## Claims

- **[00:00:21]** `asserted` — Prérequis posés : la niche, la recherche de mots-clés triée (savoir quel mot-clé devient collection et lequel est réservé à autre chose), et Shopify. Le méga menu est la première brique concrète du site. → concepts: [[Méga menu]], [[Mot-clé de collection]]
- **[00:02:27]** `asserted` — **Force n°1 : le maillage interne.** Le méga menu est un dispositif de liens internes, pas une simple navigation. → concepts: [[Méga menu]], [[Maillage interne]]
- **[00:02:44]** `asserted` — **Force n°2 : l'effet de groupe.** Regrouper les collections par axe (par âge, par épaisseur, par saison) fait que les pages d'un même axe se renforcent mutuellement — chaque collection pointant vers ses sœurs. C'est ce regroupement qui produit la puissance, pas la liste. → concepts: [[Méga menu]], [[Maillage interne]]
- **[00:04:12]** `asserted` — **Ordre des collections = ordre de transmission du jus.** La première position transmet le plus de force. Règle SEO : placer d'abord la collection au plus fort volume. Règle e-commerce : placer d'abord la plus rentable. Pour un site neuf sans données de vente, appliquer la règle SEO ; basculer sur la rentabilité une fois les best-sellers connus. → concepts: [[Méga menu]], [[Maillage interne]], [[Mot-clé de collection]]
- **[00:05:07]** `asserted` — Un site sans méga menu n'est pas une boutique. Même en mono-produit, il en faut un, ne serait-ce que pour les pages contact et « qui sommes-nous », qui portent la confiance. → concepts: [[Méga menu]]
- **[00:06:13]** `asserted` — Outil de conception : **MindMaster**, en mode **organigramme** et non carte mentale, pour obtenir un rendu proche de la structure Shopify. Les volumes de chaque mot-clé doivent y figurer. → concepts: [[Méga menu]]
- **[00:06:39]** `asserted` — Contrainte de cohérence : n'utiliser **qu'une seule source de volumes** (SEMrush ou Ubersuggest, pas les deux mélangées), pour que les rapports entre collections restent comparables. Cohérent avec l'écart d'un tiers mesuré en leçon 15. → concepts: [[Volume de recherche]]
- **[00:08:23]** `asserted` — **Collections mères et filles.** La mère est la collection à plus fort volume, celle sous laquelle les autres peuvent se ranger ; les filles sont ses déclinaisons. → concepts: [[Collection mère et fille]], [[Méga menu]]
- **[00:10:24]** `asserted` — Nuance : il est acceptable qu'une fille ait plus de volume que sa mère (« gigoteuse bébé fille » > « gigoteuse bébé »). Ce qui ne l'est pas, c'est d'inverser la hiérarchie logique — on ne met pas « gigoteuse fille » au-dessus de « gigoteuse bébé ». **La logique prime sur le volume dans le choix de la mère.** → concepts: [[Collection mère et fille]]
- **[00:11:05]** `asserted` — Solution de repli quand aucune collection ne peut servir de mère : créer des entrées de regroupement sans volume propre (« par saison », « par âge », « par TOG ») comme têtes de colonne. Présenté par l'auteur comme moins bon en SEO, et fait par facilité dans son propre exemple. → concepts: [[Collection mère et fille]], [[Méga menu]]
- **[00:11:44]** `asserted` — **Réserve sur l'usage d'un LLM.** À n'employer qu'en dernier recours pour construire le méga menu, parce qu'il produit le même découpage pour tout le monde (« tri par fonction », « tri par… »). Le méga menu doit être personnalisé. Même risque de banalité que pour les niches en leçon 9. → concepts: [[Méga menu]]
- **[00:13:37]** `asserted` — Mise en œuvre Shopify : Contenu → Menus → **Menu principal**. Les collections doivent exister avant d'être liées. L'imbrication mère/fille se fait en déplaçant l'élément vers la droite dans la liste. → concepts: [[Shopify]], [[Méga menu]]
- **[00:15:42]** `asserted` — **Défaut du thème Dawn.** Cliquer sur une collection mère n'ouvre pas la collection : ça déroule seulement le sous-menu. Contournement : mettre `#` sur la mère et créer une entrée fille « Tout » pointant vers la vraie collection. → concepts: [[Shopify]], [[Méga menu]]
- **[00:16:03]** `asserted` — **Coût SEO du contournement, explicité par l'auteur.** L'ancre porte le mot « Tout » au lieu du mot-clé de la collection, ce qui dégrade le signal. La solution propre est de corriger le thème en Liquid ; une vidéo dédiée est annoncée. → concepts: [[Maillage interne]], [[Shopify]]
- **[00:17:15]** `asserted` — Règle finale : ranger les collections filles par ordre de volume décroissant. → concepts: [[Méga menu]], [[Mot-clé de collection]]

## Contradictions repérées

- **⚠️ Le site de référence du module viole le gate HALAL — constat visuel, non dit à l'oral.** Voir la section suivante. C'est la contradiction la plus importante de tout le module : `sac-cabine.com` est tenu en exemple sur 17 leçons, et sa page d'accueil porte un compteur à rebours et des prix barrés permanents.
- **Convergence avec `Code_Theme_Liquid`** — le défaut Dawn de `@00:15:42` et son coût d'ancre relèvent exactement de la doctrine Liquid du cerveau TECHNIQUE. À verser dans la recette de build : **corriger le thème plutôt que contourner**, l'auteur le recommande lui-même.
- **Cohérence avec la leçon 15** — l'exigence d'une source de volumes unique (`@00:06:39`) découle directement de l'écart d'un tiers mesuré entre SEMrush et Keyword Planner (leçon 15 `@00:29:42`).
- **Cohérence avec la leçon 9** — la réserve sur le LLM (`@00:11:44`) reprend le même argument de banalité que pour la génération de niches. C'est une constante saine du module.

## Ce que la couche visuelle ajoute

48 images, lues en ciblé. **La leçon la plus rentable à lire visuellement de tout le module**, parce que l'écran documente ce que la voix ne commente pas :

- **⚠️ Signalement de conformité.** Sur `sac-cabine.com` : bandeau **« VENTE PRÉ-BLACK FRIDAY JUSQU'À -50 % »** accompagné d'un **compteur à rebours actif** (02 j : 10 h : 44 m : 16 s), et **prix barrés systématiques** (106,97 € barré 178,97 € ; 89,97 € barré 129,97 €). En leçon 12, le même site affichait « OFFRE D'AUTOMNE — JUSQU'À -40 % ». Deux dates, deux prétextes, une remise toujours en cours : la promotion est l'état permanent du site, donc le prix barré est un **prix de référence fictif**. C'est le motif que `00_CERVEAU_MERE/04_Conformité HALAL` interdit (« zéro fausse urgence ni fausse rareté ») et que `03_.../Code_Theme_Liquid` § 4 nomme en Liquid (compteur `setInterval`, `compare_at_price` fictif). Une seule capture ne prouve pas qu'un compteur se réinitialise — deux captures à deux dates avec deux prétextes différents établissent que la remise, elle, ne s'arrête jamais.
- Le hero du même site montre un **visage d'homme**, que notre gate refuse. La liste d'interdits de l'auteur (leçon 3) ne bannit que les femmes.
- **Méga menu réel en production** : SACS À DOS (Sacs à dos cabine · Glisser sous le siège · À compression sous vide) et ACCESSOIRES (Coussins de voyage · Trousses de toilette · Protège-passeports · Pompes à air portables). Menu principal : Meilleures ventes · Sacs à dos · Valises · Notre histoire · Nous contacter.
- **Stack Shopify du store de démonstration**, jamais énoncée : DSers (dropshipping AliExpress), Parcel Panel (suivi de colis), SEO Variants, **Trustoo.io Reviews**, Monster Cart Upsell, SmartBot, Metafields Guru. Canaux de vente : Boutique en ligne, Google & YouTube, **Pinterest**.
- Titres produits en production, confirmant la stratégie longue traîne : « SAC À DOS CABINE À COMPRESSION SOUS VIDE - 36-55L / 49 × 32 × 15 cm | 1,8 kg ».

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau TECHNIQUE** — claims `@00:02:44`, `@00:04:12`, `@00:08:23`, `@00:10:24`, `@00:17:15` : doctrine complète du méga menu (effet de groupe, ordre = jus, mères/filles). À poser au blueprint, étape 4 du pipeline.
- **Cerveau TECHNIQUE** — claims `@00:15:42`, `@00:16:03` : défaut Dawn documenté, son contournement et son coût. À verser dans `03_.../Configuration_Shopify/Recette build Shopify (MCP)` avec la consigne de corriger en Liquid plutôt que contourner.
- **Cerveau TECHNIQUE** — claim `@00:13:37` : ordre d'opérations Shopify (créer les collections avant le menu), à intégrer au build MCP.
- **Cerveau NICHE** — claim `@00:06:39` : figer une source de volumes unique et la noter au BRIEF NICHE.
- **Veille outillage** — la stack relevée ci-dessus donne les catégories d'apps réellement utilisées par un store de la méthode. **Trustoo.io Reviews est à examiner avec attention** : les applications d'avis permettent l'import d'avis AliExpress, ce que le gate interdit (« zéro avis inventé »). Point de vigilance, pas accusation — la présence de l'app ne dit pas l'usage qui en est fait.

> [!danger] Le site modèle du module ne passerait pas notre SHIP GATE
> Compteur à rebours, prix de référence fictif, visage d'homme visible. On reprend de ce module sa **méthode** — grille de validation, architecture de mots-clés, doctrine de méga menu — jamais ses **dispositifs de conversion**. La distinction est la même qu'en leçon 13 `@00:22:36` : la structure, jamais les nombres.
