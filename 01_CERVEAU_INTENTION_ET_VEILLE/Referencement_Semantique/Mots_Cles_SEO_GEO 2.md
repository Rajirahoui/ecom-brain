---
type: methode
title: Mots-clés SEO & GEO — de la voix du client à la carte de pages
cerveau: INTENTION
updated: 2026-08-08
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
| **Faisabilité SERP** | qui occupe le top 10 : marketplaces, gros médias, ou boutiques de taille comparable ? | déterminant — zéro boutique comparable dans le top 10 = requête écartée pour l'instant |
| **Proximité de l'achat** | l'intention mène-t-elle à une page qui vend ? | fort |
| **Spécificité** | la requête décrit-elle un besoin précis ? | fort — la traîne se gagne, la tête s'achète |
| **Volume** | ordre de grandeur mensuel FR, **relevé dans l'outil et daté** — jamais un chiffre récité de mémoire | faible les premiers mois |
| **Features SERP occupées** | AI Overview, Shopping, extrait optimisé, pack images : combien de clics restent réellement ? | moyen à fort |
| **Coût de production** | une page suffit, ou il faut une série cohérente ? | moyen |

**Escalier de conquête** — dans cet ordre, jamais l'inverse :

```
1. Traîne          guides + pages produit précises        gagnable en semaines
2. Milieu          collections filles (attribut, usage)   gagnable en mois, une fois la traîne indexée
3. Tête            collection pilier, terme générique     objectif de fond, soutenu par le silo entier
```

La tête de marché ne se vise pas en direct au lancement. Si elle est stratégique tout de suite, elle relève du payant à l'intention — voir [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google|Structures de campagnes Google]].

> [!note] Chiffres et dates
> Tout volume ou indice de difficulté repris d'un outil est un **repère estimé**, noté avec sa source et sa date de relevé. Il sert à comparer des requêtes entre elles, jamais à annoncer une prévision de trafic.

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

**Arbitrage — qui gagne quel type de requête :**

| Type de requête | Page qui gagne | Ce que l'autre page doit faire |
|---|---|---|
| Générique de catégorie, souvent au pluriel | collection (pilier ou fille) | ne pas porter ce terme en title ni en H1 |
| Requête avec attribut (couleur, taille, matière, usage) | collection filtrée **si** elle a un contenu propre ; sinon collection mère | la fiche produit ne cible pas l'attribut seul |
| Modèle précis, référence, nom propre du produit | page produit | la collection ne cible aucun modèle nommément |
| Question, entretien, comparaison | guide | lier vers la collection, jamais recopier son texte |
| Nom de marque | accueil | aucune autre page ne cible la marque seule |

**Mesures préventives, appliquées au build :**

- **Un mot-clé principal = une seule URL.** Le tableau de mapping (§7) fait loi : deux lignes avec le même mot-clé principal, c'est qu'une des deux est fausse.
- Titles délibérément différenciés : la collection porte le générique, le produit porte le modèle + son attribut distinctif.
- Les variantes Shopify (taille, couleur) restent des **variantes**, pas des URLs indexées séparément ; les URLs `?variant=` pointent en canonique vers le produit.
- Les URLs de filtre et de tri (`?sort_by=`, filtres de tags) ne sont pas indexables tant qu'elles n'ont pas de contenu propre rédigé.
- Un guide lie **vers** la collection ; il ne duplique jamais son texte d'introduction.
- Cannibalisation constatée → **fusionner** (redirection 301 vers la page qui reste) **ou différencier** (réécrire l'intention et le title de l'une). Ne jamais laisser les deux en l'état.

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

## 7. Tableau de mapping — le livrable

Une ligne par URL destinée à se positionner. Ce tableau est le contrat entre ce cerveau et les cerveaux qui construisent les pages.

| Mot-clé principal | Volume (repère outil + date) | Occupants du top 10 | Intention | Page cible (URL) | Statut | Priorité | Mots-clés secondaires |
|---|---|---|---|---|---|---|---|
| `<terme générique>` | `<n>/mois — ubersuggest, 2026-08-08` | 6 marketplaces, 2 médias | commerciale | `/collections/<slug>` | à créer | 2 | `<variantes>` |
| `<modèle précis>` | `<n>/mois — ubersuggest, 2026-08-08` | 3 boutiques comparables | transactionnelle | `/products/<slug>` | en ligne | 1 | `<attributs>` |
| `<question client>` | `<n>/mois — ubersuggest, 2026-08-08` | 8 guides | informationnelle | `/blogs/guides/<slug>` | à créer | 1 | `<reformulations>` |

Conventions :

- **Statut** : `à créer` · `en ligne` · `à réécrire` · `à fusionner` · `écartée` (+ raison).
- **Priorité** : `1` = gagnable maintenant · `2` = à moyen terme, dépend du silo · `3` = tête de marché, objectif de fond.
- Chaque volume porte **son outil et sa date**. Un volume sans date est inutilisable trois mois plus tard.
- Une requête écartée reste dans le tableau avec sa raison — sinon elle sera reproposée à chaque passe.

## 8. Outils

| Outil / skill | Appel utile | Ce qu'il apporte |
|---|---|---|
| `keyword-research` | expansion, regroupement, intention | première structuration des seeds |
| `serp-analysis` | lecture d'une SERP FR | qui occupe, quel format gagne, quelles features mangent les clics |
| MCP `ubersuggest` | `google_suggestions`, `keyword_suggestions`, `keyword_overview`, `keyword_metrics`, `serp_analysis`, `estimate_serp_clicks` | volumes et difficultés estimés, suggestions réelles, clics restants après features |
| `meta-tags-optimizer` | titles et meta par page | application du mapping en on-page |
| `marketing-skills:programmatic-seo` | pages en série | **uniquement** si chaque page porte une donnée propre et vraie (§9) |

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
10. **Titles mensongers pour le CTR** : « livraison 24h » non tenue, « -70 % » sans prix de référence réel, « meilleur » invérifiable. Interdit, et cohérent avec ce que le flux Merchant Center exige de toute façon.

## 10. Definition of done

- [ ] Les seeds proviennent du BRIEF et du mining client, pas d'une génération d'outil.
- [ ] Chaque mot-clé retenu a son intention **vérifiée sur la SERP FR mobile**, pas supposée.
- [ ] Chaque mot-clé principal a **une seule** page cible ; aucune URL ne porte deux mots-clés principaux.
- [ ] Les requêtes écartées figurent dans le tableau avec leur raison.
- [ ] Tout volume ou indice repris d'un outil porte sa source et sa date.
- [ ] Le silo est dessiné (pilier → filles → produits + guides) et le maillage descendant est spécifié.
- [ ] Le risque de cannibalisation collection/produit est traité ligne par ligne (titles différenciés, canoniques de variantes, filtres non indexables).
- [ ] Zéro title ou meta contenant une promesse invérifiable.
- [ ] `Niches/<niche>/SEO — Carte mots-clés.md` écrit et daté ; la liste des pages à créer est remontée au cerveau qui construit le blueprint.
