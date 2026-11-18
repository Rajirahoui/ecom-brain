---
type: methode
title: Mots-clés SEO & GEO — de la voix du client à la carte de pages
cerveau: INTENTION
updated: 2026-08-27
tags: [seo, mots-cles, intention-recherche, cannibalisation]
---

# 🗝️ Mots-clés SEO & GEO — méthode complète

> [!abstract] Mission
> Transformer le vocabulaire réel du client en une **carte de pages** : quel mot-clé, sur quelle URL, pour quelle intention, avec quelle priorité. Un mot-clé sans page cible est une note ; une page sans mot-clé principal est un orphelin.
>
> **Entrées** — champs `vocabulaire`, `douleurs`, `objections` et `seo` du BRIEF NICHE (produits par le cerveau CRÉATION & CONVERSION, fichier `persona.md`) · catalogue et fiches fournisseur · relevés de veille antérieurs.
> **Sortie** — `Niches/<niche>/SEO — Carte mots-clés.md` : le tableau de mapping du §7, daté, plus le schéma de silo. C'est ce document qui décide du nombre de pages à construire.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

---

## 1. D'où partent les seeds

Un outil de mots-clés ne produit que des variantes de ce qu'on lui donne. Il n'invente jamais le vocabulaire du client. **On part donc du client, l'outil vient en second.**

| Source de seed | Où la chercher | Ce qu'on en tire |
|---|---|---|
| Champ `vocabulaire` du BRIEF | `Niches/<niche>/BRIEF NICHE.md` | les mots exacts employés par la cible — nom du produit tel qu'elle le dit, pas tel que le fournisseur l'écrit |
| Objections du BRIEF | même fichier | requêtes de réassurance : « … lavable ? », « … abîme-t-il … ? », « … compatible avec … ? » |
| Douleurs / cas d'usage du BRIEF | même fichier | requêtes de situation : « … pour <cas d'usage> », « … quand <contrainte> » |
| Verbatims bruts du mining persona | avis concurrents, forums FR, commentaires vidéo, questions SAV | formulations spontanées, fautes d'orthographe fréquentes incluses |
| Google Suggest / recherches associées / PAA | `mcp__ubersuggest__google_suggestions`, observation directe de la SERP | expansions **réelles**, déjà tapées par des gens |
| Fiches fournisseur / catalogue | dossier niche | noms techniques, matières, dimensions, compatibilités → requêtes de compatibilité et de spec |
| Search Console, une fois le store indexé | interface Google | la source la plus fiable — mais tardive : elle ne sert qu'à partir de l'étape 10 |

**Normalisation FR avant de mesurer quoi que ce soit :** singulier/pluriel, accents, genre, tirets, anglicismes réellement employés en français. Ajouter systématiquement les modificateurs français de comparaison et de prix — `avis`, `test`, `comparatif`, `quel … choisir`, `pas cher`, `prix` — qui portent une intention très différente du mot nu.

## 2. Classement par intention → page cible

L'intention n'est pas une intuition : **c'est la SERP qui tranche.** Si les dix premiers résultats d'une requête sont des guides, cette requête est informationnelle, même si le mot « acheter » figure dedans. Vérifier avant de mapper.

| Intention | Signaux dans la requête | Page cible | Format attendu | Rôle business |
|---|---|---|---|---|
| **Informationnelle** | comment, pourquoi, quel, guide, entretien, différence entre, erreur | Guide / article | question en H2, réponse directe, schéma, lien descendant vers la collection | entrée de tunnel, autorité, matière à citation IA |
| **Commerciale** (investigation) | meilleur, comparatif, avis, test, alternative à, « X ou Y » | Page comparative ou collection éditorialisée | tableau de critères objectifs, « pour qui », prix TTC visibles | présélection, pré-vente |
| **Transactionnelle** | acheter, prix, livraison, + modèle précis, + taille/couleur/matière | Page produit ou collection filtrée | offre, prix TTC, disponibilité réelle, délai réel, CTA | vente |
| **Navigationnelle** | nom de marque (la nôtre ou celle d'un concurrent) | Accueil / page marque / page « alternative à X » | identité, réassurance, comparaison honnête | défense de marque, capture de trafic concurrent |

> [!warning] Page « alternative à <concurrent> »
> Licite, mais encadrée : en France la publicité comparative doit être **objective, vérifiable, portant sur des caractéristiques essentielles, non trompeuse et sans dénigrement**. Vérifier le texte en vigueur avant publication. Un tableau où le concurrent perd sur des critères qu'on n'a pas mesurés est une allégation fausse — interdit.

> [!check] Décision du 2026-08-15 — l'intention se lit en dix secondes sur la composition de la page, et elle porte aussi sur le produit
> « C'est la SERP qui tranche » gagne un test applicable, pour cesser d'être un principe qu'on cite sans l'exécuter. **Une page de résultats sans blog ni site d'affiliation, tenue par des marchands, signe le transactionnel** — c'est le seul examen exigé avant de mapper une requête, et il se fait avant tout outil. Deux règles s'y ajoutent, toutes deux appliquées à partir de maintenant. Au **filtrage de masse**, seules les intentions commerciale et transactionnelle sont retenues : une niche transactionnelle traîne presque toujours son informationnel derrière elle et il se récupère plus tard par les questions du § 3, alors que l'inverse ne se produit pas — un gisement informationnel ne devient jamais transactionnel parce qu'on l'a listé. Et l'intention **porte sur le produit autant que sur les mots** : si les résultats sont tenus par un modèle ou un format précis, en proposer un autre ne convertira pas, même en première position. Conséquence sur le livrable : le tableau de mapping du § 7 note désormais le **produit attendu** par la page de résultats, pas seulement son intention — deux requêtes de même intention et de produit attendu différent ne visent pas la même page. Sources et divergences : `wiki/concepts/Intention de recherche`, `wiki/concepts/SERP`.

**Règle de mapping :** une intention mal servie ne se rattrape pas au copywriting. Envoyer une requête informationnelle sur une page produit produit du rebond et zéro vente ; envoyer une requête transactionnelle sur un guide fait perdre la vente au profit du site suivant.

## 3. Longue traîne issue des questions clients

La traîne n'est pas une liste de variantes générées : c'est l'ensemble des **questions réellement posées**.

Sources, par ordre de qualité :

1. Objections listées dans le BRIEF — chacune est déjà une requête reformulée.
2. Questions reçues au SAV et en commentaires (dès qu'il y en a).
3. « Autres questions posées » de la SERP FR sur les requêtes cœur.
4. Fils de discussion FR où la question revient plusieurs fois.

Patrons de traîne à décliner systématiquement en français :

| Patron | Exemple de forme | Intention | Traitement |
|---|---|---|---|
| `est-ce que <produit> <contrainte>` | « … résiste à … ? » | informationnelle | section H2 d'un guide ou entrée FAQ |
| `comment <action> <produit>` | « comment nettoyer … » | informationnelle | guide dédié si sujet large |
| `quelle taille / quel modèle de <produit> pour <cas>` | « quelle taille pour … » | commerciale | guide d'achat + lien collection |
| `<produit> compatible <référence>` | « … compatible avec … » | transactionnelle | page produit ou page de compatibilité listant les références réelles |
| `<produit> <attribut>` | « … <matière> <couleur> » | transactionnelle | collection filtrée si elle a un contenu propre |
| `<produit> avis / test` | — | commerciale | comparatif honnête — **jamais** une page d'avis fabriqués |

**Règle de séparation section vs page :** une question devient une **page** si elle a un volume propre **et** une intention distincte de la page mère. Sinon elle reste une **section** (H2 + FAQ) de la page existante. Éclater une page en dix pages faibles dilue les signaux et fabrique de la cannibalisation.

## 4. Volume vs difficulté — arbitrage pour un site neuf

Un domaine neuf n'a pas d'autorité. Le seul terrain gagnable est celui où **la meilleure réponse réelle** l'emporte sur la notoriété.

| Critère | Ce qu'on regarde concrètement | Poids pour un site neuf |
|---|---|---|
| **Faisabilité SERP** | qui occupe le top 10, **en distinguant marketplace et gros média**, et combien de boutiques comparables sont présentes | déterminant — mais la lecture n'est plus la même selon l'occupant (décision ci-dessous) |
| **Proximité de l'achat** | l'intention mène-t-elle à une page qui vend ? | fort |
| **Spécificité** | la requête décrit-elle un besoin précis ? | fort — la traîne se gagne, la tête s'achète |
| **Volume** | ordre de grandeur mensuel FR, **relevé dans l'outil et daté** — jamais un chiffre récité de mémoire. Volume **qualifié**, pas brut : une requête très recherchée peut être purement informationnelle, et le volume est une photographie qui se revérifie à chaque ouverture de niche | faible les premiers mois |
| **Indice de difficulté** | un tri, pas un verdict : il ramène une liste de milliers de requêtes à la centaine qu'on ira ouvrir à la main. Propriétaire, donc cité avec le nom de l'outil ou pas cité. Les bandes chiffrées sont arbitrées dans la grille de validation de niche (`04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 3, critère G3) et ne se rejouent pas ici | fort pour ordonner la file, nul pour trancher |
| **Features SERP occupées** | AI Overview, Shopping, extrait optimisé, pack images : combien de clics restent réellement ? | moyen à fort |
| **Coût de production** | une page suffit, ou il faut une série cohérente ? | moyen |

> [!check] Décision du 2026-08-15 — une marketplace en tête est une place à prendre, un gros média est un terrain fermé, et une page déserte est un mauvais signe
> Le cerveau écartait la requête dans les deux cas. Il se trompait dans l'un des deux, et l'erreur était chère parce qu'elle se commettait à l'étape 2, avant qu'une seule page soit écrite, donc sans jamais se découvrir. **Marketplace en tête** : aucun site spécialisé n'occupe la place, la requête reste candidate et se traite normalement dans l'escalier ci-dessous — on ne se compare pas à la marketplace, on prend la place qu'elle n'a pas fermée. **Gros média installé en tête** : terrain fermé, la requête part au payant ou au report, comme aujourd'hui. Ce qui reste vrai dans les deux cas et n'est pas assoupli : on ne vise pas la tête de marché avec un domaine neuf, et l'anti-pattern 8 tient. **Condition ajoutée à cette lecture, et elle est la moitié de la décision** : une page de résultats vide de tout concurrent réel n'est pas un feu vert, c'est un **signal négatif** — on veut toujours un peu de concurrence, parce que personne d'installé sur une requête veut le plus souvent dire que personne n'y gagne d'argent. **Aucun seuil n'est arbitré** : ni le nombre de boutiques comparables qui rend une page saine, ni le nombre au-delà duquel elle est saturée. Tant que Raji ne l'a pas posé, la fiche écrit le compte relevé et la conclusion en toutes lettres, et un « zéro concurrent spécialisé » se motive explicitement avant d'être retenu. Sources et divergences : `wiki/concepts/SERP`, `wiki/concepts/Backlink`.
>
> Corollaire de lecture, à appliquer au même relevé : un **site d'affiliation** présent dans les premiers résultats ne se compte pas comme un concurrent. Il ne vend pas, il envoie chez ceux qui vendent — c'est une cible de citation possible, traitée dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite|Netlinking & autorité]] § 3, et sa présence ne condamne pas la requête.

**Escalier de conquête** — dans cet ordre, jamais l'inverse :

```
1. Traîne          guides + pages produit précises        gagnable en semaines
2. Milieu          collections filles (attribut, usage)   gagnable en mois, une fois la traîne indexée
3. Tête            collection pilier, terme générique     objectif de fond, soutenu par le silo entier
```

La tête de marché ne se vise pas en direct au lancement. Si elle est stratégique tout de suite, elle relève du payant à l'intention — voir [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google|Structures de campagnes Google]].

> [!note] Chiffres et dates
> Tout volume ou indice de difficulté repris d'un outil est un **repère estimé**, noté avec sa source et sa date de relevé. Il sert à comparer des requêtes entre elles, jamais à annoncer une prévision de trafic.

> [!check] Décision du 2026-08-15 — chaque marche de l'escalier déclare le type de page qu'elle produit, et ses bornes sont des valeurs de passage
> Les trois marches cessent d'être qualitatives : une requête candidate se range désormais à sa longueur, et ce rangement décide du **type de page** qu'on lui ouvrira — c'est le seul usage qu'on en fait. Requête courte, d'un ou deux mots : aucune page ne s'ouvre pour elle sur un domaine neuf, elle reste au tableau en objectif de fond. Requête de deux ou trois mots : la page est une **collection**, et c'est le compte de ces lignes-là qui dimensionne le silo. Requête de quatre mots et plus : la page est une **fiche produit**, et c'est cette marche qui porte le rendement — plus la requête est circonstanciée, plus celui qui la tape est près de payer, ce qui compense un volume faible. **Toutes les bornes chiffrées qui accompagnent ce rangement sont des valeurs de passage** : les fourchettes de volume par marche comme l'horizon de plusieurs mois avant d'espérer la première position sur une collection disputée. Le corpus les donne comme repères d'un opérateur qui vend une formation, sans mesure publiée ; le vault les applique faute de mieux, les écrit dans le dossier de niche avec cette mention, et les remplace par les siennes dès qu'une niche aura tourné. Ce qui n'est **pas** une valeur de passage et vaut sans nombre : l'ordre des marches, et le fait que la durée retenue pour la marche du milieu doit figurer au plan de trésorerie plutôt qu'une estimation optimiste. Contrôle de comptage à passer sur tout relevé concurrentiel : un site positionné sur des milliers de requêtes n'a pas des milliers de pages, une seule page en captant beaucoup. Un tableau de mapping se dimensionne en pages, jamais en requêtes relevées. Les seuils de volume par nœud de silo sont posés ailleurs et consommés ici, cf. § 6. Sources et divergences : `wiki/concepts/Longue traîne`, `wiki/concepts/Mot-clé de collection`.

## 5. Cannibalisation collection ↔ produit

Le problème structurel de tout e-commerce : la collection « <produit> <attribut> » et la fiche produit « <produit> <attribut> » visent le même terme. Le moteur choisit lui-même, alterne, et les deux pages restent moyennes.

**Diagnostic :**

| Symptôme observé | Lecture |
|---|---|
| Deux de nos URLs alternent sur la même requête d'un relevé à l'autre | cannibalisation active |
| La fiche produit ranke sur le terme générique, la collection sur rien | mapping inversé |
| Deux pages avec des titles quasi identiques | cause directe |
| Search Console : deux URLs, mêmes requêtes, CTR faible sur les deux | confirmation par la donnée |
| Une page perd des positions au moment exact où une autre est publiée | la nouvelle page cannibalise l'ancienne |

> [!check] Correction du 2026-08-27 — le critère de cannibalisation est l'INTENTION, pas le mot-clé commun
> Ce § traitait la cannibalisation comme « deux pages, un même mot-clé ». C'est incomplet **dans les deux sens**, et l'erreur se paie à la construction du tableau de mapping. **Deux mots-clés différents cannibalisent** dès lors qu'ils portent la même intention — « cage de transport pour chien » et « caisse de transport pour chien » sont deux vocabulaires pour le même achat, et aucun contrôle de graphie ne les rapproche. **Deux pages sur le même sujet ne cannibalisent pas** si leurs intentions diffèrent réellement : une collection « cookie pépites chocolat » et un comparatif « meilleurs cookies pépites chocolat » ont chacune leur place. La règle exacte : **le problème vient du rôle trop proche des pages, jamais du mot-clé partagé.** Conséquence sur les trois contrôles du 15/08 : ils restent valides mais ne suffisent pas — la normalisation des libellés attrape les graphies, elle n'attrape pas deux vocabulaires distincts d'une même intention. Le contrôle par relevé (`1or2pages.com`) reste le seul qui les voie. Le motif mécanique, lui, est simple : **Google ne place qu'une seule URL d'un même site sur un mot-clé** — la conséquence n'est donc pas de perdre une place parmi plusieurs, c'est que **la bonne page n'est pas devant**. Sources et divergences : `wiki/concepts/Cannibalisation`.

**Arbitrage — qui gagne quel type de requête :**

| Type de requête | Page qui gagne | Ce que l'autre page doit faire |
|---|---|---|
| Générique de catégorie, souvent au pluriel | collection (pilier ou fille) | ne pas porter ce terme en title ni en H1 |
| Requête avec attribut (couleur, taille, matière, usage) | collection filtrée **si** elle a un contenu propre ; sinon collection mère | la fiche produit ne cible pas l'attribut seul |
| Modèle précis, référence, nom propre du produit | page produit | la collection ne cible aucun modèle nommément |
| Question, entretien, comparaison | guide | lier vers la collection, jamais recopier son texte |
| Nom de marque | accueil | aucune autre page ne cible la marque seule |

> [!check] Décision du 2026-08-15 — trois contrôles s'exécutent sur le tableau de mapping avant qu'une seule page soit écrite
> Le § 5 savait constater la cannibalisation et pas l'empêcher : tous ses symptômes n'apparaissent qu'une fois les pages en ligne, c'est-à-dire au moment où la corriger coûte des redirections. Trois contrôles la préviennent, tous exécutables sur le seul tableau du § 7, tous à passer avant la remise du blueprint. **Un — normaliser les libellés, puis compter les lignes restantes.** Chaque requête candidate s'écrit une seconde fois sous forme dépouillée : accents retirés, pluriels ramenés au singulier, graphies concurrentes ramenées à la plus tapée. Deux lignes qui se confondent après ce passage n'ouvrent qu'une URL — la forme la plus recherchée devient le mot-clé principal, l'autre descend en colonne « secondaires » de la même ligne. Le vault refuse d'ouvrir une seconde page sur une différence de graphie, et une page déjà ouverte dans ce cas est à fusionner, pas à surveiller. **Deux — retirer d'office ce que le domaine consomme.** Le terme porté par le nom de domaine sort de la liste des candidats à une collection avant la notation, parce que l'accueil le sert déjà. Aucune colonne du § 7 ne peut détecter ce cas — le tableau ne connaît pas le domaine — donc le retrait se fait à la main, une fois, à l'ouverture de la niche, et s'inscrit en ligne « écartée » avec sa raison pour que la passe suivante ne le repropose pas. **Trois — trancher un doute par relevé, jamais à l'estime.** Deux requêtes voisines dont on ne sait pas si elles méritent une ou deux pages se départagent en ouvrant leurs deux pages de résultats et en relevant combien de domaines leur sont communs. Le relevé s'écrit, le verdict suit : recouvrement fort, une seule URL, la seconde requête passe en secondaire. **Arbitrage du 2026-08-27 — l'outil rend le verdict, pas un seuil maison** : le relevé s'outille avec `1or2pages.com` (deux SERP comparées, domaines communs comptés) et **on suit le verdict affiché par l'outil**. Le corpus porte deux seuils qui coexistent (6 résultats communs sur 10 dans la piste Ads, ~8/10 dans le module SEO ON-SITE) — aucun n'est promu : les deux leçons s'en remettent elles-mêmes à l'outil, le vault fait pareil et note le comptage dans la fiche. « Ça me paraît assez différent » n'est pas un critère, et ce contrôle existe précisément pour le remplacer. Ce que les trois contrôles ne changent pas : une requête écartée comme page reste au tableau en secondaire avec l'URL qui la porte, et une fusion se fait toujours par redirection permanente — jamais en réécrivant une URL déjà servie, qui produirait une page morte. Sources et divergences : `wiki/concepts/Cannibalisation`, `wiki/concepts/Exact match domain`.

**Mesures préventives, appliquées au build :**

- **Un mot-clé principal = une seule URL.** Le tableau de mapping (§7) fait loi : deux lignes avec le même mot-clé principal, c'est qu'une des deux est fausse.
- Titles délibérément différenciés : la collection porte le générique, le produit porte le modèle + son attribut distinctif.
- Les variantes Shopify (taille, couleur) restent des **variantes**, pas des URLs indexées séparément ; les URLs `?variant=` pointent en canonique vers le produit.
- Les URLs de filtre et de tri (`?sort_by=`, filtres de tags) ne sont pas indexables tant qu'elles n'ont pas de contenu propre rédigé.
- ⚠️ **Exploration et indexation ne sont pas la même chose.** Une page interdite au crawl dans le `robots.txt` **peut quand même être indexée** si un lien pointe vers elle. Pour la garder hors de l'index, les trois conditions se cumulent : `noindex` **et** aucun lien entrant **et** interdiction d'exploration. Le `robots.txt` sert d'abord à **rentabiliser le budget de crawl** — le temps que le robot ne passe pas sur les filtres, le panier et la recherche interne, il le passe sur les pages utiles. Ne jamais y lister un fichier sensible : il est public, et l'y écrire revient à le signaler.
- Un guide lie **vers** la collection ; il ne duplique jamais son texte d'introduction.
- Cannibalisation constatée → **fusionner** (redirection 301 vers la page qui reste) **ou différencier** (réécrire l'intention et le title de l'une). Ne jamais laisser les deux en l'état.

## 5 bis. Où placer le mot-clé — la hiérarchie des zones

> [!check] Décision du 2026-08-27 — il n'existe aucune case « mot-clé visé »
> Ce cerveau disait quel mot-clé viser sur quelle page, jamais **où l'écrire**. La `meta keywords` a été retirée par Google pour cause d'abus ; ce qui la remplace est un **ensemble de zones de poids décroissant**, et c'est le seul signal qu'on émet.

| Zone | Poids | Règle |
|---|---|---|
| **Balise title** | le plus fort | mot-clé principal **en début** · jamais remplacé par une variante — « souvent on perd des positions juste parce que le mot-clé visé n'était pas dans le title » |
| **H1** | fort | **délibérément différent du title**, pour élargir la couverture sémantique, tout en restant cohérent avec lui · une variante naturelle y est tolérée |
| **Début d'introduction** | moyen | le mot-clé apparaît tôt, et l'intro **ne dérive pas** sur un autre sujet |
| **Corps du texte** | faible mais réel | synonymes et variantes naturelles fonctionnent ; les composants du mot-clé peuvent être dispersés |

**Aucune densité n'est imposée** — pas de règle « x fois par 500 mots », et c'est une position tenue, pas un oubli. Chaque occurrence doit avoir une utilité de lecture. C'est la **troisième source indépendante** sur ce point, après la primaire Google du 24/08 et l'anti-pattern 1 de ce fichier.

**Title et meta description ne jouent pas le même rôle**, et le confondre coûte cher :

- la **balise title est un critère de positionnement direct** — bien la faire fait gagner des positions, la dégrader en fait perdre ;
- la **meta description n'influence pas le classement**, seulement le clic ;
- **longueur : 50-60 caractères en ordre de grandeur, mais Google tronque en PIXELS** — « la lettre M, c'est quasiment deux lettres B » ;
- ⭐ **signal de diagnostic** : si Google réécrit vos titles de façon récurrente, c'est qu'ils sont mal écrits — il reprend alors le H1 ou un extrait du texte.

Sources et divergences : `wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page`.

## 6. Structure de silo

```
Collection PILIER  (tête de marché, intention commerciale)
├── Collection fille A  (attribut : matière, couleur, format)
│   └── Produits  (modèle précis, intention transactionnelle)
├── Collection fille B  (usage : « pour <cas d'usage> »)
│   └── Produits
└── Guides  (intention informationnelle)
    └── liens descendants → collection pilier + produits cités nommément
```

**Combien de nœuds ce silo compte-t-il ?** Le seuil de volume à partir duquel un nœud mérite sa page de collection est arbitré dans la grille de validation de niche (`04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 3, critère G5) et ne se rejoue pas ici. Là-bas il dit si la niche est constructible ; **ici il dit combien de pages le blueprint doit prévoir** — c'est le même nombre, lu à deux moments différents. Deux conséquences d'application, à tenir dans ce fichier : le volume qui pèse un nœud est le volume **net de marques et de termes parasites**, sensiblement plus bas que l'affichage brut, faute de quoi le silo est dimensionné sur un chiffre faux ; et le mot-clé principal de la niche ne devient jamais une collection (§ 5).

Règles de maillage :

| Règle | Application |
|---|---|
| Chaque produit remonte à sa collection mère | fil d'ariane + lien texte dans la description |
| Chaque collection descend vers ses produits et vers 2-3 guides | bloc de liens éditorialisé, pas une grille nue |
| Chaque guide descend vers la collection et les produits qu'il cite | ancre descriptive (« housse en <matière> ») — jamais « cliquez ici » |
| Profondeur ≤ 3 clics depuis l'accueil pour toute page utile | vérifier après le build, pas avant |
| Pas de lien croisé sauvage entre silos | un lien inter-silo doit correspondre à un parcours réel de visiteur |
| Le fil d'ariane reflète l'URL | sinon le balisage `BreadcrumbList` devient faux |

Un silo propre sert deux choses à la fois : il concentre les signaux pour le SEO, et il donne aux moteurs génératifs un chemin lisible entre la question et la page qui y répond — voir [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Optimisations_GEO|Optimisations GEO]].

> [!check] Décision du 2026-08-27 — la règle des deux liens, et trois précisions qui manquaient
> Le maillage descendant était prescrit sans quantité. Elle est posée : **par fiche produit, deux liens internes minimum** — un vers la **collection la plus profonde** du méga-menu qui contient ce produit, un vers le **produit suivant** de la même collection. Un troisième est utile s'il pointe vers un guide pilier à volume réel.
> **Un — c'est un minimum, pas une limite.** Un catalogue de 300 références peut justifier quatre liens ; « ce n'est pas un chiffre qui, si on le dépasse, fait exploser le SEO ». Un seul lien, en revanche, gaspille la capacité de transmission de la page.
> **Deux — chaque page doit recevoir autant de liens qu'elle en émet.** Une fiche produit reçoit depuis sa collection, depuis les produits connexes et depuis les guides. Un maillage qui n'émet que vers le bas ne concentre rien.
> **Trois — ⚠️ les liens du sitemap XML ne comptent PAS dans le maillage.** « C'est juste un fichier qui indique à Google les URL à visiter. » Ne jamais les compter dans les deux liens dus — l'erreur donne l'illusion d'un maillage qui n'existe pas.
> Deux erreurs constatées en audit, à vérifier avant d'ajouter un lien : **refaire un lien déjà présent** des mois plus tard sans relire l'existant, et **pointer vers un produit supprimé ou bientôt supprimé**. L'ancre reste descriptive, placée haut dans la description et visuellement distincte du texte — jamais un lien sec en fin de contenu. Sources et divergences : `wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page`.

> [!check] Décision du 2026-08-27 — le plan de site HTML est un livrable distinct du sitemap XML
> La traduction française les rend homonymes et le vault ne portait que le second. Ce sont **deux objets complémentaires, jamais substituables** : le **sitemap XML** est un fichier listant les URL à indexer, généré automatiquement par Shopify ; le **plan de site HTML** est une **page** placée en pied de page, faite pour le visiteur d'abord.
> **Son usage est tactique**, et c'est ce qui le rend utile ici : toutes les collections ne vont pas au méga-menu — celles à faible volume y dilueraient la puissance. On les crée quand même, on les alimente, et **on leur donne un chemin d'accès par le plan de site**. Il y entrent aussi les guides d'achat importants et les pages hors menu. Effet : il **réduit la profondeur de clics** et donne un second chemin aux pages profondes, en plus du maillage de contenu. Son poids reste modeste — ce n'est pas une page prépondérante.

> [!note] Complément du 2026-08-27 — la couche éditoriale du silo se planifie en clusters, et elle rend le mono-produit viable
> Le silo ci-dessus range des collections et des produits ; sa couche guides se planifie en **clusters** : une **page mère** par thème (la requête large informationnelle), des articles satellites qui la maillent, et dans chaque article la **bascule article → CTA fiche produit** écrite d'avance — un guide sans destination commerciale est un article de média, pas une page de store. Conséquence stratégique : **un mono-produit devient viable en SEO** par ce mécanisme — le contenu périphérique porte le trafic que le catalogue seul ne peut pas porter. Complète le cocon technique du module SEO ON-SITE déjà ingéré. Sources et divergences : `wiki/concepts/Cocon sémantique`.

> [!check] Décision du 2026-08-15 — l'arbre du menu principal entre au blueprint, arbitré ici et remis au cerveau qui le posera
> Le silo descendait jusqu'aux pages et laissait la navigation au gabarit du thème, comme si le menu était un réglage d'affichage. Il n'en est pas un : c'est par lui que passe le premier réseau de liens internes du site, avant tout lien de contenu, et un silo que le menu ne reflète pas n'est pas construit — il est dessiné. Le livrable de ce fichier porte donc désormais l'arbre du menu, et trois contrôles se passent avant de le remettre. **Un — un axe déclaré par niveau.** Chaque groupe d'entrées écrit l'axe qui le découpe : usage, format, dimension, saison. Une entrée qui n'appartient à aucun axe déclaré ne rentre pas dans le menu — elle attend qu'un axe l'accueille ou elle reste hors navigation. Un niveau dont les entrées relèvent d'axes mélangés est à refaire, pas à réordonner : c'est le découpage qui est faux, pas l'ordre. **Deux — l'ordre est arbitré, daté, et il change par décision.** Sur un store neuf, les entrées d'un même niveau se rangent par volume relevé décroissant, et la fiche porte l'outil et la date du relevé. Le passage à un ordre commercial, une fois qu'il existe des ventes, est une décision écrite avec sa date — pas un réajustement qu'on constate après coup. Le vault refuse un menu dont l'ordre reproduit celui dans lequel les collections ont été créées. **Trois — chaque parenté se justifie en une ligne.** Une entrée fille écrit pourquoi elle est fille de la sienne, et le critère est de contenance : ce que la mère désigne inclut ce que la fille désigne. Le volume n'entre pas dans ce critère — une fille plus recherchée que sa mère se garde telle quelle, et une parenté inventée pour remonter un gros volume d'un cran se refuse. Frontière de cerveau tenue : le comportement du thème quand on clique une entrée mère, et sa correction en gabarit, appartiennent au cerveau TECHNIQUE (`03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/`). Ce fichier livre l'arbre, les libellés et l'ordre ; il ne livre pas de code. Sources et divergences : `wiki/concepts/Méga menu`, `wiki/concepts/Maillage interne`.

> [!check] Décision du 2026-08-15 — à partir de l'étape 10, le maillage se pilote sur les pages qui captent, pas sur le plan de silo
> Le maillage prescrit ci-dessus est descendant et se pose au build, une fois pour toutes. Il lui manquait un geste, et il n'arrive qu'après la mise en ligne : repérer **la page qui capte réellement le plus de trafic** — relevée sur l'onglet des pages d'un outil de mesure, pas sur son onglet des mots-clés — et lui faire pointer des liens vers celles qu'on veut faire monter. C'est un maillage piloté par la donnée observée, pas par l'arbre, et il ne s'exerce donc **qu'à l'étape 10 du pipeline**, quand le silo existe déjà et qu'il y a du trafic à répartir ; l'appliquer plus tôt revient à deviner. Corollaire qui manquait au vocabulaire de ce cerveau et que la discipline de liens rend utile : le on-site est ce que le site dit de lui-même, l'off-site ce que d'autres domaines en disent — le second est tenu par [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite|Netlinking & autorité]]. Réserve explicitement non reprise : sur la hiérarchie des titres, la source du corpus recommande l'inverse de ce qu'elle observe chez le concurrent qu'elle analyse et admet que les deux fonctionnent ; le vault ne change donc rien à sa règle de titres. Sources et divergences : `wiki/concepts/Maillage interne`.

## 7. Tableau de mapping — le livrable

Une ligne par URL destinée à se positionner. Ce tableau est le contrat entre ce cerveau et les cerveaux qui construisent les pages.

| Mot-clé principal | Volume (repère outil + date) | Occupants du top 10 | Produit attendu | Intention | Page cible (URL) | Statut | Priorité | Mots-clés secondaires |
|---|---|---|---|---|---|---|---|---|
| `<terme générique>` | `<n>/mois — ubersuggest, 2026-08-08` | 6 marketplaces, 2 médias, 0 boutique | `<type/modèle dominant>` | commerciale | `/collections/<slug>` | à créer | 2 | `<variantes>` |
| `<modèle précis>` | `<n>/mois — ubersuggest, 2026-08-08` | 3 boutiques comparables | `<type/modèle dominant>` | transactionnelle | `/products/<slug>` | en ligne | 1 | `<attributs>` |
| `<question client>` | `<n>/mois — ubersuggest, 2026-08-08` | 8 guides | — | informationnelle | `/blogs/guides/<slug>` | à créer | 1 | `<reformulations>` |

Conventions :

- **Statut** : `à créer` · `en ligne` · `à réécrire` · `à fusionner` · `écartée` (+ raison).
- **Priorité** : `1` = gagnable maintenant · `2` = à moyen terme, dépend du silo · `3` = tête de marché, objectif de fond.
- **Occupants** : marketplaces, médias et boutiques comparables **comptés séparément** — c'est ce comptage que la décision du § 4 lit, et un « 0 boutique » se motive avant d'être retenu.
- **Produit attendu** : ce que la page de résultats montre effectivement, quand elle est tenue par un type ou un modèle précis. Vide si elle ne l'est pas.
- Chaque volume porte **son outil et sa date**. Un volume sans date est inutilisable trois mois plus tard.
- Une requête écartée reste dans le tableau avec sa raison — sinon elle sera reproposée à chaque passe.

> [!check] Décision du 2026-08-15 — l'outil de référence se fixe au BRIEF NICHE, et un tableau de mapping n'en mélange jamais deux
> Dater un relevé protège de la péremption, pas de l'incomparabilité : deux lignes datées relevées sur deux instruments différents ne se comparent pas davantage que deux lignes non datées, et le tableau ci-dessus l'autorisait sans le voir, puisque l'outil y est porté cellule par cellule. **L'outil de référence de la niche se fixe une fois, au BRIEF NICHE, avant d'appliquer la moindre grille**, et toutes les lignes du tableau le portent. L'ordre de grandeur de l'enjeu justifie la contrainte : un seuil posé sur un instrument vaut environ une fois et demie sur un autre — ce n'est pas une marge d'erreur, c'est un changement de décision. Un volume relevé sur un autre outil n'entre dans ce tableau qu'accompagné de sa provenance et n'est jamais opposé aux seuils tant qu'il n'a pas été reconverti. Le choix de l'instrument lui-même n'appartient pas à ce fichier : il est arrêté avec les planchers, dans `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 3. Ce qui appartient à ce fichier est la conséquence : une carte de mots-clés qui mélange deux outils est une carte à refaire, pas à interpréter. Corollaire de méthode transposé à la veille : une décision se prend au bout d'une procédure ordonnée qui a une règle d'arrêt, pas au bout d'une somme d'impressions. Sources et divergences : `wiki/concepts/Validation de niche`, `wiki/concepts/Volume de recherche`.

## 8. Outils

| Outil / skill | Appel utile | Ce qu'il apporte |
|---|---|---|
| `keyword-research` | expansion, regroupement, intention | première structuration des seeds |
| `serp-analysis` | lecture d'une SERP FR | qui occupe, quel format gagne, quelles features mangent les clics |
| MCP `ubersuggest` | `google_suggestions`, `keyword_suggestions`, `keyword_overview`, `keyword_metrics`, `serp_analysis`, `estimate_serp_clicks` | volumes et difficultés estimés, suggestions réelles, clics restants après features |
| `meta-tags-optimizer` | titles et meta par page | application du mapping en on-page |
| `marketing-skills:programmatic-seo` | pages en série | **uniquement** si chaque page porte une donnée propre et vraie (§9) |
| Outil de planification de mots-clés du moteur (gratuit, compte Google Ads) | volumes de référence et **fourchette de coût par clic** basse/haute | l'étalon auquel les autres outils s'évaluent, et le seul de cette table qui donne un ordre de grandeur de prix du clic. Gratuit : il rend inutile tout contournement d'essai payant sur un outil concurrent |

## 9. Anti-patterns

1. **Bourrage de mots-clés.** Répéter le terme dans le title, le H1, chaque H2 et chaque paragraphe : la page devient illisible et le gain est nul. Le mot-clé s'adapte à la phrase, jamais l'inverse.
2. **Pages doorway.** Générer des pages par ville, par variante ou par combinaison sans contenu propre, pour occuper l'index. Manipulation, sanctionnable, et trompeuse pour le visiteur. *Alternative licite :* une page en série n'est légitime que si elle porte une donnée réelle et différente (compatibilité vérifiée, spec propre, disponibilité réelle).
3. **Traduction littérale de mots-clés anglais.** « best X » ne donne pas « meilleur X » en usage français, où l'on tape plutôt « comparatif X » ou « quel X choisir ». Toute formulation se valide par Google Suggest FR **et** par la SERP FR, jamais par transposition.
4. **Partir de l'outil.** Une liste générée depuis un mot générique produit du vocabulaire d'agence. Le point de départ est le BRIEF.
5. **Un mot-clé, deux pages.** Cannibalisation acceptée par facilité (§5).
6. **Volume récité de mémoire**, sans outil ni date.
7. **Copier la liste de mots-clés d'un concurrent** sans regarder ce que la SERP récompense — on hérite de ses erreurs de mapping.
8. **Viser la tête de marché** avec un domaine neuf, au lieu de monter l'escalier du §4.
9. **Décider de l'intention à l'intuition** au lieu de lire la SERP.
10. **Écarter une requête parce qu'une marketplace la domine.** C'est le seul cas où l'occupation du haut de page signale une place libre (§4).
11. **Prendre une page de résultats déserte pour une aubaine.** Personne d'installé, souvent personne qui gagne d'argent.
12. **Mélanger deux outils dans un même tableau de mapping**, même en datant chaque ligne.
13. **Faire deux pages de deux graphies du même mot** — accent, pluriel, variante d'orthographe ne font qu'un mot-clé (§5).
14. **Dimensionner le silo en mots-clés relevés** au lieu de pages : un mot-clé cible en génère des dizaines de positionnés.
15. **Titles mensongers pour le CTR** : « livraison 24h » non tenue, « -70 % » sans prix de référence réel, « meilleur » invérifiable. Interdit, et cohérent avec ce que le flux Merchant Center exige de toute façon.

## 9 bis. Le jeu des devinettes : un texte SEO est-il assez bon ?

Méthode de Raji, donnée le 15/11/2026 : « si ChatGPT ne devine pas, le robot de Google ne devinera pas ».

1. Sur la page testée, on **cache le mot-clé principal sous toutes ses coupures** (« tabouret de bar », « tabouret », « bar », et « velours » sur la page velours, accords compris : blanche, grise, métaux…). On cache aussi **toutes les images**.
2. On prend les textes **un par un, de haut en bas** : le texte du haut (H1 + intro), puis chaque section.
   - **Fiches produits : incluses depuis le 18/11/2026** (demande de Raji ; le 15/11, elles étaient exclues). Blocs dans l'ordre de la page : H1 + accroche + puces, intro, chaque section Hn, FAQ. Le mot caché est celui de la **collection mère réelle** de la fiche (1er tag, une fois retirés les tags cédés à ses copies), avec la base de son titre (tabouret ou chaise).
3. Chaque texte masqué part à **ChatGPT non connecté**, dans une **conversation neuve**. Sans mémoire ni historique, il ne peut pas deviner grâce aux essais précédents.
4. ChatGPT doit nommer le sujet. **S'il ne devine pas, on réécrit le texte et on refait le test jusqu'à ce qu'il devine.** Le texte réécrit garde le mot-clé dans chaque Hn ; c'est seulement la copie de test qui est masquée.

**Pourquoi ça marche** : un texte qui ne fait pas comprendre son sujet sans le mot-clé manque de contexte sémantique (lieu d'usage, mesures, matière, usage). C'est souvent un titre de section seul, une barre de réassurance ou une accroche de marque.

**Ce qui rate sur une fiche, et le levier qui marche (18/11, 30 fiches)** : ChatGPT nomme le trait le plus visible du bloc (« réglable », « 75 cm », « cognac ») et lâche le mot de la collection. Chaque bloc doit porter, dans une phrase réécrite et sans empiler d'indices : l'assise, la hauteur de bar (îlot, comptoir, « perchée à 66 cm ») et le mot de la collection. Leviers : « doit son nom à… », un trou qui appelle le mot (« couleur de châtaigne » pour marron, « ni noir ni blanc » pour gris, « à la façon de l'osier, ces tiges de saule »), un mot voisin non masqué et vrai (« velouté », « dans le sens du poil », « transparence », « replié »). Retirer les mots qui attirent la mauvaise réponse (« cognac », « anthracite », « cannage »).

**Outillage (store tabouret)** : `_Scripts/tb_devinettes.py` (masquage, découpage des collections et des fiches en blocs, verdict ; `prep-fiches` pour les fiches), `_Scripts/chatgpt_devinette.mjs` (ChatGPT sur un Chrome dédié, port 9280, distinct des Chrome des autres sessions).

## 10. Definition of done

- [ ] Les seeds proviennent du BRIEF et du mining client, pas d'une génération d'outil.
- [ ] Chaque mot-clé retenu a son intention **vérifiée sur la SERP FR mobile**, pas supposée, et le **produit attendu** noté quand la page est tenue par un type précis.
- [ ] L'outil de référence de la niche est fixé au BRIEF NICHE et porté par **toutes** les lignes du tableau de mapping.
- [ ] Les occupants du top 10 sont comptés en trois familles séparées ; tout « zéro boutique comparable » porte sa motivation écrite.
- [ ] L'ordre du menu principal est arbitré et écrit avec le silo — regroupement par axe, première position au plus fort volume tant qu'il n'y a pas de best-seller connu.
- [ ] Chaque mot-clé principal a **une seule** page cible ; aucune URL ne porte deux mots-clés principaux.
- [ ] Cannibalisation vérifiée **sur l'intention**, pas seulement sur le libellé : deux vocabulaires d'un même achat comptent comme une seule page (§ 5).
- [ ] Pour chaque page : mot-clé en **début de title**, H1 **différent du title**, mot-clé tôt dans l'introduction (§ 5 bis).
- [ ] Maillage : **deux liens minimum par fiche produit**, autant de liens reçus qu'émis, **liens du sitemap XML non comptés** (§ 6).
- [ ] Plan de site HTML prévu en pied de page, avec les collections hors méga-menu et les guides piliers (§ 6).
- [ ] Les requêtes écartées figurent dans le tableau avec leur raison.
- [ ] Tout volume ou indice repris d'un outil porte sa source et sa date.
- [ ] Le silo est dessiné (pilier → filles → produits + guides) et le maillage descendant est spécifié.
- [ ] Le risque de cannibalisation collection/produit est traité ligne par ligne (titles différenciés, canoniques de variantes, filtres non indexables).
- [ ] Zéro title ou meta contenant une promesse invérifiable.
- [ ] Chaque texte de l'accueil, des collections et des fiches produits passe le jeu des devinettes (§ 9 bis).
- [ ] `Niches/<niche>/SEO — Carte mots-clés.md` écrit et daté ; la liste des pages à créer est remontée au cerveau qui construit le blueprint.
