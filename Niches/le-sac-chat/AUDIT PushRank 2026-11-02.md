---
type: audit
niche: le-sac-chat
site: le-sac-chat.com
date: 2026-11-02
outil: "PushRank (app.pushrank.io), compte d'essai de Raji, fin d'essai le 2026-11-09"
perimetre: "tout ce que PushRank affiche sur le projet le-sac-chat.com, lu dans le Chrome de Raji ; 16 corrections IA générées ; visibilité IA détaillée par moteur ; test complet : 1 article, 3 questions au copilote, plan de sujets, PageSpeed, rétro-ingénierie du front et du back"
statut: "constat, aucune modification faite sur la boutique"
tags: [seo, audit, pushrank, visibilite-ia, meta]
---

# Ce que PushRank dit de le-sac-chat.com (2026-11-02)

Raji a demandé : « utilise PushRank pour mon site et prends un maximum d'infos ». Le projet existait déjà dans son compte d'essai, avec la Search Console branchée. Aucun CMS n'est connecté, donc PushRank ne peut rien publier ni modifier sur la boutique.

Données brutes : `_donnees-pushrank-2026-11-02/` (texte de chaque écran, les 16 corrections, les réponses des IA par moteur).

## En bref

1. **Les IA citent déjà le site.** Sur 10 questions d'acheteurs, le-sac-chat.com est cité dans 8 réponses sur 48. Il arrive premier parmi tous les domaines cités, devant animalis.com, zooplus.fr et cat-trotter.com. Claude et Perplexity le citent ; ChatGPT et Gemini presque jamais.
2. **La marque n'est presque jamais nommée** (1 réponse sur 48). C'est en partie un réglage : PushRank a noté le nom de la marque comme « le-sac-chat.com » au lieu de « Le Sac Chat ».
3. **18 actions SEO, surtout des titres et des metas.** Une seule est critique : `/collections/tous-nos-sacs` n'a pas de H1. PushRank propose un texte pour 16 d'entre elles ; 3 de ces textes contiennent une erreur à corriger avant usage.
4. **Plusieurs chiffres de PushRank sont faux ou vides** : 0 visite estimée pour le site, aucune donnée Search Console par page, mots-clés jamais enrichis. Ne pas s'y fier sans recouper avec la Search Console.

## Chiffres affichés (Search Console, 3 → 30 oct. 2026)

| Indicateur | Valeur | Écart vs 28 j précédents |
|---|---|---|
| Clics | 479 | +25 % |
| Impressions | 26 774 | +4 % |
| CTR | 1,8 % | +0,7 pt |
| Position moyenne | 9,1 | recul de 0,7 |
| Pages en top 3 / top 10 / top 20 | 11 / 188 / 239 | — |

PushRank liste 883 requêtes. Les 5 premières par clics : « le sac chat » (9 clics, position 1,5), « cabaia sac chat » (3 clics, 401 impressions, position 8,2), « sac chat » (3 clics, 274 impressions, position 13,1), « caisse transport chat action » (3), « cat trotter » (3).

Requêtes mises en avant sur le tableau de bord, toutes à 0 clic : « sac de transport chat » (position 50, +27 places), « promener son chat dans un sac » (38, +20), « caisse de transport chat xxl » (53, +17).

## Actions SEO (18 actives sur 146 pages analysées)

PushRank en suit 414 de plus, qu'il n'affiche pas : 336 actions de maillage interne (écran « bientôt disponible ») et 78 règles masquées.

| Page | Problème | Gravité | Proposition de PushRank |
|---|---|---|---|
| `/collections/tous-nos-sacs` | H1 manquant | Critique | « Tous nos sacs de transport pour chat » |
| `/collections/all` | Titre trop vague (« Produits - Le Sac Chat ») | Haute | « Sac de transport pour chat : 50 modèles à dos ou extensibles » **⚠ faux : la boutique a 77 fiches** |
| `/collections/all` | Meta identique à l'accueil | — | « Parcourez 50 sacs de transport pour chat : modèles à dos, extensibles, XXL ou cabine avion, pour chaton, chat adulte ou 2 chats. Livraison et retours gratuits. » **⚠ même erreur « 50 »** ; « retours gratuits » est vrai depuis le 2026-11-01 |
| `/blogs/actualites` | Titre trop vague (« Actualités - Le Sac Chat ») | Haute | « Actualités chat : conseils santé, soins et transport » **⚠ le blog ne parle que de transport** ; la marche à suivre donnée (Produits → Collections) est fausse pour un blog |
| `/collections/par-capacite` | CLS 0,348 sur ordinateur (cible 0,1), mesure Lighthouse | Haute | aucune, intervention technique |
| `/` | Meta identique à `/collections/all` | — | « Sac de transport pour chat, du chaton au Maine Coon de 10 kg. Découvrez nos modèles extensibles, sacs à dos et cabine avion avec fond rigide et mesh respirant. » |
| `/` | JavaScript inutilisé (75 à 86 Kio selon la page) | Moyenne | aucune, intervention technique |
| `/collections/caisse-de-transport-pour-chat` | Titre long (facultatif) | Basse | « Caisse de transport pour chat : légère, semi-rigide et ventilée » |
| `/collections/caisse-de-transport-pour-chat` | Meta de 182 caractères, sans accents | Basse | « Nos caisses de transport pour chat semi-rigides sont ventilées à 360°, avec un fond imperméable. Adaptées aux chats de 1 à 10 kg. Livraison gratuite. » |
| `/collections/sac-de-transport-avion-pour-chat` | Titre long (facultatif) | Basse | « Sac de transport avion pour chat : dimensions cabine et conseils » |
| `/collections/sac-transport-chat-extensible` | Titre long (facultatif) | Basse | « Sac de transport extensible pour chat : compact et spacieux » |
| `/collections/sac-de-transport-pour-chat-10-kg` | Titre long (facultatif) | Basse | « Sac de transport pour chat 10 kg : grande race et gros gabarit » |
| `/collections/sac-de-transport-pour-2-chats` | Titre long (facultatif) | Basse | « Sac de transport pour 2 chats : double compartiment sécurisé » |
| `/products/sac-de-transport-ventile-pour-chat-7kg` | Longueur de meta (facultatif) | Basse | « Sac de transport ventilé pour chat de 7 kg avec extension de 80 cm, laisse de sécurité et bandoulière rembourrée. Profitez de la livraison gratuite en France. » |
| `/products/sac-a-dos-compact-robuste-pour-chat` | Longueur de meta (facultatif) | Basse | « Sac à dos robuste pour chat offrant une base rigide stable, un filet ultra-respirant et des zips de sécurité. Idéal pour le vétérinaire. Livraison gratuite. » |
| `/products/sac-bandouliere-mains-libres-pour-chat-bleu` | Longueur de meta (facultatif) | Basse | « Sortez les mains libres grâce à ce sac bandoulière pour chat en toile douce. Sécurisé et réglable, il accueille confortablement les félins de 2 à 5 kg. » |
| `/pages/notre-histoire` | Longueur de meta (facultatif) | Basse | « Découvrez l'histoire de le-sac-chat.com et notre mission : … » **⚠ le nom de marque est écrit comme le domaine** |

Avant de reprendre un texte de ce tableau, vérifier chaque chiffre et chaque promesse sur la fiche (gate HALAL : description vraie) : extension de 80 cm, 2 à 5 kg, 360°, 1 à 10 kg.

## Visibilité dans les IA (relevé du 2026-11-02, 10 questions)

| Moteur | Réponses qui citent le site | Réponses qui nomment la marque |
|---|---|---|
| Claude | 4 / 10 | 0 |
| Perplexity | 3 / 10 | 0 |
| Aperçu IA Google | 1 / 8 | 0 |
| ChatGPT | 0 / 10 | 1 |
| Gemini | 0 / 10 (répond sans citer de source) | 0 |

Questions où le site est cité : chat qui panique dans la caisse, sac à dos aéré ou robuste, sac extensible pendant le trajet, sac imperméable pour chaton, sac extensible pour 7 kg, trajets longs en voiture.

Questions où le site est absent de toutes les réponses :
- ouverture par le dessus ou sur le côté ;
- chat de grande taille ;
- chaton aux premières visites ;
- sac cabine pour l'avion.

Pages du site citées : 3 articles de blog (chat terrorisé par la caisse, long trajet en voiture, sac sous la pluie), la collection extensible (2 fois), la collection « Par capacité » (1 fois) et l'accueil (2 fois).

Domaines cités par les IA sur ces 10 questions (nombre de réponses) : le-sac-chat.com 8, animalis.com 5, facebook.com 5, griffedamour.com 4, lefelin.com 4, zooplus.fr 4, amazon.fr 4, lipault.fr 4, cat-trotter.com 3, lacompagniedesanimaux.com 3, belcat.be 3, reddit.com 3, lesescapadesdor.fr 3, oscaretplume.com 3. Liste complète : `_donnees-pushrank-2026-11-02/visibilite-ia/ia-par-moteur.json`.

## Ce que PushRank sait de la boutique

- **Profil** : e-commerce, marché France, objectif « augmenter le trafic organique », langue français.
- **Audience** (saisie à l'onboarding) : propriétaires de chats de 25 à 55 ans, vétérinaire, train, avion en cabine, déménagement. Beaucoup ont un gros chat (6 kg et plus) ou un chaton. Ils veulent un sac grand, aéré, ouvert par le dessus, porté à l'épaule ou sur le dos.
- **Nom de marque** : « le-sac-chat.com ». À corriger en « Le Sac Chat » : la détection des mentions et les textes générés en dépendent.
- **Concurrent déclaré** : cat-trotter.com seulement. Son benchmark classe cat-trotter.com (1 338 visites estimées par mois), sacpourchat.com (70) et le-sac-chat.com (0). Le 0 est faux : la Search Console donne 479 clics sur 28 jours.
- **Mots-clés suivis** : 10, tous « en attente d'enrichissement », sans volume ni position. L'analyse relancée le 2026-11-02 tournait encore à la fin de la session.

## Limites de la première lecture

- La stratégie à 30 jours ne se débloque qu'après la connexion du CMS Shopify. Je ne l'ai pas branché : ça donne à PushRank un accès en écriture à la boutique.
- Le « rapport mensuel » de l'app est un exemple fictif (« Maison Ondine ») : il n'apprend rien sur le site.

## Test complet (même jour, avec l'accord de Raji)

Données : `_donnees-pushrank-2026-11-02/test-complet/`.

### Un article généré : « Sac de transport chat XXL : comment choisir le bon modèle »

- **Durée et étapes**, relevées sur `/api/workflows/<id>/status` : lecture de la SERP Google (0,0006 $, `article-serp-v1`), rédaction à 22 s, image à 88 s, fin à 110 s. Les états (`STARTED`, `RETRY`, `SUCCESS`) et le nom de machine `worker-standby@…` suggèrent une file Celery.
- **Résultat** : 2 581 mots, 5 H2, 21 H3, une FAQ, des schémas `Article`, `FAQPage` et `HowTo`. Note SEO 90, note qualité 85, validé du premier coup.
- **Liens internes** : 3 liens vers de vraies fiches XXL de la boutique (solide, voyage zippé, résistant).
- **Ce que le contrôle qualité a relevé lui-même** : la SERP est dominée par des pages produit (règle `KW-006` : « créer le type de page que Google récompense »), l'article est trop long, il a trop de H3, et la FAQ n'est pas comptée. PushRank a écrit l'article quand même.
- **Image** : une illustration plate de deux caisses rigides en plastique, pas un sac. Le texte alternatif parle pourtant de « sac ». C'est loin des photos réalistes qu'on exige.
- **Faits** : aucun chiffre ni avis inventé repéré.
- **Statut** : brouillon, rien n'est publié (aucun CMS connecté).

### Copilote (3 questions offertes, toutes utilisées)

- **Page d'accueil** : 65 → 28 clics et 2 441 → 999 impressions entre les 28 jours avant le 2 octobre et les 28 jours avant le 30 octobre. Position 8 → 9,5. Le taux de clic tient : la page perd de l'**affichage**, pas de l'attrait.
- **Guide avion** (`/blogs/actualites/sac-de-transport-avion-pour-chat-guide`) : 46 → 21 clics. Il ne reçoit que 2 liens internes.
- **Meta de l'accueil** : il signale que « homologués avion » n'est pas documenté. C'est à vérifier (gate HALAL : description vraie).
- **Ses outils, nommés par lui-même** : `read_article`, `read_page`, `search_console_query`, `search_console_period`, `search_console_page_period`, `keyword_detail`, `find_site_pages`, `multi_tool_use.parallel`. Ce dernier nom est propre à l'appel d'outils d'OpenAI : le copilote tourne probablement sur un modèle GPT, alors que le site annonce Claude pour la rédaction. Il n'a accès ni à la boutique, ni aux ventes, ni à la ventilation des requêtes par page.
- **Coût** : 2 crédits par question après les 3 offertes.

### Plan de sujets de novembre (« Générer le plan », longue traîne)

9 sujets proposés, avec plusieurs défauts :
- « Actualités » à 9 140 000 recherches et une difficulté de 100 : il a pris le nom du blog pour un mot-clé.
- « Sac de transport pour 2 chats » et « … pour deux chats » en doublon.
- Toutes les difficultés à 0 sauf deux.
- « sac transport chaton » à 6 600 recherches par mois, contre 880 dans SEMrush.
- Plusieurs sujets (caisse, sac à dos, chaton) sont des requêtes commerciales qu'on vise avec des collections. Des guides de blog dessus feraient de la cannibalisation.

### Mots-clés

L'analyse relancée est passée de 10 à 25 mots-clés suivis, tous encore « en attente d'enrichissement » : sans volume ni position dans l'app.

### PageSpeed (test mobile relancé dans PushRank)

| Page | Score | LCP (labo) | CLS (labo) |
|---|---|---|---|
| `/` | 80 | 4,8 s | 0,035 |
| `/collections/par-taille` | 56 | 5,18 s | 0,691 |
| `/collections/par-capacite` | 50 | 9,38 s | 0,676 |
| `/collections/sac-de-transport-pour-chat-xxl` | 66 | 9,53 s | 0 |

Le même conseil (« réduire le LCP ») est affiché trois fois.

### Rétro-ingénierie

- **Backend** : API FastAPI « SEO SaaS API » sur `api.pushrank.io`, doc OpenAPI publique (`pushrank-openapi.json`). Ses 32 routes sont protégées par un jeton interne. Le front Next.js détient la base (Prisma) ; le back fait tourner les tâches. SERP et volumes viennent de DataForSEO, les images sont stockées sur Backblaze.
- **Front** : 125 server actions et 23 routes `/api` relevées dans le code du tableau de bord (`surface-front.txt`). L'analyse REA n'a lu que 49 fichiers sur 77 avant d'atteindre sa limite de temps, et le relevé complet vient d'une recherche textuelle.
- **MCP** : `ai.pushrank.io/mcp`, en OAuth ou par jeton manuel, avec 11 droits.
- **Réglages en préparation** : 37 dans le code public (`pushrank-feature-flags.txt`), dont une app Shopify publique, des crédits et le maillage interne.

### Ce qui n'a pas été fait

Le filtre de sécurité de Claude Code a refusé deux actions, même avec l'accord de Raji :
- **le jeton MCP manuel**, motif « création d'un accès » : la liste des outils du serveur MCP n'est donc pas relevée ;
- **l'ouverture de la connexion Shopify** : la stratégie à 30 jours reste donc bloquée.

Pour les débloquer, Raji peut créer le jeton ou connecter Shopify lui-même, ou ajouter une règle de permission.

**Quotas après le test** : articles 1/5, questions offertes du copilote 0/3, crédits IA 10, fin d'essai le 2026-11-09.
