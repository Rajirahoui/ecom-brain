# Pushrank (ai.pushrank.io / app.pushrank.io), méthode reconstituée depuis les captures du 19/11/2026

Projet observé : calinuage.com (Shopify, FR). Rien n'est deviné : ce qui n'apparaît dans aucune capture est marqué **inconnu**. Les valeurs de clés contenant secret, token, password, cookie, authorization ou session sont **[masqué]** (le journal réseau les avait déjà remplacées par `<masque>`).

## 0. Sources et convention de localisation

| Abréviation | Ce que c'est |
|---|---|
| `page_X.txt` / `tour/X.txt|png` / `sNN.png` | texte visible et captures d'écran des écrans |
| `i18n:clé.de.message` | messages next-intl injectés par le serveur dans les réponses HTML (`self.__next_f`) et RSC de `net.jsonl`. 6 472 clés extraites. L'écran d'origine est indiqué entre crochets, par ex. `[/fr/dashboard]` |
| `js:<chunk>` | bundle `https://app.pushrank.io/_next/static/chunks/<chunk>.js` récupéré dans `net.jsonl` (certains bundles sont tronqués à 200 000 caractères) |
| `api:/api/workflows/{id}/status` | réponses JSON de polling dans `net.jsonl` (387 lignes, job d'analyse `72928636…`, job d'article `88e1b31b…`) |
| `rsc:article` | réponse RSC `GET /fr/dashboard/articles/cmwnyycw800260gmlo0pyy0cf` (objet article complet) |

Écrans d'origine des namespaces i18n les plus utilisés : `dashboard.articles.*` [/fr/dashboard/articles, /articles/{id}] ; `dashboard.projectKeywords.*`, `dashboard.seoActions.*`, `Notifications.*`, `dashboard.sidebar.*`, `dashboard.medals.*`, `dashboard.copilot.*` [/fr/dashboard/actions] ; `dashboard.overview.*`, `dashboard.forecast.*`, `dashboard.prospectAudit.*`, `dashboard.performance.*`, `dashboard.welcome.*` [/fr/dashboard] ; `mcpAccess.*` [/fr/settings/mcp] ; `settingsPage.*` [/fr/settings/project/brand-context] ; `dashboard.projectSettings.businessProfile.*` [/fr/settings/project/business-profile] ; `plans.*`, `billing.*` [/fr/plans] ; `paidAction.*`, `onboarding.analysis.*` [/fr/dashboard/welcome].

Pile technique (constatée) : Next.js App Router, presque tout en server actions (en-tête `Next-Action`, identifiants changeant à chaque déploiement, donc pas d'API stable). REST visibles : `/api/auth/*` (better-auth, `POST /api/auth/sign-in/social {"provider":"google",…}`), `/api/workflows/{id}/status`, `/api/notifications`, `/api/analytics/context`, `/api/onboarding/countries`, `/api/stripe/checkout`, `/api/telemetry` (tunnel Sentry/GlitchTip). Workers Celery-like : `"info":{"pid":10,"hostname":"worker-standby@…"}` (analyse), `"hostname":"worker-ai@…"` (rédaction). Stockage images : Backblaze B2 (`s3.eu-central-003.backblazeb2.com/pushrank-app/articles/{id}/featured/{jobId}.webp`, rsc:article `featuredImageUrl`).

Drapeaux de fonctionnalités (catalogue complet en clair dans `js:403dyzhdh0wrc`, objet `FF_*` avec `source`, `nature`, `default`, `ticket`, `description`). Ceux qui éclairent la méthode :
- `FF_CONTENT_QUALITY_STEP` rollout, défaut false : « Étape S1 « qualité de contenu » dans l'analyse de site. »
- `FF_SEO_RULE_EXPOSURE` : « Toute règle du catalogue constatée par l'audit devient une action SEO. »
- `FF_SEO_PAGE_WORKING_SET` : « La file de travail SEO se remplit par page, pas par amélioration. »
- `FF_SEO_ACTION_DIMENSIONS` défaut true : « Tri, gravité et badges des actions SEO par santé / opportunité / effort. »
- `FF_SEO_SIGNAL_CONVERGENCE` : « Identité (projet, portée, entité, règle) et signaux multi-sources des actions SEO. »
- `FF_SEO_ACTION_FEEDBACK_V5` : « Boucle de feedback V5 sur les recommandations SEO (contrat V5, exclusions par preuve). »
- `FF_SEO_ACTIONS_FROM_COMPLETE_AUDIT_ONLY` : « L'onboarding ne crée plus d'actions SEO ; seul l'audit complet en crée. »
- `FF_CRAWL_PROGRESSIVE_ACTIONS` : « Publier les constats admissibles pendant le crawl, sans enrichissement IA. »
- `FF_CRAWL_INTERNAL_LINK_RECOMMENDATIONS` défaut true : « Production des recommandations de maillage interne pendant les analyses de site. »
- `FF_REVENUE_PROJECTION` : « Projection de revenus du dashboard, appel DataForSEO compris. »
- `FF_ARTICLE_BRAND_CONTEXT` (PostHog) : « Contexte de marque dans la génération d'articles. »
- `FF_WEEKLY_SEO_ANALYSIS` : « Autorise les réservations de réanalyses SEO hebdomadaires. »
- `FF_AUTO_GENERATION_SKIP_NOTICES` défaut true, `FF_GENERATION_FAILURE_ALERT` défaut true, `FF_CREDITS` (« gating, décompte et vente de packs »), `FF_CHAT_COPILOT`, `FF_AI_VISIBILITY` défaut true, `FF_INTERNAL_LINKING` (écran `/dashboard/maillage`), `FF_GOOGLE_MY_BUSINESS` (`/dashboard/gmb`), `FF_SHOPIFY_PUBLIC_APP`, `FF_FRAMER_CONNECTION`, `FF_SEO_RESULTS` (« Résultats SEO, balise, Stripe et WooCommerce »), `FF_SEO_RESULTS_CALENDLY`, `FF_SEO_RESULTS_FORMS`.

---

## 1. Contexte de marque et profil

### 1.1 Onboarding en 6 étapes (welcome)
`i18n:dashboard.welcome.steps.*` [/fr/dashboard/welcome] : `analysis` « Analysez votre site », `businessInfo` « Vérifiez vos informations business », `searchConsole` « Connectez Google Search Console », `website` « Connectez votre site », `strategy` « Générez votre stratégie SEO à 30 jours », `firstContent` « Créez et programmez votre premier contenu ». Compteur `status.step` « Étape {current}/{total} » ; sidebar « Prise en main 6 sur 6 » (`tour/*.png`). La récompense « backlink offert » exige « les 5 étapes de configuration » (`i18n:dashboard.welcome.giftModal.errors.incomplete`).

Questions business (`i18n:dashboard.welcome.businessInfo.fields.*`) : `siteType` « Type de site », `country` « Pays », `offer` « Ce que tu vends », `audience` « À qui », `language`, `revenue` « Chiffre d'affaires mensuel », `mrr`, `value` « Valeur d'un client », `exactValue`.
- `siteTypes` : `agency` Agence · `blog` Blog / média · `ecommerce` E-commerce · `local` Commerce local · `saas` SaaS · `vitrine` Site vitrine.
- États d'un champ (`businessInfo.states`) : `declared` « Déclaré » · `estimated` « Estimation » · `inferred` « Déduit du site » · `missing` « À compléter ».
- Tranches (`i18n:onboarding.analysis.businessQuestions`) : CA `under_8000`, `from_8000_to_30000`, `over_30000` ; valeur client `under_100`, `from_100_to_500`, `from_500_to_1500`, `over_1500`.
- Enregistrement par patch versionné (POST server action `/fr/dashboard/welcome`, net.jsonl) : `{"projectId", "patch":{"contractVersion":"ProjectBusinessProfilePatchV1","requestId","expectedRevision":1,"commands":[{"op":"replace_fact","factId":"fact_…","value":"…","commandId"}]},"profileType":…}`.
- Ops de faits vues dans `js:*` : `declare_fact`, `replace_fact`, `confirm_fact`, `reject_fact`, `restore_fact`, `withdraw_fact`, `reorder_offers`.
- Observé (analyse-onboarding.md) : les infos sont déduites en anglais même pour un site français ; pays « À compléter » bloque l'étape.

### 1.2 Profil métier (« référence partagée »)
`i18n:dashboard.projectSettings.businessProfile.*` [/fr/settings/project/business-profile], page `Profil_métier.txt`.
- « Le socle » : « Ces cinq informations sont nécessaires pour préparer la référence partagée. » Manques nommés (`errors.gaps`) : `accepted_offer`, `accepted_general_audience`, `accepted_primary_market`, `accepted_primary_objective`, `accepted_primary_language`.
- Offres : « La première offre est l'offre principale. {max} offres au maximum. » (12 sur l'écran) ; audience par offre facultative.
- Marché `form.market.scopes` : `country` « Un pays » · `local` « Une zone locale » · `global` « International » ; marchés complémentaires.
- Objectif (`Profil_métier.txt`) : « Augmenter le trafic organique / Améliorer les positions / Accélérer la production de contenu / Améliorer le SEO technique / Analyser les concurrents » (codes `i18n:dashboard.overview.objectives` : `organic_traffic`, `keyword_rankings`, `content_velocity`, `technical_seo`, `competitor_analysis`) + « Précision sur l'objectif » (`business_outcome`).
- Champs avancés : `constraints` (catégories `claim`, `delivery_market`, `offer`, `other`, `term`, `url` ; polarité `must` « Doit » / `must_not` « Ne doit pas »), `seasonalities` (libellé, début/fin jour+mois, offre concernée), `sectionRules` (sélecteur `exact_url` / `path_prefix`, préférence `primary` / `secondary` / `excluded`), `terms` (terme + « Sens à écarter »).
- Types de faits (`review.kinds`) : `offer`, `offer_audience`, `general_audience`, `primary_market`, `complementary_market`, `primary_objective`, `business_outcome`, `primary_language`, `constraint`, `seasonality`, `section_rule`, `term`.
- Origine d'un fait (`trace.origins`) : `ai_inference` · `crawl_observation` · `gsc_observation` · `legacy_import` · `mcp_input` · `onboarding_input` · `settings_input`.
- États : `status.profile` `incomplete`/`ready` ; `status.reference` `current` « À jour » / `missing` / `stale` « Périmée » ; `status.work` `idle` « Au repos » / `queued` / `running` / `failed`. Conflits : `version_conflict`, `idempotency_conflict`, `partial_batch_replay`.
- Règle : « Tant que le profil est incomplet, aucune génération contextualisée n'est lancée et rien n'est débité. » (`status.incompleteHint`).
- Chiffre d'affaires : « Il règle les offres qu'on te propose. » (`revenueBand.description`).

### 1.3 Contexte de marque
`i18n:settingsPage.project.brand.*` et `dashboard.projectSettings.contentContext.*`, page `Contexte_de_marque.txt`.
- Champs : `brandName`, `audience` et `offer` (« Vient du profil métier »), `benefits` (« Un bénéfice par ligne », 3 car. min.), `positioning`, `tone`, `proofs[]{claim, sourceUrl, excerpt}` (« {count} preuve(s) sur {max} », max 5 à l'écran).
- États : « Brouillon issu de l'onboarding » (`draftTitle`) → « Contexte vérifié » (`editedTitle`) ; « Contexte à compléter » (`emptyTitle`).
- Limites : positionnement 500 car., ton 300 car., extrait 1 000 car. (analyse-onboarding.md, constatées à la saisie, pas dans l'i18n).
- Conséquence : la stratégie 30 jours renvoie `context_unavailable` tant que le contexte n'est pas enregistré (`i18n:dashboard.welcome.strategy.errors.context_unavailable` « Votre contexte métier n'est pas encore prêt… »).

### 1.4 Contexte SEO, ciblage, langues
- Stratégie SEO (`i18n:settingsPage.project.seo.*`) : `niche` (placeholder « Ex. nettoyage de canapés »), `primaryObjective`, `objectives`, `description`. Blocage : « Les générations et recommandations SEO restent bloquées tant que la niche de ce site n'est pas renseignée. » (`seo.missingNiche`).
- Ciblage (`settingsPage.project.targeting.*`, `Ciblage.txt`) : portée France / Local / International, audience B2B / B2C / les deux, pays ciblés « 0 / 20 », zone locale prioritaire, termes de marque, concurrents (déduits : petitpicotin.com, lepetitsouk.fr, berceaumagique.com, larmoiredebebe.com), interrupteur `brandKeywords` « Inclure mes requêtes de marque dans la stratégie de contenu » (désactivé par défaut).
- Langues du site (`settingsPage.project.languages`) : tableau langue → sous-dossier (`/fr`, `/en`), source `detected` / `manual` ; langues de rédaction `de, en, es, fr, it, nl`.
- Type de profil projet (`profileType`) : `ecommerce` constaté (POST `/fr/dashboard` `{"profileType":"ecommerce"}`).

### 1.5 Ce que l'analyse lit (prévisionnel)
`page_overview.txt` : « Lecture de votre site · 125 pages lues », « Compréhension de votre activité · E-commerce de peluches… », « Recherche de vos mots-clés · 107 mots-clés trouvés », « Volumes de recherche 15 / 107 », « Calcul de vos gains à 6, 9 et 12 mois ».

---

## 2. Mots-clés et sujets

### 2.1 Analyse des mots-clés (`/fr/dashboard/keywords`)
- Deux onglets : `ranked` « À améliorer » (« pour l'essentiel remontés par la Search Console ») et `unranked` « À conquérir » (`i18n:dashboard.projectKeywords.tabs`). Constaté : 50 / 12 (`page_keywords.txt`).
- Carte d'état : « Mots-clés à améliorer », « Mots-clés à conquérir », « Clics Search Console, 28 jours », « Position moyenne » (`statusCard`).
- Sources (`sources`) : `audit` · `autocomplete` « Suggestions Google » · `competitor_gap` « Écart concurrent » · `gsc` · `manual` · `seed_expansion` « Expansion de seed » ; groupes `audit` / `discovered` / `gsc` / `manual`.
- Intentions (`intents`) : `informational`, `commercial`, `comparative`, `navigational`, `transactional` ; côté articles `informationnel` / `comparatif` / `transactionnel` / `unknown`.
- Statuts (`statuses`) : `candidate` « À traiter » · `covered` « Traité » · `ignored` « Retiré ». Retirer = « exclu des recommandations SEO et du plan de contenu. Son historique de positions et ses métriques sont conservés. »
- Marque : `branded.explain` `exact` / `fuzzy` (« à une ou deux lettres près ») / `no_match` / `brand_unknown` / `not_classified`. « Pushrank ne proposera pas de créer une page sur cette requête : votre site l'occupe déjà. »
- Tranches de position (`advice.bands`) : `top3`, `top10` « 4e à 10e place », `top20` « 11e à 20e place », `top30`, `top40`, `beyond40` « Au-delà de la 40e place ».
- Action recommandée par mot-clé (`pills.action`) : `article` « Rédiger un article », `backlinks` « Obtenir des backlinks vers cette page », `brand_presence`, `chooseTarget`, `collection`, `comparison`, `defend` « Défendre », `enrich` « Enrichir le contenu de la page », `feature`, `local_presence`, `product`, `rethink` « Repenser la page », `rework` « Retravailler la page en profondeur », `service`. Correspondance constatée (`page_keywords.txt`) : beyond40 → « Repenser la page », 11e-20e → « Enrichir le contenu de la page », 4e-10e → « Obtenir des backlinks vers cette page ».
- Conseils par tranche (`advice.steps`) : `answerQuestions`, `backlinks`, `chooseTarget`, `compareTopResults` (« Comparer la page aux trois premiers résultats de Google »), `internalLinks`, `keepTitle` (« Ne pas modifier le titre ni la description : la page risquerait de perdre sa place. »), `refreshContent`, `restructure`, `rethinkAngle`.
- Type de page recommandé selon la SERP (`seoAction.pageTypes`) : `article`, `brand_presence`, `collection`, `comparison`, `feature`, `local_presence`, `product`, `service`. Règles (`seoAction.explain`) : `informational` → article/guide ; `commercial` → comparatif/TOP/« alternative à » ; `commercial_collection` (e-commerce) → collection ou fiche produit ; `transactional_product` → « envoyez ce mot-clé vers une fiche produit ou une page de collection, jamais vers un article » ; `transactional_blog` → comparatif ; `transactional_service`, `transactional_feature` (SaaS) ; `navigational` → occuper la marque ; `local_pack` → présence locale (surcharge : `serpOverride.local_pack`).
- Preuves SERP (`seoAction.evidence.serpFeature`) : `local_pack`, `popular_products`, `product_considerations`, `shopping`, `shopping_results` ; « {matching} des {total} premiers résultats organiques sont des pages commerciales. »
- Preuve insuffisante (`seoAction.insufficient.reason`) : `context_mismatch`, `incompatible_offer`, `invalid_date`, `local_context_unavailable`, `low_confidence`, `missing_comparison_context`, `missing_evidence`, `missing_local_context`, `not_classified`, `rejected_serp`, `stale` (« L'analyse SERP a plus de {days} jours »), `unknown_profile`, `unverified_context`.
- Format dominant de la SERP (`serpPageType`) : types `article`, `product`, `service`, `mixed` ; états `fresh`, `mixed`, `not_evaluated`, `unreadable`, `stale`, `rejected_serp`, `context_mismatch`, `invalid_date`, `unverified_context`.
- Position (`position.evidence/explain`) : `gsc_average` (« Moyenne Search Console sur {days} jours »), `serp_snapshot`, `stale_snapshot` (« plus de 30 jours… n'est donc pas affiché comme un fait »), `not_ranked` (« Le relevé s'arrête au top 10 »), `not_tracked`. Affichage `#{rank}` (relevé) ou `~{rank}` (estimé). Cannibalisation : « {count} pages du site se positionnent sur ce mot-clé. »
- Réanalyse d'un mot-clé : « Une mesure fraîche des quatre dimensions de ce mot-clé : volume de recherche, difficulté, résultats de recherche et intention. » (`reanalyze.produces`), quota horaire (`reanalyze.rateLimited`).
- Suivre un mot-clé : « 80 caractères et 10 mots au plus » (`track.invalid`).
- Fournisseurs de volumes : « DataForSEO », « Semrush », « Interne » (`i18n:dashboard.seoActions.volume.sources`) ; « Semrush MCP… Fallback DataForSEO si indisponible » (`i18n:dashboard.overview.integrations.semrushMeta`) ; `locationCode` défaut 2250 (France) (`i18n:mcpAccess.docs.tools.list.get_keyword_metrics.params`). Colonne volume = « moyenne… sur les douze derniers mois » avec sparkline.

### 2.2 Plan éditorial (« Stratégie de contenu | {mois} »)
`i18n:dashboard.articles.plan.*`, écran Sujets (`page_articles_Sujets.txt`).
- Génération : 1 à 6 minutes (`i18n:dashboard.welcome.strategy.generating`). Workflow côté analyse : événement `strategy_start` à 91 % (api:status).
- Ne garde que les sujets à intérêt de recherche : « PushRank n'a retenu que les sujets avec un vrai intérêt de recherche. » (`belowTarget.description`).
- Option « Longue traîne uniquement » : « Priorise les mots-clés d'au moins 3 mots… Si la longue traîne ne suffit pas à remplir le mois, le plan est complété avec des termes plus larges et vous le dit. » (`longTailOnly.description`).
- Régénération : « Les sujets du plan pas encore préparés ni transformés en article seront remplacés… Vos mots-clés, les sujets dont vous avez écrit le brief ou fixé la date, et ceux déjà rédigés sont gardés. » ; limite mensuelle (`regeneration_limit_reached`).
- Échecs (`generationErrors`) : `metricsUnavailable`, `modelUnavailable`, `noSolidTopics`, `notEnoughData`, `projectContextConstraints`, `projectContextResult`, `providerAmbiguous`, `quotaExceeded`, `quotaExceededTrial`, `sandboxMetricsUnavailable`, `timeout`, `languageFallbackUnavailable`, `dispatchExhausted`, `inactiveSubscription`.
- Types d'article du plan (`plan.types`) : `comparative`, `definition`, `guide`, `how_to`, `listicle` « Liste », `promotional`, `review`, `statistics`, `template`.
- Priorité (`plan.priorityLevel`) : `critical`, `high`, `medium`, `low`.
- Colonnes Sujets : « Mot-clé / sujet · Priorité · Volume (12 mois) · Difficulté · Préparation · Prévu pour ». Exemple constaté : « peluche lion · Liste · Haute · 1 900 · 0/100 · À préparer · Non planifié ». 10 sujets, tous « Haute » et difficulté 0/100.
- Préparation d'un sujet (`topics.prepare`) : type d'article, langue, mot-clé principal, « Titre de travail », « Angle et brief » ({count}/{max} car.), « Mots-clés liés » (max {max}), « Pourquoi ce sujet » (`rationale`), origine, date prévue.
- Brief réellement envoyé à la rédaction (rsc:article `userBrief`) :
  ```
  H1 suggere: Peluche hérisson : pourquoi ce petit animal séduit les enfants
  Maillage interne obligatoire: lier vers https://calinuage.com/collections/ours-en-peluche avec l'ancre "Ours en peluche".
  Angle et brief: Présentation du hérisson en peluche : matières douces, pics en tissu, usages câlins et idées pour l'offrir.
  Raison SEO: 1 300 recherches par mois. 32 impressions en position 69 : requête animal avec collection hérisson à renforcer par un contenu support.
  ```
- Import de mots-clés : « Un mot-clé par ligne, {max} caractères maximum… Aucun suivi ni mesure SEO préalable requis. » (`topics.addDialog.pasteHint`) ; doublons et « Déjà couverts par un de vos articles » signalés.

---

## 3. Génération d'article

### 3.1 Prérequis et contrôles avant lancement
- Outil MCP `get_article_generation_readiness` : « Vérifie quota, complétude du brief, cannibalisation et avertissements SERP avant génération, sans rien créer. » (`i18n:mcpAccess.docs.tools.list.*`).
- Brief incomplet, signaux exigés (`i18n:dashboard.articles.generate.errors.briefSignals`) : `intent`, `market` (type d'activité), `niche`, `subject` (mot-clé cible).
- Mot-clé saisi (`keywordExtraction`) : refus si opérateur (`site:`, `OR`, `inurl:`), si phrase, si trop long ({max} car.).
- Avertissements « Avant de lancer la génération » (`dashboard.articles.generationWarnings`) :
  - `cannibalization` (« Un article couvre déjà ce mot-clé » / brouillon / « Un contenu de votre site couvre déjà ce mot-clé ») → « Améliorer l'article existant » ;
  - `serpPageType` : « Google ne classe pas d'articles sur cette requête », « le top 10 est dominé par des {pageType} » (`product`, `service`, `other`) ;
  - `storefrontPassword` : « Votre boutique est protégée par un mot de passe ».
  Bouton « Générer quand même » (paramètre MCP `acknowledgeWarnings`).
- Contexte projet : `projectContextStale` (référence métier périmée bloque), `context_unavailable`.
- Choix utilisateur : « Mot-clé principal », « Type d'article », « Langue de rédaction », « Angle & brief (optionnel) » (« Sinon je déduis tout depuis votre cible. »).

### 3.2 Types d'article
`i18n:dashboard.articles.generate.articleTypes` : `guide` « Guide SEO » · `how_to` « Tutoriel » · `comparative` « Comparatif » · `review` « Avis / test » · `promotional` « Promotion / vente » · `template` « Modèle ». Le plan en ajoute `definition`, `listicle`, `statistics`. Défaut en préférences : « Selon l'intention de recherche » (`articlePreferences.articleType.auto`). Article observé : `articleType: "definition"`, `intent: "informationnel"`.

### 3.3 Étapes du workflow
- Pipeline (`i18n:dashboard.articles.generate.pipelineLabels`) : `serp` → `brief` → `writing` → `critic` → `qa` → `image`.
- Étapes affichées (`generate.steps`) : `collection` « Collecte des résultats Google » → `research` « Recherche web et analyse » (+ « sources trouvées ») → `structure` « Structuration de l'article » → `writing` « Rédaction du contenu » → `finalization` « Finalisation et scoring » → `image` « Création de la couverture et des photos » → `quality` « Contrôle qualité » → `publication` « Publication CMS » → `done`.
- Phases (`generate.phases`) : `research` « Étude du mot-clé », `writing` « Rédaction du brouillon », `review` « Relecture et contrôle qualité », `saving` « Enregistrement dans Articles ».
- Événements réels (api:/api/workflows/88e1b31b…/status) : `RETRY research_waiting` (`data.collectionId: "article-serp-v1:<sha256>"`, `status` `waiting`, `reason` `not_ready`/`submitted`, `costUsd` 0.0006, `providerCalls`, `paidAttempts`, `retryable`) → `STARTED structure_start` 10 % → `STARTED writing_start` 25 %. La suite n'a pas été capturée (**inconnu**).
- Durée affichée : « ~3 min » (`generate.estimatedDuration`), « Environ 5 à 8 minutes » (`estimatedTime`) ; `estimatedCost` « $$0.18 ». Article observé : créé 19:54:36, contrôlé 19:57:22 (rsc:article).
- Échecs de collecte SERP (`detail.draftBlock`) : `serp_configuration`, `serp_empty`, `serp_failed`, `serp_timeout`, `serp_uncertain` (« reprend la collecte sans acheter une seconde fois le même appel »). Si le brief SERP manque : « Le benchmark concurrentiel n'a pas pu être produit. Le pipeline poursuit la rédaction » (`serpBriefMissing`).
- Refus de génération : `generation_refused`, `generation_refused_brief`, `generation_refused_keyword`, `generation_refused_project_constraints` (« L'article produit ne respectait pas toutes les contraintes confirmées du projet, il n'a donc pas été conservé »), `generation_refused_project_context`. Non décomptés du quota.
- Livraison dégradée (`detail.review.degradations`) : `body_image`, `crawl` (« Aucune page du site n'était connue pour y rattacher l'article »), `image`, `plan` (« rédigé sans plan de sections »), `quality`, `research` (« Aucune source de recherche web »), `unknown`.

### 3.4 Structure et réglages (Préférences › Écriture & SEO)
`i18n:dashboard.articles.articlePreferences.*`, `page_articles_Préférences.txt` :
- Longueur : « Par rapport à la longueur attendue pour l'intention de recherche : courte ≈ 60 %, longue ≈ 140 %. » (`short` / `standard` / `long`). La longueur attendue par intention elle-même : **inconnue**.
- Nombre de parties : `auto`, `three` « 3 », `four_to_six` « 4–6 », `seven_plus` « 7+ » ; « Les grandes parties de l'article, FAQ non comprise. Auto suit la longueur. »
- Blocs inclure/omettre : `summary` « Résumé en tête », `tableOfContents` « Sommaire », `faq`, `callToAction` (URL, ancre, position Début/Milieu/Fin, couleur de marque ; « Évitez « cliquez ici » : le contrôle qualité le refuse »).
- Point de vue : `firstPerson` / `thirdPerson`. Ton : `brand`, `casual`, `formal`, `friendly`, `professional`.
- « Instructions de rédaction », « Mots interdits » (« L'article ne les contiendra jamais. », limites `{max}`), « Balises HTML autorisées » (placeholder « h2, h3, p, ul, ol, li, a, strong, b »).
- Liens internes : « {count} liens pertinents par article » (3 par défaut constaté) ; destination `site` « Pages pertinentes de {site} », `business_pages` « Pages commerciales », `articles` « Articles déjà publiés ».
- « Les réglages s'appliquent aux nouveaux brouillons. Les articles existants gardent les leurs. »

Article généré observé (`article_herisson.html`, rsc:article) : 1 456 mots ; `<div class="tldr">` en tête ; 4 H2 (3 parties + « FAQ »), 14 H3 ; un `<table>` (classe `tableWrapper`) ; FAQ en `section.faq > .faq-item` avec 5 questions ; 3 liens internes (collection imposée par le brief, une fiche produit, la fiche du produit sujet) ; aucune image dans le corps ; `metaDescription` 159 car. ; `slug` dérivé du titre ; `seoScore` 100.

### 3.5 FAQ et données structurées
- `faqData.items[]{question, answer}` + `faqData.schema` (`FAQPage`) ; `schemaData` = `Article` (`headline`, `keywords`, `inLanguage`, `description`, `dateModified`, `articleSection[]`) + `FAQPage` (rsc:article).
- Éditeur : « La FAQ garde sa structure : son titre reste en Titre 2 et ses questions en Titre 3 » (`detail.studio.toolbar.blockTypeLocked.faq`).
- Règles d'audit liées : `faq_missing`, `faq_miscalibrated` « FAQ mal calibrée (hors 5-10 questions) », `faq_schema_misaligned` (`i18n:dashboard.prospectAudit.issues.rules`).
- Autres champs de l'objet article : `ctaData{html, blocks[], primaryColor "#2563eb", businessModel "ecommerce", selectedItems[]}`, `robotsConfig{index, follow, noSnippet, noArchive}`, `primaryKeywords[{term}]`, `languageCode`, `origin "pushrank"`, `shareToken` [masqué].

### 3.6 Couverture et images
`i18n:dashboard.articles.articlePreferences.coverTemplate.*`, `page_pref_Image.txt` :
- Bibliothèque de photos « 0 / 20 », « Une photo est tirée au hasard pour chaque article. Sans photo, la couverture prend la couleur de fond. » PNG/JPEG/WebP ≤ 5 Mo, ≤ 8 000 px et 40 Mpx.
- Logo : coin `top_left|top_right|bottom_left|bottom_right`, taille `small|medium|large`, fond `none|light|dark`.
- Titre : affiché ou non, position `top|center|bottom`, alignement `left|center`, police `inter` « moderne » / `lora` « à empattements » / `oswald` « condensée », taille, couleur, trait d'accent + couleur.
- Voile : couleur, type `solid|gradient`, opacité (85 % constaté), flou.
- Format : `16x9`, `4x3`, `3x2`, `1x1`.
- Source de couverture : `generate` « Dessiner avec ce modèle » / `manual`.
- Images dans le corps : « Photos libres de droits choisies d'après chaque section, incluses dans l'article sans crédit. » (0 par défaut).
- Article : `coverMode "template"`, `imageStatus "ready"`, `featuredImageAlt` = titre (rsc:article). Fichier rendu : `couverture/herisson.webp`.

### 3.7 Contrôle qualité (critères exacts)
- Formule (`i18n:dashboard.articles.detail.qualityFormula`) : « Le score Qualité part de 100, puis chaque issue détectée applique une pénalité : » « −15 points par issue critique », « −5 points par avertissement », « Le score final est plafonné par la note de relecture éditoriale (writer-critic). », « L'article est validé à partir de 70/100, sans issue critique et avec une relecture éditoriale positive. »
- Sévérités : `critical`, `warning`, `info`. Statuts : `passed`, `needs_revision`, `unchecked`.
- Objet issue (rsc:article `qualityIssues[]`) : `{rule, current (JSON), message, expected, severity, revisionInstruction, anchor{kind}}`. Champs de suivi : `qualityScore`, `qualityPassed`, `qualityCheckedAt`, `qualityAttempts`, `qualityAttemptScores[]`, `outcomeStatus "ready"`, `degradations[]`.
- Issues observées sur l'article (score 90 = 100 − 2×5) :
  - `KW-006` info : « SERP dominant page type is "product", not article-oriented. » attendu « Create the page type Google is rewarding, or require human validation before writing an article. » (`current {"dominantPageType":"product"}`).
  - `CONTENT-004` warning : « H3 usage looks excessive relative to H2 sections. » attendu « Keep H3 sections limited to 2-3 detailed subsections per H2. » (`{"h2Count":4,"h3Count":14}`).
  - `CONTENT-006` warning : « FAQ section title is too generic. » attendu « Rename it to "FAQ sur peluche hérisson" or another precise subject. »
  - `semantic_coverage` info : « [Signal sémantique non bloquant — calibration requise] La couverture sémantique est globalement riche (matières, tailles, entretien, usages), mais des critères d'achat et de sécurité… âge recommandé, les normes de sécurité, le rembourrage et le caractère lavable. »
  - `thin_content` info : « [Signal sémantique non bloquant — calibration requise] Plusieurs passages répètent l'idée de douceur… La FAQ reprend aussi des bénéfices déjà évoqués… »
- Le catalogue complet des codes `KW-xxx` / `CONTENT-xxx` n'est pas dans le client : **inconnu** au-delà de ces trois.
- Contraintes du profil revérifiables (`detail.projectContextRecheck`) : `resolved`, `still_flagged`, `quality_failed`, `rate_limited` (« Réessayez dans une heure »), etc.
- Seuils de contenu par type de page (`js:0dzq981ek4edv`) : `blog {minWords:800, minH2:3, editorial:true}`, `home/business/service/product {minWords:300}`, `service {minH2:1}`, `category {minH2:1}`, `legal {skipRules:["missing_meta_description","meta_description_length","missing_h2"]}`. Constantes exportées au même endroit : 155, 70, 256, 0.75, `"minhash-6w-256-clean-v1"`, 4 (rôles probables : longueur max meta description, longueur max title, permutations MinHash, seuil de similarité du contenu dupliqué, profondeur max en clics ; noms minifiés, **non confirmés**), seuils Web Vitals `lcpMs {good:2500, poor:4000}`, `cls {good:0.1, poor:0.25}`, `inpMs {good:200, poor:500}`.

### 3.8 Réécriture après génération
- `articles.rewrite` (passage, intro ou section ; suggestions « Raccourcir », « Simplifier », « Ajouter des exemples », « ton plus professionnel ») ; `articles.improve` (`adjust_tone`, `deepen`, `rewrite_paragraph` ; alerte si mot interdit) ; `articles.enrich` (« L'IA relit tout l'article pour mieux couvrir « {keyword} » »). Chaque proposition est payée même si on l'abandonne (`discardCharged`).
- « Modifier son contenu ne recalcule pas sa note : relancez une génération pour obtenir un nouvel article et une nouvelle évaluation. » (`detail.scheduleQualityBlockAdvice`).

---

## 4. Publication et planification

- Statuts d'article (`detail.status` / `studio.status`) : `draft`, `inReview`, `scheduled`, `publishing`, `published`, `failed`. Statut d'un brouillon bloqué (`draftState`) : `intentional` « En attente de relecture », `critical_issues` « Publication bloquée », `low_score` « Qualité insuffisante », `generation_failed`, `publish_failed`.
- Calendrier (`calendarStatus`) : `topic_to_prepare`, `topic_ready`, `in_review`, `scheduled`, `publishing`, `published`, `publish_failed`. « Les sujets reçoivent une date. Les articles programmés se publient automatiquement. »
- Planification automatique (outil MCP `update_publishing_schedule`) : `enabled`, `publishDays` (0 à 7 jours parmi `mon…sun`), `publishHour` (0–23), `timezone` (Europe/Paris, Europe/London, America/New_York, America/Los_Angeles, Asia/Tokyo), `autoPublish` « Publier sans relecture ». Écran : « Planification · Désactivée » (`page_articles.txt`).
- Date sur un sujet = date d'écriture : « Choisissez le jour où PushRank écrira cet article. » ; « L'écriture décompte 1 article de votre quota… vous en êtes prévenu par e-mail. » ; « Publication automatique active : l'article sera publié sans relecture s'il passe le contrôle qualité. » (`topics.planDialog`).
- Sujets écartés du planning (`topics.planningSkip`) : `cannibalization`, `generation_failed` (« même après une seconde tentative »), `quota_exhausted`, `serp_not_article_oriented`, `subscription_inactive`, `other`.
- Seuil : la programmation exige la note qualité ; « la publication manuelle n'est pas soumise au seuil » (`detail.scheduleQualityBlockAdvice`). Checklist (`publishFlow.checklist`) : CMS connecté, contenu prêt, titre et description SEO renseignés, qualité `{score}/100` vs `{threshold}`.
- Programmation : « Choisissez une heure au moins 5 minutes après maintenant. » ; annulation impossible une fois prise par le worker.
- Causes d'échec (`publishFlow.failure.cause`) : `cms_connection`, `collection_fields`, `language_subfolder` (+ `_blocked`, `_cms_language_missing`, `_cms_unsupported`, `_cms_unsupported_blocked`, `_cms_untested`), `other`, `paused`, `quality`, `slug_taken`. Erreurs : `article_empty`, `backend_unavailable`, `cms_mismatch`, `feature_disabled`, `invalid_status`, `unsupported_cms`.
- Champs de l'article liés à la publication (rsc:article) : `scheduledPublishAt`, `plannedPublishAt`, `autoScheduledAt`, `plannedSlotAt`, `failedAt`, `failureReason`, `publishFailureKind`, `cmsUrl`, `remotePostId`, `sourceCmsType`, `sourceCmsInstanceId`, `translationOfRemotePostId`.
- Retrait : « Remettre en brouillon… Il sera retiré du CMS s'il est publié. » ; supprimer dans Pushrank ne retire pas du CMS.
- Export : HTML, Markdown, CSV.
- CMS et champs (`i18n:dashboard.projects.cmsSettings.fields`) :
  - Shopify : `shopifyUrl` (domaine .myshopify.com), `shopifyClientId`, `shopifyClientSecret` [masqué], `shopifyBlogId` (appli personnalisée du Dev Dashboard, portée `write_content`) ; variante OAuth appli publique.
  - WordPress : `wpUrl`, `wpUsername`, `wpPassword` [masqué] (mot de passe d'application, WP ≥ 5.6, multilingue Polylang seulement).
  - Webflow : `webflowToken` [masqué], `webflowCollectionId` (corps dans `post-body` ou l'unique Rich Text).
  - Wix : `wixApiKey` [masqué], `wixSiteId`, `wixMemberId`.
  - Framer : `framerApiKey` [masqué], `framerProjectId`, `framerCollectionId`, correspondance des rôles `title`, `content`, `excerpt`, `image`, `date`, `metaTitle`, `metaDescription`.
  - Directus : `directusUrl`, `directusToken` [masqué], `directusAuthorId`, `directusCategoryId`, `directusLanguageCode`, `directusBlogUrl`.
  - Webhook : `webhookUrl`, `webhookSecret` [masqué] ; signature HMAC, en-tête `X-PushRank-Idempotency-Key`, champ `language`.
  - Types : `shopify`, `wordpress`, `webflow`, `wix`, `framer`, `directus`, `custom_webhook`, `custom_api`.
- File d'attente (`page_pref_Publication.txt`) : « Aucun article programmé pour l'instant. »

---

## 5. Search Console

### 5.1 Métriques
- Vue d'ensemble (`page_overview.txt`) : « 28 derniers jours », Clics 10, Impressions 1 027, Taux de clic 1,0 %, Position moyenne 48,8, comparaison « vs les 28 jours précédents », « 2 à 3 jours de décalage ». « Vos pages dans Google, par position » : Top 3 = 9, Top 10 = 64, Top 20 = 68.
- Requêtes : colonnes Mot-clé, Position, Variation, Clics, Impressions, CTR ; « Les requêtes qui totalisent au moins 10 impressions sur les 28 derniers jours » (`i18n:dashboard.overview.queries.states.empty.description`).
- Explorateur (`i18n:dashboard.performance.explorer`) : vues `keywords`, `new_keywords` (« jamais vu sur 16 mois d'historique »), `pages`, `page_groups`, `countries` ; tendances `growing`, `declining`, `stable`, `new`, `fromZero`. Groupes de pages par règle « Commence par » un chemin, groupes automatiques par premier segment d'URL.
- Snapshots exposés (outil MCP `get_gsc_snapshot`) : dimensions `date | page | query | query_page | page_date`, « n'appelle jamais GSC en direct ». Rétention de comparaison 90 jours (`seoActions.progress.gsc.retentionWarning`).

### 5.2 Actions SEO
- Écran (`page_actions.txt`) : « Corrigez vos pages une par une. Pushrank vérifie ensuite que la correction est en place. » « Analysé le 19 novembre · prochaine analyse automatique le 26 novembre » ; compteurs À faire 43 / En vérification 0 / Faites 0.
- Types (`i18n:dashboard.seoActions.types`) : `ai_recommendation`, `cannibalization`, `content_creation`, `decay`, `indexation`, `internal_linking`, `low_ctr`, `new_query`, `page_near_top3_authority` « Backlinks vers cette page », `quick_win`, `site_drop`, `sitemap`, `trending_query`, `winner`. Catégories : `backlinks`, `content`, `linking`, `technical` ; par page : `blog_page`, `collection_page`, `product_page`, `service_page`, `free_tools`, `seo`, `technical`.
- Statuts : `todo`, `in_progress`, `done`, `verified`, `still_present`, `ignored`. Motifs d'ignorance : `already_resolved`, `deferred`, `effort_disproportionate`, `false_positive`, `not_applicable`, `not_relevant`, `other`.
- Priorité : score `{score}/100` ventilé `impact` « Impact SEO », `ease` « Facilité », `volume`, `type` « Type de problème » ; niveaux `critical/high/medium/low` ; groupes de file : « À traiter en premier », « Ensuite », « Quand vous aurez le temps », « Optionnel ». Gain affiché « ≈ +{clicks} clics/mois », « Indirect » ou « Gain non estimé ».
- Dimensions : santé `critical`, `degraded`, `minor`, `sound` (« La santé ne contient jamais le volume de recherche ») ; opportunité `measured`, `measuring`, `not_applicable`, `unavailable`.
- Contrat V5 (`seoActions.v5`) : constat, sources (`gsc_period`, `page`, `page_opportunity`, `rule_catalogue`, `technical_issue`), « Impact santé : -{penalty} pts », méthode de contrôle `recrawl` ou `gsc_next_period`.
- Sources de mesure (`measuredBy.sources`) : `ai_agent`, `gsc`, `http_status`, `internal_link_recommendation`, `keyword_strategy`, `linking_analysis`, `prospect_audit`, `web_performance`.
- Retrait automatique (`autoResolution`) : `covered_page_no_gap`, `crawl_no_longer_detected`, `http_404_confirmed` (deux contrôles consécutifs), `http_404_user_confirmed`, `http_410`, `permanent_redirect`, `signal_resolved`.
- Suivi après correction : jalons 14 j, 28 j, 90 j ; « Moyenne journalière de clics : {before} avant… {after} après » ; positions des mots-clés suivis ; score de performance mobile/ordinateur.
- Exécuteurs (`executor.cta`) : `cannibalization` (garder la meilleure page, 301 ou fusion), `content`, `decay` (« prévu en V1.5 »), `h1`, `indexation` (URL Inspection), `linking`, `meta`, `pageContent`, `generic`. Suggestions meta : « Jusqu'à 20 suggestions restant à traiter sont préparées par projet, avec un maximum de 20 générations par jour. »
- Libellés FR des règles (`i18n:dashboard.prospectAudit.issues.rules`, extrait) : `missing_title` « Titre Google manquant », `title_too_long` « Titres longs, ajustement facultatif », `missing_meta_description` « Résumé Google manquant », `meta_description_length` « Longueur des résumés Google, ajustement facultatif », `footer_blog_link_missing` « Footer : lien vers le blog absent », `title_generic`, `title_stopword_prefix`, `title_keyword_stuffing`, `title_equals_h1`, `title_duplicate`, `meta_generic`, `meta_duplicate`, `h1_too_long`, `missing_h1`, `multiple_h1`, `missing_h2`, `insufficient_h2`, `heading_hierarchy_skip`, `low_word_count`, `content_intro_generic`, `content_text_walls`, `content_list_misuse`, `content_table_missing`, `content_conclusion_long`, `content_bold_misuse`, `eeat_author_missing`, `eeat_author_sameas_missing`, `eeat_date_missing`, `missing_image_alt`, `non_descriptive_image_filename`, `missing_structured_data`, `malformed_structured_data`, `og_missing`, `duplicate_content`, `trust_pages_missing`, `footer_html_sitemap_link_missing`, `footer_repeated_headings`, canonicaux (`canonical_missing`, `_loop`, `_404`, `_target_noindex`, `_target_redirect`, `_url_variant`, `_multiple_conflicting`, `_raw_rendered_mismatch`, `_sitemap_mismatch`), `accidental_noindex`, `non_indexable_page`, `redirect_chain`, `mixed_content`, `missing_viewport`, `not_https`, `https_redirect_missing`, `www_canonical_missing`, `ssl_cert_expiring` (< 30 j), `sitemap_missing`, `sitemap_invalid`, `sitemap_url_error`, `robots_blocks_important_pages`, `robots_blocks_assets`, `robots_missing_sitemap`, `ai_citation_crawlers_blocked`, `ai_training_crawlers_blocked`, Web Vitals `cwv_lcp`, `cwv_cls`, `cwv_inp`, `cwv_fcp`, `cwv_tbt`, `cwv_speed_index`, `core_web_vitals_poor`. Les titres affichés dans la liste d'actions (« Titre Google trop vague », « Blog absent du pied de page ») ne se trouvent ni dans l'i18n ni dans les bundles capturés : ils viennent du serveur (**inconnu**). Guides de correction pas à pas par CMS (Shopify, WordPress) pour chaque règle : `js:17iqgj2ek8lhz`.
- Contre-vérification (`js:0dzq981ek4edv`) : regroupements `recheck_tls` [not_https, https_redirect_missing, www_canonical_missing, ssl_cert_expiring], `refetch_sitemap`, `refetch_robots` ; issues `resolved | still_present | unavailable` ; échecs `resource_unreachable`, `access_denied`, `rate_limited`, `timeout`, `missing_evidence`, `stale_evidence`, `rule_not_checked`, etc.
- Limites : « Une seule proposition d'actions par jour et par site », « 20 générations de suggestions par jour » (`seoActions.errors`).

### 5.3 Prévisionnel
`i18n:dashboard.forecast.*` :
- Horizons : M6, M9, M12, cumul 12 mois ; vues `visits`, `orders`, `leads`, `subscribers`, `revenue`.
- Entrées : CTR « Table de référence Pushrank » ou « Calé sur vos clics réels : ×{factor} » ; trafic actuel GSC (28 j) ou « Estimation publique » ; volumes « Relevés au plus tôt le {date} » ; « Aucune requête ne pèse plus de {share} du gain ».
- Hypothèses : panier moyen, taux visite→achat, marge, valeur client, taux visite→prospect, taux de signature, MRR, churn, essai→payant, site < 1 an, HT/TTC ; origine `declared`, `defaultPublished`, `defaultPushrank`, `toConfirm`, `missing`.
- Requêtes écartées : `branded`, `discovery_volume_only`, `duplicate`, `excluded_landing_page`, `gsc_ctr_anomaly`, `ignored`, `navigational_intent`, `no_enriched_volume`, `off_topic`.
- Coût : « Premier mois au-dessus du coût », seuil de rentabilité, comparaison « Consultant SEO : {amount} HT par mois » ; coût `autopilot_public_price`, `shopify_billing`, `stripe_payment`, `manual_grant`.
- Conseil : « Publiez {n} articles par mois pour suivre la courbe » ; leviers actions / articles / mots-clés ; « Un article par requête : c'est le rythme de publication » (`overview.planCard.capacityHelp`).
- Indisponibilité : `insufficient_market_coverage`, `market_too_concentrated`, `market_snapshot_stale`, `market_volumes_pending`, `market_provider_error` ; constaté (POST `/fr/dashboard`) : `"reason":"insufficient_market_coverage"` puis `"market_volumes_pending"`.
- Gains par requête : « Ce que chaque requête vous apporterait par mois si votre page passait 3ᵉ sur Google. » (`overview.winnableQueries.gainHelp`).
- Formule exacte de la courbe et table de CTR : **inconnues**.

### 5.4 Réanalyse
- Analyse de site = workflow `site_analysis` (api:/api/workflows/72928636…) : `crawl_start` 5 % → `crawl_progress` (5,5 à 19,5 %) → `crawl_done` 20 % → `niche_start` 33 % → `technical_start` 45 % → `keywords_start` 60 % → `benchmark_start` 88 % → `strategy_start` 91 % → `target_keyword_inference_start` 97 % → `anchor_relevance_start` 98,5 % → `anchor_relevance_done` 99,5 % → `SUCCESS finalizing` 99 (`"workflow":"site_analysis","outcome":"success"`). Durée constatée ~10 min (crawl 293,9 s).
- `crawl_done.data.summary` : `crawl_page_budget` 125, `crawl_timeout_seconds` 2400, `discovered_urls_count` 180, `eligible_urls_count` 172, `coverage_ratio` 0,699, `sitemap_declared_urls_count` 176, `sitemap_covered_urls_count` 123, `truncated_reason "max_pages"`, `excluded_by_reason {asset, legal, auth, ai_excluded}`, `storefront_password_protected`, `js_render_failed_count`. Détection CMS (`cms_detection` v2, `confidence "high"`, `publishing.status "supported_connector"`).
- `anchor_relevance_done.data` : `judged` 320, `anchor_problems` 41, `bad_descriptive_replacement` 41, `cost_usd_total` 0,0518.
- Hebdomadaire : « prochaine analyse automatique le 26 novembre » ; « Analyse complète du site · Recrawle l'intégralité du site et recalcule tous les constats SEO » (`dashboard.deepAnalysis`) ; quota de réanalyses (essai 4, Autopilote 20/mois) ; « Sans Search Console, le résultat sera partiel ».
- Réanalyse d'une page : outil MCP `reanalyze_page` « avec débit de crédits et idempotence ».

### 5.5 Rapports
- Hebdomadaire (lundi) et mensuel (1er du mois), « résumés IA… aux propriétaires de l'espace », « jeu de données Search Console compact et déjà filtré » (`Rapports.txt`).
- Digests (outil MCP `get_gsc_digest`) : `dashboard_digest | weekly_gsc | monthly_gsc`.
- Écran « Rapport consultant » / « Rapport mensuel de votre consultant » (`tour/rapport.txt`) : contenu **inconnu**.

---

## 6. Visibilité IA, backlinks, maillage

### 6.1 Visibilité IA
- Moteurs (`i18n:dashboard.aiVisibility.providers`) : `chat_gpt`, `claude`, `gemini`, `google_aio` « Aperçu IA Google », `perplexity`.
- Écran (`tour/visibilite_ia.png`) : onglets « Vue d'ensemble » / « Sujets suivis », bouton « Relancer la collecte » ; cartes « Mentions de marque 0 % · 0 réponses sur 49 », « Citations du site 0 % · 0 réponses sur 49 », « Sujets sans mention 10/10 » ; par moteur « 0 / 10 mentions · 0 / 10 citations » ; « Comparé aux concurrents » (mentions et citations par domaine).
- Cadence : « L'historique se construit à chaque relevé, une fois par mois. » ; relevé 16 nov., « Prochain relevé le 7 déc. 2026 » (`page_overview.txt`).
- Lecture MCP `get_ai_visibility` : « prompts suivis, score, résultats par prompt et par moteur IA (cité, mentionné, rang, extrait)… comparaison avec les concurrents » ; écriture `manage_ai_visibility_prompts` (`add`, `remove`, `rename`) ; « Un prompt reformulé repart sans historique ».
- Choix des 10 prompts et calcul du score : **inconnus**.

### 6.2 Backlinks
- Écran (`tour/backlinks.png`) : « Mes backlinks » / « Acheter des backlinks » ; « Vos achats apparaîtront ici pendant la publication de vos liens. »
- Backlink offert : une page du site + ancre, après les 5 étapes, propriétaire seulement, « commandé à la fin de l'essai, avec le premier mois payé » (`i18n:dashboard.welcome.gift*`, outil `claim_welcome_gift`).
- Offre accompagnée : « 10 backlinks par mois », « Sites choisis et commandés pour vous » (`i18n:plans.accompanied`).
- Action SEO `page_near_top3_authority` ; le mot-clé en 4e-10e place reçoit « Obtenir des backlinks vers cette page ».
- Analyse du profil de liens externes : **inconnue**.

### 6.3 Maillage interne
- Écran `/dashboard/maillage` derrière `FF_INTERNAL_LINKING` (grisé dans la sidebar).
- Pendant l'analyse : `anchor_relevance` (320 paires lien/ancre jugées, 41 ancres à remplacer).
- Règles : `insufficient_links`, `insufficient_product_links`, `weakly_linked_page`, `weakly_linked_business_page`, `orphan_page`, `deep_page` (> 4 clics), `over_linked_page`, `too_many_internal_links`, `broken_internal_link`, `generic_anchor`, `empty_link_anchor`.
- Dans les articles : N liens internes par article (3 par défaut) + lien imposé par le brief.

---

## 7. États, statuts et compteurs exposés

- Workflow (api:status) : `state` `PENDING | STARTED | RETRY | SUCCESS` (+ `FAILURE` **non observé**) ; `event` ; `progress` 0-100 ; `info.finalization "completion_pending"`.
- Article : `status` `draft | scheduled | published | failed` (+ `publishing`, `in_review`) ; `imageStatus` `ready` (autres **inconnus**) ; `outcomeStatus` `ready` ; `quality.status` `passed | needs_revision | unchecked` ; `draftState`.
- Sujet : `preparation` `to_prepare | ready | generating | in_review | published | failed | dismissed` ; plan `queued | generating | generated | failed`.
- Mot-clé : `candidate | covered | ignored` ; collecte « Collecte incomplète », « mots-clés sans données de volume » ; `retryOutcome` `accepted | already_running | nothing_retryable`.
- Action SEO : `todo | in_progress | done | verified | still_present | ignored`.
- CMS : `connected | not_connected | reconnect | error`. GSC : `disconnected | noProperty | syncing | error | accessDenied | interrupted`.
- Profil : `incomplete | ready` ; référence `current | missing | stale` ; préparation `idle | queued | running | failed`.
- Audit initial : score SEO global avec niveaux `critical | to_optimize | good | excellent` ; gravités `bloquante | majeure | mineure | strategique` ; « Analyse partielle ».
- Compteurs (overview) : quotas d'essai Articles 0/5, Actions SEO 0/30, Réanalyses 0/4 ; « Ce que Pushrank a fait · 30 derniers jours » (articles publiés, programmés, actions traitées) ; donuts articles (`published`, `inProgress`, `error`) et actions (`active`, `done`, `urgent`) ; statistiques multi-sites `organicTraffic`, `publishedArticles`, `pendingActions`, `activeProjects` (périodes 7/28/90 j).
- Notifications (`i18n:Notifications`) : `analysisComplete`, `analysisError`, `articleComplete`, `articleError`, `autoGenerationSkipped`, `backlinkOrderMessage`, `pageSpeedComplete`, `pageSpeedError`.
- Médailles (`i18n:dashboard.medals`) : `first`, `top3`, `top10` (par mot-clé), `clicks_milestone` (clics en 28 j), `best_month` (+10 % sur le mois précédent ; « Un mois à 500 clics »).
- Copilote : sources `actions`, `ai_visibility`, `articles`, `business_profile`, `content_plan`, `doctrine` « Méthode Pushrank », `internal_links`, `keywords`, `page`, `performance`, `search_console`, `site_structure`.

---

## 8. Crédits et quotas

- Offre constatée : Autopilote (`offerId: "autopilote-beta-2026"`, POST `/api/stripe/checkout`), 89 € HT/mois, 1 site, 30 articles/mois, 20 réanalyses/mois, actions SEO illimitées (analyse-onboarding.md, `i18n:dashboard.overview.planCard.items`). Essai : 5 articles, 30 actions SEO, 4 réanalyses « décomptés sur toute la durée de l'essai » (`page_overview.txt`). Durée d'essai : 14 j constatés (Stripe) mais l'i18n dit « 7 jours » (`billing.startTrial`) : écart non résolu.
- Plans nommés (`billing.planNames`) : `free`, `starter`, `pro`, `enterprise` « Business », `autopilote`, `growth`, `scale`, `shopify_connector` (« Gratuit, sans abonnement »).
- Crédits IA : 10 inclus constatés (8 après une réécriture de section facturée « -2 », `tour/credits.png`). Packs : 50 crédits 9,90 €, 200 crédits 29,90 €, 1 000 crédits 99,00 €, « disponibles avec un abonnement actif ». Les crédits achetés « n'expirent jamais ». Partagés au niveau de l'organisation.
- Règles de débit (`i18n:paidAction`) : « Le débit a lieu au lancement, pas à la fin. », remboursement si aucun résultat exploitable ; hors quota, un article supplémentaire est payable en crédits (`overQuota.produces.articles`, « Vos crédits vous sont rendus si le contrôle qualité recale l'article ») ; idem pour une réanalyse.
- « générer un article consomme un article de ce quota et dépense des crédits » (`billing.usageHints.articles`).
- Coûts en crédits par action : seule la réécriture de section (2 crédits) est constatée. Copilote, enrichissement, réanalyse de page, déblocage hors quota : coût renvoyé par le serveur (`unlockCost`, `{cost}`), **inconnu**. Coût fournisseur affiché : `estimatedCost "$$0.18"` par article.
- Autres limites : quotas avertis à 80 % puis 100 % (`billing.faqItems.quotas.a`) ; plusieurs sites multiplient les quotas partagés (`dashboard.sidebar.addSite.quotaBoostNotice`) ; garantie de remboursement 30 jours ; MCP : token manuel sans expiration, OAuth access 1 h / refresh 30 j, scopes `mcp:projects:read`, `mcp:actions:read|write`, `mcp:articles:generate|publish|write`, `mcp:keywords:write`, `mcp:analysis:run`, `mcp:editorial:write`, `mcp:integrations:write`, `mcp:backlinks:write`, `mcp:ai-visibility:write`.
