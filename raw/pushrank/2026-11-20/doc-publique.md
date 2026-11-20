# Pushrank : la mécanique d'après ses pages publiques

Relevé du 20/11/2026. Seules des pages publiques ont été lues, sans connexion ni formulaire envoyé. Sites : pushrank.io (site marketing, FR et EN), app.pushrank.io (pages publiques de l'app), ai.pushrank.io (serveur MCP, métadonnées OAuth). « inconnu » : les pages publiques n'en disent rien. « Déduction » : mon interprétation, pas un fait publié.

Copies brutes : `/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/8fd8145f-9814-43b3-8290-70903d23fc49/scratchpad/pushrank/pub/` (html/, clean/, js/).

## 0. Sources (étiquettes citées plus bas)

| Étiquette | URL |
|---|---|
| ACC | https://pushrank.io/fr |
| PRIX | https://pushrank.io/fr/pricing |
| LLMS | https://pushrank.io/llms.txt |
| RED | https://pushrank.io/fr/features/redaction-seo-ia |
| KW | https://pushrank.io/fr/features/recherche-mots-cles |
| AGENT | https://pushrank.io/fr/features/agent-seo |
| GSC | https://pushrank.io/fr/features/search-console |
| MAIL | https://pushrank.io/fr/features/maillage-interne |
| AUDIT | https://pushrank.io/fr/features/audit-seo |
| ONPAGE | https://pushrank.io/fr/features/optimisation-seo |
| RANK | https://pushrank.io/fr/features/suivi-de-positionnement |
| CANNI | https://pushrank.io/fr/features/cannibalisation |
| SEM / CHAT / UBER | https://pushrank.io/fr/comparer/alternative-semrush · …/alternative-chatseo · …/alternative-ubersuggest |
| MCP | https://pushrank.io/fr/mcp (EN : https://pushrank.io/mcp), mis à jour le 9 oct. 2026 |
| DOC | https://app.pushrank.io/fr/docs/mcp, « Documentation API & MCP » : probablement la cible du lien « Lire la documentation » (déduction : c'est la `resource_documentation` déclarée dans OAUTH) |
| OAUTH | https://ai.pushrank.io/.well-known/oauth-protected-resource |
| BOT | https://app.pushrank.io/fr/bot |
| BLCGV | https://app.pushrank.io/fr/backlinks-terms (CGV des backlinks, version du 4 sept. 2026) |
| CGV / CGU / PRIV / MENT | https://pushrank.io/fr/cgv (4 nov. 2026) · /fr/cgu (19 août 2026) · /fr/privacy-policy (10 oct. 2026) · /fr/legal-notices |
| CONTACT | https://pushrank.io/fr/contact |
| OUTT / OUTM | https://pushrank.io/fr/outils/balise-title · https://pushrank.io/fr/outils/meta-description (et leur JS public : `/_next/static/chunks/0g76ta0qs-xor.js`, `/_next/static/chunks/1efgwb-7vz015.js`) |
| CL-xxx | https://pushrank.io/fr/changelog/<slug> (index : https://pushrank.io/fr/changelog) |
| G-AIO / G-KM / G-LCP / G-ORPH | https://pushrank.io/fr/glossaire/ai-overviews · …/keyword-mapping · …/largest-contentful-paint · …/page-orpheline |
| B-ECOM / B-AUDIT / B-AEO / B-GEO / B-AGENTS | https://pushrank.io/fr/blog/seo-et-e-commerce · …/comment-faire-un-audit-seo · …/top-5-meilleurs-outils-aeo · …/top-5-meilleurs-outils-geo-2026 · …/top-6-des-meilleurs-agents-ia-seo |

Pas de centre d'aide public : docs.pushrank.io et help.pushrank.io ne résolvent pas, pushrank.io/docs et /help renvoient 404, et « le support est dans l'app » [CONTACT]. La seule documentation technique publique est DOC.

Éditeur : TECHINS8 SAS, Paris, président Lucien Arbieu [MENT]. Le blog est signé « KONE Souleymane, CEO de PushRank et consultant SEO » [B-ECOM]. La page « À propos » de l'app parle de Peak Lab, et le contact du robot est contact@peaklab.fr [BOT].

---

## 1. Choix des sujets et des mots-clés

**Trois sources croisées** [KW] :
- une base de mots-clés Google, interrogée à partir de l'offre du site et complétée par les suggestions de Google ;
- les quick wins de la Search Console ;
- l'analyse de la SERP et les mots-clés de 3 concurrents, que Pushrank repère sur Google et que l'utilisateur confirme à l'inscription.

Fournisseur de volumes : « une base de mots-clés externe » [UBER], nom non publié. Déduction : `get_keyword_metrics` prend par défaut `locale=fr, locationCode=2250` [DOC], qui est le code de localisation France de DataForSEO et de Google Ads. Le fournisseur reste inconnu.

**Métriques par mot-clé** : volume mensuel, difficulté sur 100, tendance sur 12 mois, intention [KW]. Chaque mot-clé a aussi un statut, une priorité (`priorityScore`), sa couverture par un article et une « intention canonique » [DOC]. Les mots-clés ajoutés sont enrichis (volume, difficulté, SERP, intention) sans crédit si l'abonnement est actif [DOC].

**Deux familles** [KW] :
- *À améliorer* : requêtes GSC en position 4 à 20 avec au moins 100 impressions sur 28 jours, action « Améliorer la page ».
- *À conquérir* : requêtes où le site n'est pas positionné, avec volume, difficulté et type de page à créer (article, comparatif, fiche produit, page de collection, page de service…). Le type est déduit de la SERP, une fois celle-ci analysée.

**Règle d'action selon la position** [RANK] : top 3, rien à faire ; 4e à 15e place, renforcer la page ; au-delà, surveiller ; aucune page, en créer une. [KW] formule la même chose : écrire un article, améliorer une page ou surveiller.

**Les trois questions avant de viser un mot-clé** [KW] : les gens le cherchent-ils (volume) ? peut-on s'y positionner (difficulté) ? rapporte-t-il du business (l'offre) ?

**Volume** : la recherche ajoute jusqu'à 200 nouveaux mots-clés par site et par mois avec l'abonnement, 150 pendant l'essai [RANK][KW]. Les mots-clés viennent aussi de la GSC et de l'analyse du site, et l'utilisateur retire ceux qui ne comptent pas [RANK]. La découverte de mots-clés tourne chaque jour [AGENT]. Pas d'import de fichier ; l'ajout se fait via MCP (`add_keywords`, 100 au plus par appel) [SEM][DOC].

**Plan de contenu (plan éditorial du mois)** :
- l'agent le prépare le 1er du mois, priorisé Haute / Moyenne / Basse, à partir des requêtes et des pages de la Search Console [AGENT] ;
- chaque sujet est rattaché à la page business la plus proche (produit ou service de préférence), et l'article y renvoie [MAIL] ;
- l'utilisateur valide le plan, Pushrank rédige et programme, jusqu'à 30 articles par mois [SEM][UBER] ;
- un sujet du plan se génère directement (`generate_article_from_plan_item`), et `list_content_plan` donne l'état de chaque sujet [DOC]. Les valeurs d'état : inconnu.

**Clusters / cocon** : le cocon sémantique et le silo ne sont expliqués que comme concepts ; Pushrank dit poser des liens contextuels [MAIL]. Aucun regroupement en clusters n'est documenté : inconnu.

**Longue traîne** : aucune règle publiée (inconnu). Les exemples montrent des requêtes de 3 ou 4 mots à faible difficulté (19 à 41/100) [KW].

**Profil du site** : à l'inscription, on choisit e-commerce, SaaS ou site vitrine. Ce choix change les pages analysées en premier, les catégories de recommandations, l'appel à l'action des articles, la taille de l'exploration et la longueur minimale des articles [AGENT][RED].

**Philosophie** : « Pushrank choisit lequel écrire, et lequel laisser tomber » ; il écarte les sujets déjà couverts et réécrit une page existante plutôt que d'en ajouter une concurrente [ACC]. Côté e-commerce, le blog du fondateur priorise ainsi : catégories et fiches (Haute) > guides d'achat (Haute, « meilleur investissement éditorial ») > comparatifs, articles pratiques, tutoriels, FAQ (Moyenne) > actualités de marque (Basse) ; « tant que vos pages catégories ne sont pas optimisées, produire du blog revient à construire un étage sur des fondations incomplètes » [B-ECOM]. Rien n'indique que cette grille soit codée dans l'outil.

---

## 2. Rédaction d'un article

### 2.1 Contrôles avant d'écrire
- `get_article_generation_readiness` vérifie le quota, la complétude du brief, la cannibalisation et les avertissements SERP, sans rien créer. Entrées : `keyword`, `intent`, `articleType`, puis `niche` et `languageCode` en option [DOC].
- Anti-cannibalisation : le mot-clé est comparé aux articles publiés ou programmés et aux pages éditoriales du site. Si un contenu le cible déjà, l'utilisateur est prévenu avant la rédaction ; en génération automatique, Pushrank passe au mot-clé suivant [CANNI].
- Si Google ne classe pas d'articles sur la requête, l'utilisateur est aussi prévenu « avant de dépenser quoi que ce soit » [CHAT].
- Quand un article couvre déjà le mot-clé, Pushrank propose « Améliorer l'article existant » : l'IA réécrit en ajoutant les parties manquantes et en approfondissant les passages légers, l'utilisateur relit puis met lui-même à jour le CMS. Coût : 4 crédits IA, rendus si l'IA échoue ou ne change rien [CL-mot-cle-deja-couvert].
- Le contexte projet doit être construit. En cas d'échec, `retry_project_context` le relance [DOC].

### 2.2 Recherche
- La SERP est lue avant d'écrire : titres et extraits des premiers résultats, angles couverts, type de page dominant (exemple : « Article / guide ») [RED]. Les titres concurrents ne sont pas recopiés, ils servent à construire le plan [RED].
- « Résultats de Google, recherche web et base SEO sont interrogés au moment d'écrire. Seules les sources officielles sont citées. » [RED]
- L'IA consulte une base de connaissances : les contenus de Souleymane Koné réécrits en règles de rédaction [RED][AGENT][CHAT]. Les documents internes de ce RAG ne sont pas exposés [DOC].
- « People also ask » : jamais mentionné (inconnu).
- Lecture du contenu complet des pages concurrentes : non mentionnée. Seuls les titres et extraits le sont (inconnu au-delà).

### 2.3 Brief
Avant la première ligne : plan de l'article (H2), intention de recherche, longueur visée. Exemple affiché : « Informationnel », 4 H2, « Longueur visée 1 500 à 2 500 mots » [RED]. `generate_article` accepte un `brief` libre, un `opportunityId` et `acknowledgeWarnings` [DOC].

### 2.4 Types et intention
- Formats : guide, comparatif, tutoriel, avis, article promotionnel, ou le modèle de l'utilisateur. Pas de fiches produit ni de pages de service [RED].
- `intent` est obligatoire à la génération, `articleType` est optionnel [DOC]. La liste exacte des valeurs d'intention est inconnue ; « Informationnel » apparaît dans l'exemple [RED].

### 2.5 Réglages de rédaction (Articles › Préférences › Écriture & SEO) [CL-reglages-redaction-articles]
- Longueur : courte, standard ou longue. La correspondance chiffrée (le « ~60 % » et le « ~140 % » de la longueur attendue) n'est pas publique : inconnu. La longueur minimale dépend du type de site [AGENT].
- FAQ : incluse ou omise.
- Résumé en tête : inclus ou omis.
- Nombre de parties : auto, 3, 4 à 6, ou 7 et plus.
- Mots interdits : liste libre.
- Le contrôle qualité suit ces choix.
- Autres réglages : ton, point de vue, appel à l'action, consignes d'écriture [RED].
- Langues : FR, EN, IT, puis ES, NL, DE depuis le 12/11/2026. Le sommaire, la FAQ et les CTA suivent la langue de l'article [CL-six-langues-articles-es-nl-de].

### 2.6 Structure livrée
- Title, meta description, H1 unique, intertitres, données structurées, images avec alt, liens internes vers de vraies pages [RED].
- Champs éditables via MCP : `title, slug, content, metaDescription, faqData, ctaData, robotsConfig{index, follow, noSnippet, noArchive}, featuredImageAlt`. Un `ctaData` vide reste sans CTA, et un CTA sans URL valide n'est pas affiché [DOC].
- Sommaire (table des matières) : présent, il suit la langue [CL-six-langues].
- Passages « citables » pour les IA [ACC].
- Garde-fous : aucun prix ni offre inventés, aucun lien vers un concurrent, rédaction à partir de ce que Pushrank sait de l'activité [RED].
- Le blog du fondateur (non présenté comme produit par l'outil) suit ce gabarit : H2 rédigés en questions, auteur et date, « Sommaire », tableaux, conclusion, « À lire aussi » (3 liens) [B-ECOM].

### 2.7 Contexte de marque utilisé
- Contexte éditorial : `brandName, primaryOffer, audience, benefits, positioning, tone, proofs[]{claim, sourceUrl, excerpt}` [DOC].
- Profil d'activité fait par fait : offre, audience, marché, objectif, règle, contrainte, saisonnalité, terme. Chaque fait porte un statut (proposé, confirmé, rejeté), sa provenance et une décision. Un « socle » de champs est obligatoire, et un « mode historique » sert à reprendre un profil existant (`adopt_business_profile`) [DOC].
- Opérations prévues : déclarer, remplacer, confirmer, rejeter (rétablissable), retirer (définitif), rétablir, réordonner les offres. Toutes passent par un contrôle de révision (`expectedRevision`) [DOC].

### 2.8 Contrôle qualité
- Score sur 100. En mode automatique, un article ne part que s'il obtient au moins 70/100 [RED].
- Chaque article est contrôlé selon les règles de la méthode [RED][CHAT]. Les ancres sont vérifiées : descriptives, sans « cliquez ici » ni « en savoir plus » [MAIL].
- Les rapports qualité et les « points à améliorer » sont stockés avec l'article [DOC][CL-copilote-demandes-langue-suivi].
- Le gate de publication bloque un article en échec, sauf acquittement explicite (`acknowledgeQualityOverride`). Une publication programmée ne contourne jamais le gate [MCP][DOC].
- La liste complète des critères et leur pondération : inconnu.

### 2.9 Images
- Couverture : un modèle se règle une fois (Articles › Préférences › Image de couverture) avec bibliothèque de photos, logo dans le coin choisi, police, taille et couleur du titre, voile, flou, et un aperçu en direct. Elle est appliquée à chaque nouvel article, sans crédit. Dans l'éditeur, on peut changer de photo, utiliser la sienne avec le modèle, ou poser une image finale telle quelle [CL-couverture-article-modele-marque].
- Images du corps : photos libres de droits, cherchées dans la langue de l'article [CL-couverture]. La banque d'images utilisée : inconnu.
- Génération d'images par IA : non mentionnée (inconnu).

### 2.10 Modèles d'IA
Anthropic Claude : Haiku pour les tâches de volume, Sonnet pour les décisions stratégiques, avec un routage par type de tâche [ACC]. Selon PRIV, les fournisseurs de modèles ne reçoivent que le contexte nécessaire et n'entraînent pas leurs modèles dessus.

---

## 3. Publication

### 3.1 CMS
- WordPress, Shopify, Webflow, Wix, Framer, plus un webhook personnalisé pour les sites sur mesure. Pushrank « publie et met à jour » le contenu [ACC]. Via MCP, `publish_article_to_cms` « publie ou met à jour réellement » l'article [DOC].
- Pushrank n'écrit dans le CMS que pour publier ses propres articles. Les corrections des pages existantes sont à copier-coller par l'utilisateur [AGENT][ONPAGE].
- WordPress : utilisateur + URL (`wpUrl`, `wpUsername`, identifiants saisis dans le tableau de bord). Le test de connexion dit précisément ce qui bloque [DOC][CL-publication-plus-fiable-cms].
- Webflow : collection au choix (`webflowCollectionId`), dont Pushrank lit les champs [CL-publication-plus-fiable-cms].
- Wix : `wixSiteId`, `wixMemberId`. Framer, « si activé » : `framerProjectId`, `framerCollectionId`, `framerFieldMapping` [DOC].
- **Shopify** : configurable seulement dans le tableau de bord, pas via MCP (« Shopify reste dans le tableau de bord ») [DOC]. Pour la langue, l'adresse est construite sur le domaine principal de la boutique [CL-publication-sous-dossier-langue]. Les actions techniques et les guides de redirection donnent la marche à suivre Shopify [CL-actions-seo-plus-precises][CL-cannibalisation-choisir-page]. Une facturation « via Shopify App Pricing » existe (890 € HT par an) [CGV], mais aucune fiche publique sur l'App Store (apps.shopify.com/pushrank renvoie 404). Inconnu publiquement : app personnalisée, client id/secret, portées, blog id, « Adresse du blog ».
- Les secrets sont en écriture seule : Pushrank ne renvoie jamais mots de passe, jetons Google ni identifiants CMS. `get_cms_config` ne dit que leur présence [MCP][DOC].
- Multilingue : Pushrank détecte les langues du site et leur sous-dossier (/fr, /en…), réglables dans « Langues du site ». À la publication, l'article part dans le sous-dossier de sa langue (Wix Multilingual, Polylang, langues Webflow, domaine principal pour Shopify ; le webhook transmet la langue). Sans sous-dossier déclaré, l'article revient en brouillon avec la raison, et une publication programmée suit la même règle [CL-publication-sous-dossier-langue].

### 3.2 Planification et cadence
- Réglage dans Articles → Planification (« carte des Sujets ») : interrupteur, jours, heure, fuseau [CL-planification-automatique-articles][DOC].
- Fuseaux proposés : Europe/Paris, Europe/London, America/New_York, America/Los_Angeles, Asia/Tokyo. Heure de 0 à 23, de 0 à 7 jours (mon…sun) [DOC].
- Environ une heure avant chaque créneau, Pushrank lance la rédaction du sujet suivant de la liste [CL-planification].
- « Publier sans relecture » : l'article est publié à l'heure prévue si les contrôles qualité passent et que le CMS est connecté. Sinon il reste en brouillon [CL-planification]. Ce réglage demande le scope `mcp:articles:publish` [DOC].
- `get_publishing_schedule` renvoie le prochain article prévu et ce que le quota permet d'ici son renouvellement [DOC].
- Publication ponctuelle : `schedule_article_publication` (date ISO future avec décalage horaire) et `cancel_article_publication_schedule`, refusé si le worker a déjà pris la tâche [DOC]. Déduction : il y a une file traitée par un worker de publication.
- Suivi d'une génération ou d'une publication : `get_workflow_status` (requestId ou articleId, publicationJobId) [DOC].
- Garde-fou : si la connexion au site n'est plus valide, un article programmé revient en brouillon et l'utilisateur est prévenu [CL-publication-plus-fiable-cms].
- Relecture par défaut : génération et publication automatiques restent désactivées tant qu'on ne les active pas [AGENT]. L'offre Growth inclut « tes articles validés avant publication » par l'équipe [PRIX].
- Statut synchronisé à la main : `update_article_status` (draft/published, cmsUrl HTTPS, publishedAt) [DOC].

### 3.3 Après publication
- Performance : `get_article_performance` lit les données GSC conservées de la page publiée, sans appel Google en direct [DOC]. Avec la GSC, on suit les clics et impressions de chaque page [MAIL].
- Demande d'indexation : rien ne l'indique. Pushrank demande à Google un accès en **lecture seule** et « ne peut ni modifier ta propriété, ni soumettre de sitemap » [GSC]. Indexing API, IndexNow : non mentionnés, donc inconnu, et probablement absents (déduction).
- Mise à jour : « Améliorer l'article existant » (§ 2.1), puis mise à jour sur le CMS [CL-mot-cle-deja-couvert]. Aucun rafraîchissement périodique automatique des articles n'est annoncé (inconnu).
- llms.txt : Pushrank dit le générer et le maintenir [ACC]. Le mécanisme de dépôt sur le site : inconnu.

---

## 4. Search Console

### 4.1 Import et données
- Connexion Google en lecture seule ; une connexion couvre tous les sites de l'espace, chacun associé automatiquement à sa propriété [GSC]. Depuis le 16/11/2026, chaque site peut avoir son propre compte Google [CL-search-console-par-site].
- Historique : jusqu'à 16 mois rapatriés à la connexion, puis une mise à jour chaque nuit, avec les 2 à 3 jours de retard de Google [GSC].
- Données : requêtes, impressions, clics, positions, URL [PRIV]. Clics, impressions, CTR et position moyenne sur 28 jours, comparés aux 28 jours précédents [GSC].
- Snapshots par dimension : `date | page | query | query_page | page_date`, avec période et comparaison de même durée [DOC]. Conservation jusqu'à 90 jours côté MCP [MCP].
- Répartition des pages en top 3, top 10, top 20 à côté de la position moyenne [RANK].
- Sans GSC : l'audit, les mots-clés et la rédaction marchent, avec une visibilité estimée « à partir des positions publiques ». Pas de quick wins, pas d'alertes de baisse, pas d'e-mails [GSC].

### 4.2 Digests et rapports
- Trois types : `dashboard_digest`, `weekly_gsc`, `monthly_gsc` [DOC].
- E-mails : « chaque lundi et chaque 1er du mois », avec un résumé et les 3 actions prioritaires [GSC][AGENT]. Le changelog du 20/10/2026 dit que le rapport hebdo arrive désormais **le mercredi matin** et couvre la semaine qui vient de finir. Il montre la courbe des clics, les pages entrées dans le top 3 ou le top 10, celles qui montent ou baissent, et les nouvelles requêtes ; le mensuel a la même présentation [CL-rapport-search-console-hebdo]. Contradiction entre les deux pages ; le changelog est le plus récent.

### 4.3 Actions SEO (opportunités)
- Calculées chaque nuit à partir de la GSC [GSC] : quick wins (position 4 à 20, au moins 100 impressions), CTR faible, pages en baisse (au moins −30 % de clics ou d'impressions d'une période à l'autre [RANK]), cannibalisation [GSC][CANNI]. Via MCP : « quick wins, low CTR, cannibalization, decay… » [MCP].
- Ordre de décision depuis le 16/11/2026 : d'abord une baisse, puis un CTR faible, puis une page proche du haut des résultats. Le signal GSC doit être rapproché d'un problème encore présent sur la page ; sans problème établi, l'action reste une information chiffrée et ne propose pas de réécriture [CL-actions-seo-opportunites-google-acces-technique].
- Pour une baisse, Pushrank montre le diff de la page entre deux analyses (title, H1, canonical, code HTTP) ou dit que l'historique ne suffit pas pour conclure [CL-actions-seo-opportunites].
- Contenu d'une action : évolution GSC, recherches concernées, title et meta proposés, conseils selon le type de page, contenus trop ressemblants, images et données structurées (types attendus et trouvés), canonical déclaré face à ce que Google a observé, couverture et blocages robots/sitemap [CL-actions-seo-plus-precises].
- Chaque action technique donne la marche à suivre pour WordPress, Shopify ou un autre CMS. Après correction, Pushrank relit la page et montre ce qui reste à faire [CL-actions-seo-plus-precises].
- Tri par gravité (bloquant, majeur, mineur), puis par effort [ONPAGE].
- Statuts : `active` (défaut) | `todo` | `in_progress` | `done` | `verified` | `still_present` | `ignored`. Filtres : type, severity, priority, source, query, pageUrl, priorityMin [DOC].
- Fermeture automatique : quand la GSC ne montre plus le problème, l'action se ferme d'elle-même [GSC].
- Vitesse : mesures PageSpeed (LCP…) avec leur source et leur période, conseils par plateforme, relance de mesure mobile et ordinateur. Le suivi sépare la correction déclarée de l'amélioration observée : seules les données réelles des visiteurs mobiles relevées par Google (CrUX) confirment l'amélioration [CL-vitesse-des-pages-conseils][G-LCP].
- Accès technique : preuves affichées (expiration du certificat, redirections, ressources HTTP, variantes du domaine). Une erreur HTTPS ponctuelle ne suffit pas à déclarer le site en HTTP [CL-actions-seo-opportunites].
- Cannibalisation : signalée quand 2 pages reçoivent chacune au moins 20 impressions sur la même requête [CANNI][G-KM], et seulement si les résultats Google et la GSC la confirment sur 4 semaines complètes [CL-cannibalisation-choisir-page]. Pushrank désigne la page à garder (marque, canoniques, audience de chaque page), recommande une 301 ou une fusion, donne un guide WordPress/Shopify, vérifie que la redirection est en place puis suit son effet [CL-cannibalisation][CANNI]. L'écran Mots-clés compte aussi comme cannibalisation plusieurs pages positionnées sur un même mot-clé dans les 30 derniers jours [CANNI].

### 4.4 « Mots-clés à améliorer / à conquérir »
Voir § 1 [KW].

### 4.5 Relevés de position
- Lecture de la première page Google (10 résultats) dans le pays et la langue du site, chaque mois et à la demande, avec la page positionnée et la date [RANK].
- Au-delà de la première page, c'est la moyenne GSC qui sert de position [RANK].
- Un relevé de plus de 30 jours est déclaré périmé [RANK].
- Le top 10 est affiché avec le type de page que la SERP récompense [RANK]. Pas de suivi des concurrents dans le temps [RANK].
- Règle de lecture : réagir aux tendances, pas aux oscillations, par exemple un groupe de mots-clés qui chute ensemble ou une baisse confirmée sur plusieurs relevés [RANK].

### 4.6 Prévisionnel SEO
`get_seo_forecast` donne « l'estimation Pushrank (curseur à sa position par défaut) avec sa courbe, M6, M12, cumul, coût, seuil, couverture, repère consultant, hypothèses et provenance, ou la raison de son indisponibilité », présentée comme une hypothèse et non une garantie [DOC]. Méthode de calcul : inconnu.

### 4.7 Réanalyse des pages
- `get_page_reanalysis_readiness` vérifie l'URL, la page, les doublons et les crédits ; `reanalyze_page` relance l'analyse normale d'une page, débite des crédits et gère l'idempotence [DOC].
- Analyses complètes du site : jusqu'à 20 par mois avec l'abonnement [AUDIT][CHAT].

### 4.8 Rapport mensuel du consultant
Offre Growth : consultant attitré qui supervise la Search Console, une heure de visio par mois, site et concurrents analysés chaque mois, articles validés avant publication [PRIX]. Le blog mentionne aussi une « option consultant dédié à 500 € HT » [B-AGENTS]. Format du rapport : inconnu, au-delà du « repère consultant » du prévisionnel [DOC].

### 4.9 Audit (score SEO)
- Score sur 100, avec une note par axe : technique, contenu, maillage. Il vient de l'exploration du site, pas de la GSC [GSC][AUDIT].
- Points vérifiés :
  - Core Web Vitals (LCP, CLS, INP) d'après Google : données Chrome réelles si Google en a, sinon Lighthouse [AUDIT][G-LCP] ;
  - liens internes vers des pages en 404 ou 5xx, URL mortes du sitemap, chaînes de redirections ;
  - indexabilité : noindex, robots.txt, canonical, sitemap ;
  - données structurées ;
  - H1 manquant, vide ou en double ; title ou meta absents ; images sans alt ;
  - quasi-doublons (texte, titres, metas), seuil de 75 % de texte commun ;
  - pages peu maillées, ancres génériques, profondeur au-delà de 4 clics [AUDIT][ONPAGE][CANNI][MAIL].
- Corrections rédigées pour title, meta et H1 quand ils manquent, à copier. Exemple : title de 54 caractères, meta de 150 caractères [ONPAGE].
- Pages explorées : 50 en version gratuite (200 pour un e-commerce), 125 par analyse pendant l'essai, tout le site avec l'abonnement [AUDIT][SEM].
- Robot : User-Agent `Mozilla/5.0 (compatible; Pushrank/1.0)`. Il respecte robots.txt, reste sur le site, applique un délai par hôte, ralentit après un 429 (Retry-After), plafonne pages et durée, et signe ses requêtes en Web Bot Auth (Ed25519, annuaire `https://api.pushrank.io/.well-known/http-message-signatures-directory`) [BOT].
- Extension Chrome « Audit SEO on-page » : score, title, description, indexabilité, canonical, robots.txt, structure H1 à H6, images sans alt, statut HTTP des liens, export CSV, trafic GSC de la page une fois connectée [CL-extension-chrome-audit-seo]. Avec un compte, un onglet e-commerce affiche des estimations « fournies par Trendtrack » et une tendance GSC sur 28 jours [B-AEO].

### 4.10 Règles fixes des outils gratuits (calculées dans le navigateur, pas d'IA) [OUTT][OUTM] + JS public
- **Title** :
  - longueur : au plus 70 caractères et 600 px (Arial 20 px) ;
  - mot-clé : en premier mot (« pass »), plus loin (« warn »), partiel (« warn »), absent (« fail ») ;
  - ouverture : pas de mot vide en tête ;
  - libellé de menu générique en tête (« accueil », « nos services », « boutique », « blog », « contact »…) : « fail » ;
  - bourrage : un mot de 4 lettres ou plus répété 3 fois : « fail » ;
  - marque : à la fin, après un séparateur (— | · : »).
- **Meta description** :
  - 120 à 155 caractères (140 à 155 pour un article), et au plus 920 px (Arial 14 px) ;
  - mot-clé présent ;
  - ouverture interdite : « bienvenue sur », « dans cet article », « sur cette page », « découvrez nos », « voici »… ;
  - appel à l'action détecté par une liste de verbes (commander, comparer, découvrir, essayer, trouver, vérifier…).
- Repères : une page du top 10 sous 2 % de CTR, retravailler le title ; une page en position 11 à 30, retravailler title et meta [OUTT][OUTM].

---

## 5. Visibilité IA, backlinks, maillage, Google Business Profile

### 5.1 Visibilité IA
- Pushrank pose à ChatGPT, Claude, Gemini et Perplexity les questions que se posent les clients, puis mesure la part des réponses qui citent la marque et le site, d'une semaine sur l'autre [ACC].
- Le glossaire décrit un relevé **mensuel** auprès de l'aperçu IA de Google, ChatGPT, Gemini, Perplexity et Claude, avec les pages citées [G-AIO]. [AGENT] dit « chaque mois » dans sa FAQ mais « chaque semaine » dans son encart. Les articles « top outils » ne citent que ChatGPT, Claude et Gemini [B-GEO][B-AEO]. Fréquence et moteurs ne concordent donc pas d'une page à l'autre.
- Données : prompts suivis, score, résultat par prompt et par moteur (cité, mentionné, rang, extrait), périodes de relevé, comparaison facultative avec les concurrents. Le texte intégral des réponses n'est jamais renvoyé [DOC].
- Gestion des prompts : ajout, retrait, reformulation. Un prompt reformulé repart sans historique ; les nouveaux sont mesurés au relevé suivant (scope `mcp:ai-visibility:write`) [DOC][OAUTH].
- Côté contenu : pages structurées en passages citables, llms.txt généré et maintenu, robots IA (GPTBot, PerplexityBot, ClaudeBot) laissés débloqués [ACC].
- Origine des prompts (générés ou saisis) et formule du score : inconnu.

### 5.2 Backlinks (achetés)
- Packs en option à partir de 140 € HT. L'équipe Pushrank construit la stratégie, les liens viennent d'un partenaire spécialisé [CHAT][SEM]. L'offre Scale inclut 10 backlinks par mois [PRIX].
- Conditions [BLCGV] :
  - packs fermés en achat unique, deux paliers (standard et premium) selon la notoriété du domaine, la thématique et la longueur de l'article ;
  - appel de stratégie d'environ 15 minutes (pages à renforcer, ancres) ;
  - Pushrank choisit les sites et commande pour le client ;
  - environ un lien par semaine ;
  - publication sous 15 jours ouvrés, remplacement si rien n'est publié à 60 jours ;
  - lien garanti en ligne 24 mois, remplacé s'il est retiré ;
  - pack valable 12 mois ;
  - exclusions : jeux d'argent, produits illicites, contenus adultes, contrefaçons ;
  - réservé aux professionnels.
- Backlink offert : réclamable quand les 5 étapes de prise en main sont faites, une page du site et son ancre, un par organisation. Pendant l'essai, il est seulement réservé, et commandé avec le premier mois payé [DOC].

### 5.3 Maillage interne
- Il concerne les articles rédigés par Pushrank. Jusqu'à 4 liens internes par article (nombre choisi par l'utilisateur), pris parmi les vraies pages repérées à l'analyse. Priorité aux pages business peu liées ; liens possibles vers les articles déjà publiés ; ancres descriptives [MAIL].
- Chaque sujet du plan vise une page business, et l'article y renvoie [MAIL].
- Les pages existantes ne sont jamais modifiées ; leur maillage est seulement mesuré et noté dans l'audit [MAIL].
- Un écran ou une fonction « Maillage » dédiée n'apparaît pas sur les pages publiques : inconnu au-delà de ce qui précède.

### 5.4 Google Business Profile
Aucune mention publique : inconnu.

### 5.5 Autres briques
- **Copilote** : chat dans le tableau de bord qui lit la GSC, compare deux périodes, consulte mots-clés et pages, cite ses sources et propose des boutons vers le bon écran. Conversations gardées par site. Chaque question consomme des crédits IA, une question sans réponse ne coûte rien [CL-copilote-seo]. Il distingue observations enregistrées, corrections déclarées et vérifications prévues [CL-copilote-demandes-langue-suivi].
- **Médailles** : paliers de clics sur 28 jours (de 100 à 10 000, dont 2 500), mot-clé entrant dans le top 10 ou le top 3 ou prenant la 1re place, meilleur mois. Partage LinkedIn/X et e-mail [CL-medailles-google-a-partager].
- **Prise en main** : 5 étapes suivies, avec un lien du tableau de bord par étape [DOC]. L'accueil MCP évoque aussi une « formation SEO intégrée » et le travail multi-sites en équipe [ACC].
- **MCP** :
  - 49 outils, dont 26 en écriture ;
  - tout paramètre non déclaré est refusé ;
  - écriture en deux temps (aperçu puis `confirmed=true`), `idempotencyKey`, contrôle de version (`expectedUpdatedAt` / `expectedRevision`) ;
  - OAuth 2.1 avec enregistrement dynamique, PKCE S256 ; jeton d'accès 1 h, rafraîchissement 30 jours ;
  - jeton manuel sans expiration, scopes de lecture par défaut ;
  - JSON-RPC 2.0, `mcp-session-id`, `mcp-protocol-version: 2025-06-18`. Sources : [MCP][DOC][OAUTH].

---

## 6. Limites, quotas et crédits

| Élément | Valeur publique | Source |
|---|---|---|
| Autopilote | 89 € HT/mois ; 178 € HT/trimestre ; 623 € HT/an via Stripe (environ 52 €/mois), 890 € HT/an via Shopify App Pricing | CGV, PRIX, LLMS |
| Growth / Scale | 599 € ou 499 € par mois / 1 199 € ou 999 € par mois, engagement de 3 ou 12 mois | CGV |
| Tarif de lancement conservé | 49 € HT/mois ou 470 € HT/an pour les abonnés d'avant le 05/10/2026 | CGV |
| Site supplémentaire | 49 € HT/mois | SEM |
| Essai | 7 jours, aucun débit avant le 7e jour ; 5 articles ; 125 pages par analyse ; 150 nouveaux mots-clés | ACC, SEM, AUDIT, KW |
| Articles | 30 par mois | PRIX, RED |
| Analyses complètes du site | 20 par mois | AUDIT, CHAT |
| Nouveaux mots-clés | 200 par site et par mois | KW, RANK |
| Utilisateurs | illimités, 1 site | PRIX |
| Liens internes | 4 par article au plus | MAIL |
| Ce qui consomme des crédits IA | génération d'article, réanalyse d'une page, chaque question au copilote, « Améliorer l'article existant » (4 crédits, rendus en cas d'échec ou d'absence de changement) | MCP, DOC, CL-copilote-seo, CL-mot-cle-deja-couvert |
| Ce qui ne consomme rien | couverture d'article ; ajout de mots-clés via MCP (abonnement actif) ; plan d'action quotidien, lecture GSC et actions SEO « ne se décomptent pas » | CL-couverture, DOC, CHAT |
| Solde de crédits par offre, coût d'une génération ou d'une réanalyse | inconnu (« soldes de crédits » exposés par `whoami`) | DOC |

Les articles de blog donnent « 74 € HT par mois en annuel » [B-GEO][B-AEO][B-AGENTS], ce qui contredit les 52 € des CGV.

---

## 7. Ce qui reste inconnu côté public

- Le détail Shopify : app personnalisée, portées, client id/secret, choix du blog, « Adresse du blog », création de l'article par l'API.
- Les longueurs chiffrées « courte » et « longue » (le 60 % et le 140 %).
- La grille du score qualité.
- L'usage de « People also ask ».
- Le fournisseur de volumes.
- La formule du prévisionnel.
- La fréquence exacte de la visibilité IA.
- Une éventuelle demande d'indexation : l'accès GSC est en lecture seule.
- Google Business Profile.
- Le barème de crédits.
