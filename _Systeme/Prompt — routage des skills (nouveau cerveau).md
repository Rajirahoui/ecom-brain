Tu dois apprendre à ce cerveau QUEL skill s'invoque, QUAND, et CE QU'IL PRODUIT.
Pas de théorie : tu écris deux fichiers de routage, puis tu les testes.
Tout ce qui suit est le fonctionnement réel de mon vault principal. Reprends-le tel quel, adapte seulement les chemins.
Règle d'écriture valable partout : zéro tiret cadratin dans ce que tu rédiges, et toute question me vient en options à cocher.

## Ce que tu produis (deux fichiers, pas un)

1. `00_Orchestrateur.md` : le CHEF. Il ne produit aucun livrable. Il contient le pré-vol, les tables de routage
   signal -> étape -> pilote -> skills exacts -> gate, l'ordre d'arbitrage, le fil de session. Il POINTE, il ne récite pas.
2. `Skills — carte d'intégration.md` : LA carte. Elle dit pourquoi un skill, ce qu'il impose, ce qu'il produit,
   et où l'output atterrit. C'est la liste blanche des noms exacts.

Séparation à respecter : l'Orchestrateur possède le DÉCLENCHEMENT, la carte possède le POURQUOI et l'OUTPUT.
Une info dans les deux fichiers = dette, tu dupliqueras une erreur.

## Règle n°1 : deux familles de skills qui ne se mélangent pas

Les skills de MÉTHODE décident comment on travaille et passent AVANT d'ouvrir le moindre fichier de production.
Les skills d'EXÉCUTION font le travail spécialisé DANS une étape.
Un exécutant appelé sans sa méthode produit vite quelque chose de faux.

Table de pré-vol, à mettre en haut de l'Orchestrateur :

| La demande est | Skill d'abord | Ce qu'il impose |
|---|---|---|
| construire ou refondre ce qui n'existe pas (niche, offre, design, script, structure) | `superpowers:brainstorming` | classe la demande (spike / bounded / architectural) puis design présenté et approuvé par moi AVANT toute écriture. Ne se saute jamais, même sur du « simple » |
| « ça marche pas », résultat inattendu, échec silencieux, chiffre qui surprend | `superpowers:systematic-debugging` | hypothèse formulée puis testée avant tout correctif. Interdit le patch au jugé |
| design approuvé, exécution en 3 étapes ou plus | `superpowers:writing-plans` puis `superpowers:executing-plans` | plan écrit et cochable, reprise possible après coupure de session |
| avant d'annoncer « c'est fait » | `superpowers:verification-before-completion` | preuve d'exécution, pas une déclaration |
| écrire ou modifier du code | `superpowers:test-driven-development` | test rouge d'abord |
| un livrable de code est prêt | `superpowers:requesting-code-review` ou `/code-review` | revue structurée avant commit |
| ouverture de session | `superpowers:using-superpowers` | le check des skills précède TOUTE réponse, y compris une question de clarification |

Préséance : pré-vol -> routage -> gate. Un gate ne rattrape jamais un pré-vol sauté.
Skills de méthode disponibles mais NON routés (sur demande explicite seulement, ne les câble pas) :
`superpowers:subagent-driven-development` · `superpowers:dispatching-parallel-agents` · `superpowers:using-git-worktrees`
· `superpowers:finishing-a-development-branch` · `superpowers:writing-skills` · `codebase-design` · `writing-for-agents`.

## Règle n°2 : sept règles d'invocation (dans la carte, § « Comment invoquer »)

1. Le cerveau ORCHESTRE, le skill EXÉCUTE sa spécialité. Le cerveau fournit le contexte (les champs du BRIEF),
   choisit le skill, valide l'output contre le BRIEF et le gate. Le skill fait le travail.
2. Ne jamais réécrire à la main ce qu'un skill fait mieux. Rédiger une séquence email soi-même alors que
   `marketing-skills:email-sequence` existe est une erreur de méthode, pas un gain de temps.
3. Nom exact ou rien, préfixe plugin inclus. `marketing-skills:copywriting`, `claude-seo:seo-ecommerce`,
   `keyword-research` (standalone, sans préfixe). Un nom inventé échoue. La carte est la liste blanche.
4. Tout output d'un skill passe le gate HALAL avant d'entrer dans un livrable. Les skills marketing génériques
   proposent spontanément de la fausse urgence, de faux avis, des visages et des femmes en visuel. On coupe.
5. MCP Shopify : `switch-shop` puis `get-shop-info` AVANT toute écriture, multi-stores oblige. Produits en DRAFT.
6. MCP Ubersuggest : toujours `locId: 2250` + `language: "fr"`, sinon données « Global » et difficulté bridée.
   Un champ qui revient `null` n'est pas un zéro : on laisse vide, on n'invente jamais un chiffre.
   Quota épuisé n'arrête pas une validation de niche : repli sur l'interface web sous Playwright, relevé noté `ubersuggest(web)` + date.
7. MCP design (21st, KokonutUI via shadcn, reactbits) : sources de PATTERNS et de code de référence, pas d'installation.
   Un thème Shopify est en Liquid, pas en React : on récupère structure, tokens et timings, on transpose en
   section Liquid + CSS/JS vanilla. Seule brique embarquable telle quelle : anime.js v4 par CDN.

## Règle n°3 : la table maîtresse, une ligne par étape

À mettre dans la carte. Colonne 1 = mots déclencheurs backtickés (c'est la clé de match si tu branches un hook de routage plus tard).

| Étape | Signaux | Pilote | Skills exacts | Output attendu |
|---|---|---|---|---|
| 0 anti-doublon | `nouvelle niche` `on lance` `je veux vendre` | le tracker de niches | lecture tracker, aucun skill | niche confirmée nouvelle, ou stop. Une niche abandonnée garde sa ligne et sa raison |
| 1 intake niche | `la grille` `on valide` | grille de validation par canal, Meta et Google ne se valident pas pareil | `keyword-research` · `serp-analysis` · `competitor-analysis` · `firecrawl` | dossier niche créé, BRIEF vide copié |
| 1b teardown | `teardown` `les concurrents` `leur funnel` | recette teardown | `firecrawl` · `playwright-cli` · MCP ubersuggest (`serp_analysis`, `domain_top_countries`, `google_suggestions`) | adaptation de structures, jamais de contrefaçon |
| 2a marque | `le nom` `le positionnement` `la voix` | cerveau création | `marketing-skills:product-marketing-context` · `marketing-skills:marketing-psychology` | BRIEF § 0, aucune promesse dans le nom |
| 2b persona | `le persona` `c'est qui le client` `les objections` | cerveau création, RACINE du système | `marketing-skills:customer-research` (mining avis, Reddit, TikTok) · `marketing-skills:marketing-psychology` (interprétation, awareness et angle) · `marketing-skills:competitor-profiling` · `keyword-research` · `serp-analysis` | BRIEF § 1-3 et 5-8 rempli, vocabulaire EXACT du client, pas paraphrasé |
| 3 offre | `le prix` `la garantie` `le bundle` `l'urgence` | cerveau création | `marketing-skills:pricing-strategy` · `marketing-skills:marketing-psychology` · `marketing-skills:lead-magnets` · `marketing-skills:referral-program` (post-lancement seulement) | section offre du BRIEF. Toute urgence proposée passe le test « urgence réelle », compteur bidon coupé |
| 4 blueprint design | `le design` `les sections` `la maquette` `les couleurs` | cerveau technique | `ui-ux-pro-max:ui-ux-pro-max` (en premier, avec la direction artistique du BRIEF en entrée) · `marketing-skills:page-cro` · `marketing-skills:form-cro` · `marketing-skills:popup-cro` · `marketing-skills:site-architecture` · `web-design-guidelines` · `taste-skill:design-taste-frontend` | blueprint + design tokens instanciés. Mobile d'abord, 390 px |
| 5 copy | `la copy` `le hero` `la FAQ` `la fiche produit` | cerveau création | `marketing-skills:product-marketing-context` (charge le contexte en premier) · `marketing-skills:copywriting` · `marketing-skills:marketing-psychology` · `seo-content-writer` · `marketing-skills:copy-editing` · `humanizer:humanizer` (dernière passe, obligatoire) · `marketing-skills:email-sequence` | tous les textes, calibrés sur l'awareness, dans le vocabulaire du BRIEF |
| 6 build | `build` `crée les produits` `le thème` `liquid` | recette build Shopify | `shopify-liquid-themes` · `liquid-theme-a11y` (composants interactifs, WCAG 2.2) · `shopify-plugin:shopify-liquid` (référence objets et filtres) · `shopify-plugin:shopify-custom-data` (metafields) · `playwright-cli` (vérif visuelle) + MCP Shopify (`create-product` DRAFT, `create-collection`, `set-inventory`, `graphql_mutation`) · nanobanana `gemini_generate_image` | store complet en DRAFT, mot de passe actif, rien de live |
| 7a SEO | `le SEO` `les meta` `le schema` `le maillage` | cerveau intention | ordre strict : `meta-tags-optimizer` puis `on-page-seo-auditor` puis `claude-seo:seo-schema` + `schema-markup-generator` puis `claude-seo:seo-ecommerce` puis `claude-seo:seo-technical` · `marketing-skills:ai-seo` · `internal-linking-optimizer` | checklist SEO du gate pré-validée. Jamais d'aggregateRating sans avis réels |
| 7b contenu | `un article` `le blog` | cerveau intention | `keyword-research` -> `content-gap-analysis` -> `claude-blog:blog-write` -> `geo-content-optimizer` (citations ChatGPT, Perplexity, AI Overviews) | articles longue traîne, zéro personne représentée dans les figures |
| 8 gate publication | `publier` `c'est prêt` `go live` | la checklist de gate | `superpowers:verification-before-completion` · `playwright-cli` (screenshots mobile et desktop, commande test bout en bout) · `claude-seo:seo-visual` · `marketing-skills:page-cro` en mode REVIEW (auditer la page construite, pas en produire une nouvelle) · `claude-seo:seo-page` ou `claude-seo:seo-audit` si plus de 10 pages · `claude-seo:seo-technical` | verdict 5 gates + preuves. Mon GO est le seul déclencheur du passage DRAFT vers ACTIVE |
| 9 lancement | `le lancement` `les ads` `les créas` `la campagne` | cerveau ads | `marketing-skills:analytics-tracking` AVANT le premier euro · `marketing-skills:launch-strategy` · `marketing-skills:paid-ads` · `marketing-skills:ad-creative` · `marketing-skills:social-content` · `marketing-skills:ab-test-setup` · `marketing-skills:image` · `marketing-skills:video` · `marketing-skills:marketing-ideas` seulement quand un canal patine, et l'idée brute est re-filtrée par le BRIEF et le gate | plan 30 jours + créas + plan de mesure. Aucune écriture compte sans mon GO |
| 10 feedback | `ça a converti` `les analytics` `le roas` | bascule en mode connaissance | `performance-reporter` · `rank-tracker` · `alert-manager` · `dataviz` + MCP `run-analytics-query` | export brut d'abord, puis synthèse citée : offre gagnante, copy qui vend, patterns de conversion |
| reprise | `où en sommes-nous` `on en est où` | le tracker, section prochaine action | aucun | reprise à l'étape marquée, jamais au début |

## Règle n°4 : propres contre partagés

Un skill est PROPRE par défaut (un seul cerveau l'invoque). Il est PARTAGÉ seulement s'il est dans cette table,
et alors tu passes le contexte du cerveau appelant, jamais un contexte générique.

| Skill partagé | Cerveaux | Contexte passé, différent à chaque appel |
|---|---|---|
| `marketing-skills:marketing-psychology` | persona, offres, copy | persona : lecture awareness et angle · offres : construction du stack de valeur · copy : levier par bloc |
| `marketing-skills:product-marketing-context` | persona, copy | persona : consolidation fin de brief · copy : base commune avant rédaction |
| `marketing-skills:email-sequence` | copy, lancement | copy : transactionnels et bienvenue · lancement : séquences de campagne |
| `keyword-research` | étape 2, étape 7 | étape 2 : seeds depuis les verbatims · étape 7 : cluster et longue traîne |
| `playwright-cli` | étape 6, étape 8 | build : vérif visuelle · gate : checkout test et viewport mobile |
| nanobanana `gemini_*` | build, créas ads | mêmes règles d'images, usages différents |

## Règle n°5 : les skills à NE PAS router

Installés mais hors périmètre d'un store D2C. Les câbler pollue le routage et fait perdre du temps.

| Skill | Pourquoi |
|---|---|
| `marketing-skills:paywall-upgrade-cro` · `onboarding-cro` · `churn-prevention` | pensés SaaS et abonnement. Pertinents seulement si un store passe en box mensuelle |
| `marketing-skills:revops` · `sales-enablement` | B2B avec équipe commerciale. Un store D2C n'a ni pipeline sales ni SDR |
| `marketing-skills:directory-submissions` | faible levier pour un store produit, une fois maximum, jamais en routine |
| `marketing-skills:free-tool-strategy` · `programmatic-seo` | ROI lointain, hors passe standard, décision explicite de ma part |
| `cloud-infrastructure:*` · `kubernetes-operations:*` | aucun rapport avec un thème Shopify |

Hésitation entre deux skills proches, exemple `marketing-skills:seo-audit` contre `claude-seo:seo-audit` :
la suite `claude-seo` est la référence pour l'audit et le gate, les skills marketing servent la stratégie amont.

## Règle n°6 : les manques, écris-les, ne les cache pas

Un cerveau honnête sur ses trous me fait gagner du temps. Mets une section « manques connus » dans la carte :
aucun MCP de régie publicitaire (plan et créas automatisables, mise en ligne manuelle) · création de store et
choix du preview à signer par moi · paiements et coordonnées bancaires manuels · aucune installation d'app
Shopify par API (on fait avec les sections natives et les metafields) · achat de domaine et DNS manuels.
Tout manque découvert en cours de route s'ajoute dans cette section, pas dans une conversation qui disparaît.

## Comment tu procèdes

1. `claude plugin list` et `ls ~/.claude/skills` : la carte ne référence QUE des skills réellement présents.
   Un nom qui n'existe pas sur cette machine, tu le retires de la table et tu me le signales en fin de run.
2. Écris les deux fichiers avec les tables ci-dessus, chemins adaptés à ce cerveau.
3. Ajoute dans le CLAUDE.md un pointeur vers les deux, plus la table de pré-vol en entier.
   Le pré-vol est la seule chose qu'on duplique, parce qu'elle doit être lue avant tout le reste.
4. Teste le routage sur quatre demandes, et montre-moi pour chacune le skill de pré-vol, la ligne qui matche,
   le pilote et le gate : « nouvelle niche coussin de sol », « la fiche produit est moche »,
   « le script d'ingest plante », « on publie ».
   Si une demande ne matche aucune ligne, ne devine pas de pilote : propose-moi la ligne à ajouter.
5. Récap final : skills routés, skills présents mais non routés, noms référencés qui n'existent pas.

Ce qu'un cerveau mal câblé fait et que tu ne feras pas : router à l'instinct alors qu'une ligne existe,
sauter le pré-vol parce que la demande a l'air simple, faire le travail de l'exécutant au lieu de déléguer,
et laisser les gates pour la fin alors qu'ils se posent pendant la construction.
