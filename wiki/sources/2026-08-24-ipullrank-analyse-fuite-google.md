---
type: source
title: "Analyse technique de la fuite Google — Mike King (iPullRank)"
created: 2026-08-24
updated: 2026-08-24
tags: [seo, ranking, fuite, auteur, pagerank, ymyl, emd, source-secondaire]
sources: "https://ipullrank.com/google-algo-leak"
auteur: "Mike King (iPullRank)"
publie: "27 mai 2024 — consultée le 2026-08-24"
conflit_interet: "réel et déclaré. King dirige une agence SEO et l'article est un contenu d'audience majeur qui a assis sa position dans le métier. Il pose ses propres réserves en tête d'article, avant les conclusions — pratique inverse d'une source qui se cache."
---

# Analyse technique de la fuite Google (iPullRank, 27/05/2024)

> [!warning] Toutes les claims sont `asserted` — comme la page SparkToro
> La raison est donnée par l'auteur lui-même (claim 1) : aucune fonction de scoring n'est connue, les poids sont inconnus, on ignore si tout ce qui est documenté est utilisé, et certaines fonctionnalités sont marquées obsolètes. **Un attribut documenté n'est pas un facteur de classement démontré.**

## Résumé

L'analyse technique de la même fuite que [[wiki/sources/2026-08-24-sparktoro-fuite-api-google|le compte rendu de SparkToro]], publiée trois jours après. Là où Fishkin raconte l'événement, King décortique la documentation : architecture du pipeline (crawl, indexation, rendu, traitement, classement, service), notion de *Twiddler* — un ajustement appliqué après le classement initial — et relevé attribut par attribut.

C'est la source la plus riche du lot en matière **actionnable**, et c'est aussi celle qui demande le plus de prudence : elle interprète une documentation sans code source ni pondération.

## Claims

- **[Caveats]** `cited` — **Les réserves de l'auteur, posées avant ses conclusions** : aucune fonction de scoring n'est disponible, les poids dans les fonctions de scoring en aval sont inconnus, on ne sait pas si tout ce qui est documenté est utilisé, certaines fonctionnalités sont explicitement obsolètes, et l'analyse initiale a été menée en une douzaine d'heures sans code source. **Cette claim borne toutes les suivantes.** → concepts: [[Preuve invérifiable]]
- **[Notable Google Lies]** `asserted` — Un attribut **`siteAuthority`** figurerait dans la documentation, alors que des porte-parole de Google ont répété publiquement ne pas utiliser de « domain authority ». King lit ces déclarations comme un brouillage sémantique plutôt que comme un mensonge délibéré : ne pas utiliser *la métrique de Moz* et ne pas calculer d'autorité au niveau du site sont deux énoncés différents. → concepts: [[Authority Score]], [[Backlink]]
- **[Authors]** `asserted` — **Les auteurs seraient stockés explicitement, sous forme de texte**, associés au document ; Google chercherait en outre à déterminer si une entité présente sur la page en est l'auteur. King souligne qu'il ne croyait pas l'auteur exploitable comme signal à l'échelle du web avant de voir la place des embeddings dans ces documents. → concepts: [[E-E-A-T]]
- **[Character counting]** `asserted` — **Aucune mesure de comptage de caractères** pour les titres de page ou les extraits n'apparaît dans le jeu de données ; le seul compteur repéré sert à déterminer ce qui peut entrer dans l'extrait affiché. King ajoute une nuance testée par ailleurs : un titre long est mauvais pour **le clic**, pas pour **le classement**. → concepts: [[Volume de recherche]]
- **[Homepage PageRank]** `asserted` — **Le PageRank de la page d'accueil serait attaché à chaque document** et servirait de substitut tant qu'une page neuve n'a pas le sien propre. La valeur accordée à un lien dépendrait de la confiance portée à la page d'accueil du site qui l'émet. → concepts: [[Backlink]], [[Maillage interne]]
- **[Dates]** `asserted` — Trois champs de date coexisteraient : celle explicitement posée sur la page, celle extraite de l'URL ou du titre, celle déduite du contenu. **Des dates contradictoires entre ces emplacements dégraderaient la performance** — d'où la consigne de cohérence entre données structurées, titre, URL et sitemap. → concepts: aucun
- **[YMYL]** `asserted` — **YMYL serait scoré explicitement**, avec des classifieurs distincts pour la santé et l'actualité, et une prédiction pour les requêtes jamais rencontrées afin de décider si elles sont YMYL. Le score s'appliquerait au niveau du fragment de contenu. → concepts: [[E-E-A-T]]
- **[Small personal site]** `asserted` — **Un drapeau signalant un « petit site personnel » existerait**, sans définition dans la documentation. King observe qu'il serait techniquement simple d'y adosser un Twiddler qui favorise ou qui rétrograde ces sites, et relie la question aux petites entreprises durement touchées par la mise à jour Helpful Content. → concepts: aucun

## ⚠️ Ce que la claim « petit site personnel » vise chez nous

Notre modèle est une niche = une marque = un store, soit par construction un **petit site spécialisé**. Si un tel drapeau existe et sert de rétrogradation, il pèse sur la stratégie entière ; s'il sert de bonus, il l'avantage. **La documentation ne dit ni l'un ni l'autre** — King le souligne, il n'y a aucune définition et aucun usage documenté.

À traiter comme une **incertitude nommée**, pas comme un risque chiffré. Elle ne change rien aujourd'hui : on ne pilote pas sur une hypothèse. Elle mérite d'être suivie, et elle donne une raison de plus de ne pas ressembler à un site jetable — contenu de première main, auteur identifiable, service client réel, ce que les primaires Google demandent déjà.

## Contradictions et convergences

**Contradiction — `siteAuthority` contre le démenti public.** Notre concept [[Authority Score]] pose l'Authority Score comme une métrique **Semrush, pas Google**, ce qui reste exact pour la métrique nommée. La claim 2 ajoute que Google calculerait sa propre autorité au niveau du site. Les deux tiennent ensemble ; la page concept mérite la nuance. Conservées toutes les deux, **non tranché**.

> [!note] Ne pas confondre la métrique d'éditeur avec l'attribut interne
> Relevé du 2026-08-24 : Ubersuggest attribue un `domainAuthority` de **33** à `woodupp.fr` (229 domaines référents, 3 318 backlinks). C'est **le calcul d'Ubersuggest**, à partir du crawl d'Ubersuggest — Moz et Semrush produiraient d'autres chiffres. Ce nombre **ne prouve rien** sur l'existence de `siteAuthority` chez Google, et ne le mesure pas. Il vaut en **comparatif entre concurrents**, jamais en absolu.

**Convergence — comptage de caractères.** La claim 4 corrobore une primaire du même jour : Google déclare n'avoir aucune longueur de contenu préférée (`wiki/sources/2026-08-24-google-search-central-helpful-content.md`). Une secondaire technique et une primaire déclarative disent la même chose par deux chemins indépendants. C'est la convergence la mieux étayée de l'ingest SEO.

**Convergence — auteurs.** La claim 3 donne un **mécanisme plausible** à ce que Search Central recommande sans l'expliquer : la signature d'auteur menant à une page qui présente l'auteur. La primaire dit de le faire, la fuite suggère pourquoi ça pourrait compter.

**Piste de résolution pour un conflit ouvert.** J'avais signalé une contradiction entre la fuite (emploi du retour des quality raters) et Search Central (leurs notes n'entrent pas directement dans les algorithmes). Lily Ray, sur sa page E-E-A-T (`asserted`, non ingérée), donne la formulation qui les concilie : les notes n'influencent pas directement les résultats, mais les retours sont intégrés **en agrégat** aux algorithmes futurs, comme points de données. Elle avance aussi un ordre de grandeur — plus de 380 000 évaluations qualité par an, plus de 10 000 évaluateurs. **Piste, pas arbitrage** : c'est une secondaire, elle ne tranche pas une primaire.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau TECHNIQUE** — trois consignes de build en sortent : cohérence des dates entre données structurées, titre, URL et sitemap ; signature d'auteur sur le contenu éditorial ; et surtout **la page d'accueil comme porteuse des pages neuves** (claim 5), ce qui donne un appui au maillage home → collections déjà écrit dans [[Maillage interne]].
- **Cerveau INTENTION** — la nuance titre long (mauvais pour le clic, neutre pour le classement) est directement applicable à la passe SEO de l'étape 7.
- **Cerveau NICHE** — l'incertitude « petit site personnel » est à connaître, pas à piloter.
- **Cerveau MÈRE** — rien ne change au gate. Un attribut d'API ne rend licite aucune pratique.

## Limite de cette source

Article du **27 mai 2024**, consulté deux ans plus tard. Même si les attributs étaient exacts à la date de la fuite, rien ne garantit qu'ils le soient encore. L'auteur qualifie lui-même sa publication de première passe, écrite vite, appelée à être révisée par la communauté — ses suites éventuelles ne sont pas ingérées.

Deux questions restent ouvertes chez l'auteur, signalées comme telles et non reprises en claims : l'identification du système « baby panda » à la mise à jour Helpful Content, et la signification exacte du sigle NSR.

Capture brute : `raw/web/2026-08-24-ipullrank-analyse-fuite-google.md`
