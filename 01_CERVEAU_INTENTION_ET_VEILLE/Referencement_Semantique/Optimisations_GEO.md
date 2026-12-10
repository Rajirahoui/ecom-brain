---
type: methode
title: Optimisations GEO — être cité par les moteurs génératifs
cerveau: INTENTION
updated: 2026-12-10
tags: [geo, citations-ia, schema-org, llms-txt]
---

# 🤖 Optimisations GEO — se rendre citable

> [!abstract] Mission
> **GEO = Generative Engine Optimization.** Quand quelqu'un demande une recommandation produit à ChatGPT, Perplexity, Claude ou à un AI Overview Google, la réponse cite une poignée de sources. L'objectif de ce fichier : faire partie de cette poignée, sans jamais fabriquer la moindre preuve.
>
> **Entrées** — la carte de mots-clés et le silo issus de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO|Mots-clés SEO & GEO]] · les données produit réelles (fiches fournisseur, transporteur, CGV) · l'identité de marque.
> **Sortie** — `Niches/<niche>/GEO — Audit citabilité.md` : la checklist du §10 remplie, plus la liste des passages réécrits et le robots.txt décidé.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!note] Statut de cette méthode
> Le fonctionnement interne des moteurs génératifs n'est pas public. Ce qui suit est un **modèle de travail** fondé sur des mécanismes observables (récupération de passages, puis réécriture par un modèle) et sur des exigences vérifiables (balisage, accès crawler, cohérence factuelle). À réévaluer à chaque relevé — ce n'est pas une loi.
>
> **Pour Google, la règle officielle prime** : [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Regles_Google_IA_Recherche|Règles Google IA]] (sources lues le 2026-12-10). Google y déclare que GEO/AEO = SEO, et que `llms.txt` et le découpage en petits blocs ne servent à rien chez lui. Les §2 et §5 ci-dessous restent valables comme bonne écriture et pour les autres moteurs, pas comme exigence Google.

---

## 1. Ce que GEO change par rapport au SEO

| | SEO classique | GEO |
|---|---|---|
| Unité de classement | la **page** | le **passage** |
| Résultat affiché | une liste de liens, l'internaute choisit | une réponse synthétique, 1 à 5 sources citées |
| Récompense | le clic | la **citation** — souvent sans clic |
| Ce qui est repris | title + méta-description | un bloc de texte autoportant, reformulé par le modèle |
| Compétition | une position dans une liste | présence ou absence dans la réponse : il n'y a pas de « page 2 » |
| Signal dominant | pertinence, autorité de domaine, liens | clarté extractible, cohérence factuelle, concordance entre sources indépendantes |
| Mesure | position, impressions, clics | mentions et citations dans les réponses — instrumentation immature, relevé manuel obligatoire |
| Latence | semaines à mois | rapide sur les surfaces à index de recherche live ; très lente pour la connaissance interne d'un modèle |

Conséquence pratique : **une page peut être excellente en SEO et inutilisable en GEO** si son information est diluée dans un texte qui ne se tient pas hors contexte. Et l'inverse est vrai. Les deux passes se font ensemble, à l'étape 7 du PLAYBOOK.

## 2. Passages autoportants — l'unité de travail

Un passage citable, c'est **40 à 90 mots qui répondent complètement à une question sans avoir besoin du reste de la page**. Repère d'écriture, pas une norme : Google dit n'avoir **aucune longueur idéale** et ne demande pas de découper le contenu.

**Test de l'extraction :** copier le passage seul dans un document vierge. S'il perd son sens — pronoms sans antécédent, « comme vu plus haut », « notre produit », « cette matière » — il n'est pas autoportant. Réécrire.

Structure d'un passage citable :

| Position | Contenu | Pourquoi |
|---|---|---|
| Titre (H2/H3) | la question **telle qu'elle est posée** | c'est l'ancre de récupération |
| Phrase 1 | la réponse directe et complète | c'est elle qui sera extraite |
| Phrases 2-3 | la justification, avec un fait chiffré et daté | c'est ce qui rend l'extrait crédible |
| Phrase 4 | la condition ou l'exception | c'est ce qui empêche le modèle de sur-généraliser et de citer quelqu'un d'autre |

Règles d'écriture :

- **Nommer les entités en toutes lettres dans le passage** : marque, nom du produit, matière, norme, unité. « Le modèle » et « notre solution » sont inattribuables une fois l'extrait sorti de la page.
- **Un fait par phrase.** Les phrases à trois propositions se coupent mal.
- **Zéro préambule.** « Dans cet article, nous allons voir » n'est jamais extrait et repousse la réponse hors de la fenêtre de récupération.
- Placer la réponse **avant** l'argumentation, pas après.
- Formats qui s'extraient bien : définition, réponse directe, tableau de comparaison, liste d'étapes numérotées, entrée de FAQ, tableau de spécifications.
- Formats qui s'extraient mal : narration, texte publicitaire, paragraphes de transition, tout ce qui exige d'avoir lu ce qui précède.

## 3. Données factuelles vérifiables

Un moteur génératif se fie à ce qui est **spécifique et recoupable**. Le vocabulaire promotionnel n'apporte aucune information à extraire.

| Type de donnée | Forme exploitable | Forme inexploitable |
|---|---|---|
| Spécification | « <matière>, <n> g/m², lavable à 30 °C » | « matière premium de haute qualité » |
| Dimensions | valeurs exactes + unité + tolérance | « taille standard » |
| Délai | « expédition sous <n> jours ouvrés · livraison France <n>-<n> jours ouvrés » | « livraison rapide » |
| Prix | « <n>,<nn> € TTC » + date de relevé | « prix imbattable » |
| Garantie / retour | « rétractation 14 jours (UE) · retour à la charge de <qui> · remboursement sous <n> jours » | « satisfait ou remboursé » |
| Compatibilité | liste explicite des références compatibles | « compatible avec la plupart des modèles » |
| Origine et fabrication | « fabriqué en <pays>, expédié depuis <pays> » | silence, ou formulation floue |
| Entretien | procédure en étapes numérotées | « entretien facile » |

> [!danger] Règle de preuve
> Chaque chiffre porte **son unité et sa date**, et doit pouvoir être prouvé par une pièce : fiche fournisseur, grille du transporteur, CGV, facture. **Une donnée qu'on ne peut pas prouver ne se publie pas.** Pas « on arrondit », pas « c'est l'ordre de grandeur » : on vérifie ou on n'écrit pas.

## 4. Balisage schema.org

Le balisage ne fait pas ranker à lui seul : il **désambiguïse**. Il dit à la machine ce qu'est l'objet décrit, ce qui rend le passage récupérable avec le bon sens.

| Type | Où | Champs qui comptent | Piège à éviter |
|---|---|---|---|
| `Product` | page produit | `name`, `description`, `sku`/`gtin`, `brand`, `image`, `material`, `color`, `size`, `offers` | — |
| `Offer` | dans `Product` | `price` (TTC, EUR), `priceCurrency`, `availability` **réelle**, `priceValidUntil`, `shippingDetails`, `hasMerchantReturnPolicy` (14 j UE) | annoncer une disponibilité qu'on n'a pas ; prix différent de celui affiché |
| `AggregateRating` / `Review` | page produit | note, nombre d'avis, avis individuels | **uniquement si des avis réels existent et sont affichés sur la page.** Sinon : donnée fabriquée — interdite, et sanctionnée par les moteurs |
| `FAQPage` | page produit, guide | questions **réellement posées**, réponses complètes | inventer des questions pour caser un mot-clé |
| `Organization` | accueil / à propos | `name`, `url`, `logo`, `sameAs` (profils officiels réels), `contactPoint`, adresse légale | `sameAs` vers des comptes qui ne sont pas les nôtres |
| `BreadcrumbList` | toutes | fil réel, cohérent avec l'URL | fil décoratif qui ne correspond à rien |
| `ItemList` | collection | produits listés, dans l'ordre affiché | — |
| `Article` / `HowTo` | guides | `headline`, `author` (personne réelle), `datePublished`, `dateModified` | auteur fictif, date de mise à jour changée sans modification réelle |

**Règle unique :** le balisage décrit **ce que la page affiche**. Un schema qui dit autre chose que la page est une donnée trompeuse — pour le moteur comme pour le client.

> [!info] Auteur et contrainte visuelle
> Un `author` réel est nécessaire à la crédibilité d'un guide. La page auteur est **factuelle** : nom réel, rôle, ce sur quoi la personne travaille, depuis quand. Cela suffit à identifier une entité ; un portrait n'est jamais requis par le balisage.

## 5. llms.txt et accessibilité aux crawlers IA

**`llms.txt`** — fichier markdown à la racine du domaine listant les pages de référence du site avec une ligne de description chacune. C'est une **convention proposée, dont l'adoption n'est pas garantie** : coût de production faible, à maintenir à jour, à ne pas surestimer. On le pose, on ne construit pas de stratégie dessus. **Google Search ne l'utilise pas** (guide officiel mis à jour le 2026-12-02) : il ne sert éventuellement qu'aux autres moteurs.

**`robots.txt`** — décision explicite pour chaque agent. Bloquer un agent d'index, c'est renoncer à être cité par la surface correspondante ; autoriser un agent d'entraînement est une décision distincte.

| Agent | Rôle | Décision par défaut pour un store qui veut être cité |
|---|---|---|
| `Googlebot` | index Google (SEO + AI Overviews) | **autoriser** — le bloquer casse tout le SEO |
| `Google-Extended` | contrôle distinct pour les usages génératifs de Google | choix assumé ; sans effet sur le classement classique |
| `Bingbot` | index Bing et surfaces qui s'y appuient | autoriser |
| `OAI-SearchBot` | index de recherche d'OpenAI | autoriser (condition de citation) |
| `ChatGPT-User` | récupération à la demande, déclenchée par un utilisateur | autoriser |
| `GPTBot` | collecte pour entraînement OpenAI | choix — distinct de la citation en recherche |
| `PerplexityBot` | index Perplexity | autoriser |
| `ClaudeBot` / `Claude-User` | Anthropic | autoriser |

> [!warning] Ne jamais écrire un robots.txt de mémoire
> La liste des agents et leurs noms exacts changent. Vérifier la documentation officielle de chaque éditeur au moment de la rédaction. Une directive mal orthographiée ne bloque rien — ou bloque autre chose.

Conditions techniques d'accès, à vérifier avant tout le reste :

| Point | Exigence | Vérification |
|---|---|---|
| Rendu | le contenu doit exister dans le **HTML servi** | consulter le HTML brut de la page produit : les specs, la FAQ et le prix y sont-ils ? |
| Dépendance JS | une section critique injectée par une application tierce est un pari | déplacer les specs et la FAQ dans le rendu serveur (Liquid) |
| Disponibilité | un crawler qui expire ne cite pas | temps de réponse serveur, pas de blocage pare-feu/anti-bot sur ces agents |
| Statut HTTP | 200 sur les pages utiles, canoniques propres | audit technique |
| Sitemap | à jour, soumis, sans page morte | audit technique |

## 6. Signaux d'entité et cohérence de marque

Un moteur cite plus volontiers une entité qu'il sait identifier. L'identification vient de la **cohérence entre ce que la marque dit d'elle-même et ce que les tiers en disent**.

| Signal | Exigence | Faute fréquente |
|---|---|---|
| Nom de marque | une seule orthographe, décidée une fois (majuscules, accents, espaces), appliquée partout | trois variantes entre le site, les profils sociaux et les mentions légales |
| NAP | nom, adresse, contact **identiques** sur le site, les mentions légales, les profils, les annuaires | numéro obsolète sur un annuaire oublié |
| `sameAs` | pointe vers tous les profils officiels **réels** | profil abandonné, ou compte qui n'est pas à nous |
| Page « À propos » | factuelle : qui, depuis quand, où, quoi, comment on travaille (y compris la sur-commande) | récit fabriqué, équipe fictive |
| Mentions légales | identité de l'éditeur, hébergeur, contact, numéro d'immatriculation | page incomplète — bloquante aussi pour Merchant Center |
| Mentions externes | citations obtenues auprès de sources légitimes : annuaires sérieux, partenaires réels, presse spécialisée | faux avis, échanges de témoignages, achats de mentions déguisées |
| Cohérence temporelle | dates de publication et de mise à jour réelles | `dateModified` rafraîchie sans modification |

La cohérence est le levier le moins spectaculaire et le plus solide : une marque dont les informations concordent partout est **sûre à citer**. Une marque qui se contredit est écartée par prudence.

La ligne « mentions externes » ci-dessus est la face citable de l'off-site. Sa face de classement — comptage des domaines qui pointent, lecture d'un adversaire, et statut des liens qu'on obtient autrement que par mérite — est tenue par [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite|Netlinking & autorité]]. Les deux ne se confondent pas : une mention obtenue auprès d'une source légitime sert **les deux** usages, un lien acquis ne sert que le second et ne renforce aucun signal d'entité.

## 7. Pages comparatives honnêtes

Les formats « X ou Y », « alternative à X », « quel X choisir » se prêtent structurellement à la citation : ils contiennent déjà la réponse comparative qu'un moteur cherche à produire.

Construction :

1. **Critères objectifs et vérifiables** en colonnes : prix TTC daté, matière, dimensions, délai de livraison, conditions de retour, compatibilité, garantie.
2. **Dire ce que le concurrent fait mieux.** Un comparatif où l'on gagne partout n'est pas cru — ni par le lecteur, ni par un moteur qui recoupe.
3. Conclure par **« pour qui »**, jamais par « le meilleur ». « Ce modèle convient à <cas> ; celui-là à <autre cas> » est vérifiable ; « le meilleur » ne l'est pas.
4. **Dater le comparatif** et indiquer la date de relevé des prix.
5. Cadre juridique FR : publicité comparative **objective, vérifiable, sur des caractéristiques essentielles, non trompeuse, sans dénigrement ni parasitisme de marque**. Vérifier le texte en vigueur avant publication.

Interdit : comparer avec un concurrent inventé ; remplir une colonne concurrent avec des valeurs non vérifiées ; présenter comme un test ce qui n'a pas été testé.

## 8. Avertissement — la ligne rouge du GEO

> [!danger] La tentation propre au GEO
> Un moteur génératif récompense la **preuve chiffrée et structurée**. La pente naturelle est donc de **fabriquer** cette preuve : avis synthétiques pour déclencher un `aggregateRating`, chiffres de ventes inventés, faux comparatifs, FAQ de questions jamais posées. C'est un mensonge, donc **interdit sans exception** — indépendamment de tout gain de visibilité, et indépendamment de ce que font les concurrents.

| Tentation | Pourquoi c'est interdit | Voie licite |
|---|---|---|
| Fabriquer des avis pour poser `aggregateRating` | mensonge ; pratique commerciale trompeuse au sens du droit de la consommation UE ; sanctionné par les moteurs | zéro avis tant qu'il n'y en a pas. Compenser par des specs vérifiables, une garantie réelle et une politique de retour claire |
| « Élu meilleur <produit> 2026 », « n°1 en France » | allégation invérifiable | ne citer qu'un fait prouvable, avec sa pièce justificative |
| « Plus de <n> clients satisfaits » sur un store neuf | chiffre inventé | ne rien annoncer, ou annoncer une donnée réelle même modeste et datée |
| Comparatif où l'on gagne sur tous les critères | trompeur + dénigrement | comparatif où le concurrent gagne là où il gagne (§7) |
| FAQ de questions jamais posées, écrite pour occuper l'espace | contenu trompeur, et inutile au client | partir des vraies questions : SAV, commentaires, objections du BRIEF |
| Compte à rebours, « stock limité » pour paraître urgent | fausse rareté, fausse urgence | rien — ou une échéance réelle, datée, qui ne se réinitialise pas |
| Prix barré permanent pour afficher une remise | prix de référence fictif ; trompeur et refusable en flux produit | prix juste, affiché TTC ; promotion seulement si le prix antérieur a réellement été pratiqué |
| Faux auteur expert, avec photo de portrait | usurpation | auteur réel nommé, page auteur factuelle |
| Générer des centaines de pages vides pour occuper l'index | doorway : manipulation, sanctionnable | une page par cas réellement distinct, portant une donnée propre et vraie |
| Textes rédigés en recopiant le concurrent | vol de contenu et duplication | source propre : fiches fournisseur, questions SAV, tests réels |

**Le point à retenir :** un moteur génératif récompense la **cohérence factuelle entre sources indépendantes**. Un site qui ment finit contredit par ce que les tiers publient, et cesse d'être cité. L'honnêteté vérifiable n'est pas un handicap en GEO — c'est le format d'entrée.

## 9. Mesurer la citabilité

**Côté Google**, une console officielle existe depuis le 2026-08-31 : rapport de performances IA générative, part d'impressions et Insights dans Search Console — mode d'emploi dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Regles_Google_IA_Recherche|Règles Google IA]] § 4. **Pour les autres moteurs**, il n'existe toujours pas de console : la mesure y reste **manuelle, échantillonnée et datée**.

Protocole :

1. Figer une liste de **15 à 30 prompts d'achat** représentatifs de la niche, formulés comme un client les poserait (« quelle <produit> choisir pour <cas> », « alternative à <concurrent> », « est-ce que <produit> <contrainte> »).
2. Interroger périodiquement chaque moteur avec **la même liste**, sans variation de formulation.
3. Relever pour chaque prompt : sommes-nous cités (oui/non), quelles sources sont citées, quelle formulation est reprise, depuis quelle page.
4. Dater le relevé et consigner dans le wiki.
5. Ne jamais extrapoler d'un relevé unique : les réponses génératives varient d'une exécution à l'autre. **Un relevé est un échantillon daté, pas une position.**

Outillage complémentaire : MCP `ubersuggest` (`brand_visibility_overview`, `brand_prompts`, `brand_config`) donne une lecture instrumentée de la visibilité de marque dans les réponses IA. À croiser avec le relevé manuel — un chiffre d'outil n'est pas une vérité, et se reprend toujours avec sa date.

**Le relevé cesse d'être purement introspectif.** Depuis le 2026-08-15, la même liste de prompts sert aussi à compter les citations **des concurrents suivis** : la citation IA est devenue une métrique de veille au même rang que la position organique, et elle se relève à la même fréquence — règle et périmètre dans [[01_CERVEAU_INTENTION_ET_VEILLE/Veille_Concurrentielle/Veille_Semantique_Concurrents|Veille sémantique concurrents]] § 1. Deux instruments existent désormais pour cette lecture, le relevé manuel ci-dessus et un panneau d'outil qui compte par moteur et par page citée ; le premier reste la référence, le second sert à ordonner. Ce qui ne change pas : rien de ce qui circule sur l'effondrement de trafic attendu de cette surface n'entre dans une décision de ce fichier, et notre règle de longueur porte toujours sur le **passage** de 40 à 90 mots, jamais sur l'article qui le contient.

## 10. Checklist d'audit GEO

**Extractibilité**
- [ ] Chaque page cible a au moins un passage autoportant de 40-90 mots qui passe le test de l'extraction (§2).
- [ ] Les H2/H3 sont formulés comme les questions réellement posées.
- [ ] La réponse précède l'argumentation ; aucun préambule avant la première information.
- [ ] Les entités sont nommées en toutes lettres dans les passages (marque, produit, matière, unité).

**Factualité**
- [ ] Toute spécification est chiffrée, unitée, datée, et adossée à une pièce justificative.
- [ ] Délais, prix TTC, conditions de retour (14 j UE) et de livraison figurent en clair et sont exacts.
- [ ] Aucune allégation invérifiable sur la page, dans le title ou dans le balisage.

**Balisage**
- [ ] `Product` + `Offer` valides sur chaque produit, cohérents au centime avec l'affichage.
- [ ] `AggregateRating` / `Review` **absents** tant qu'il n'y a pas d'avis réels affichés.
- [ ] `FAQPage` construit sur des questions réellement posées.
- [ ] `Organization` (avec `sameAs` réels) et `BreadcrumbList` posés et validés.

**Accès machine**
- [ ] Le contenu critique est présent dans le HTML servi, sans dépendance à une application JS.
- [ ] `robots.txt` écrit à partir de la documentation officielle en vigueur ; décision explicite par agent, notée avec sa raison.
- [ ] `llms.txt` : optionnel, sans effet sur Google ; à poser seulement pour les autres moteurs, jamais bloquant.
- [ ] Sitemap propre, aucune page utile en `noindex`, temps de réponse serveur sain.

**Entité**
- [ ] Une seule orthographe de marque partout ; NAP identique sur toutes les surfaces.
- [ ] Page « À propos » factuelle et datée ; mentions légales complètes.
- [ ] Auteur réel nommé, page auteur factuelle.

**Mesure**
- [ ] Liste de prompts figée, premier relevé effectué et daté, consigné dans le wiki.

## 11. Anti-patterns

1. **Fabriquer de la preuve pour devenir citable** — la faute centrale du GEO (§8).
2. **Écrire pour le moteur au détriment du lecteur** : une page hachée en blocs sans lien logique devient illisible pour l'humain, donc invendeuse.
3. **Traiter GEO comme un canal séparé du SEO.** Même page, même passe, mêmes données ; ce sont deux exigences sur un seul contenu.
4. **Miser sur `llms.txt`** comme si c'était un standard établi — Google Search ne le lit pas.
5. **Écrire un `robots.txt` de mémoire** et bloquer par erreur un agent utile — ou n'en bloquer aucun en croyant l'avoir fait.
6. **Publier une donnée « en ordre de grandeur »** faute d'avoir vérifié.
7. **Extrapoler d'un seul relevé** de citation, alors que les réponses varient à chaque exécution.
8. **Balisage décoratif** qui décrit autre chose que la page affichée.
9. **Comparatif à sens unique** où le concurrent perd sur des critères non mesurés.
10. **Prétendre à l'expertise sans auteur réel** derrière le contenu.

## 12. Definition of done

- [ ] La checklist d'audit du §10 est remplie, chaque case cochée reposant sur une vérification faite, pas supposée.
- [ ] Chaque page cible de la carte de mots-clés a été relue au test de l'extraction et corrigée si besoin.
- [ ] Toutes les données publiées sont adossées à une pièce (fournisseur, transporteur, CGV) — liste des pièces jointe à l'audit.
- [ ] Zéro avis, note, chiffre, urgence ou comparatif fabriqué : vérifié page par page et dans le JSON-LD.
- [ ] Le `robots.txt` est écrit, daté, et la décision par agent est justifiée en une ligne (`llms.txt` optionnel).
- [ ] La checklist « Google IA » de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Regles_Google_IA_Recherche|Règles Google IA]] § 6 est cochée.
- [ ] La liste de prompts de mesure est figée et le premier relevé est consigné dans le wiki avec sa date.
- [ ] `Niches/<niche>/GEO — Audit citabilité.md` écrit ; le volet SEO/GEO du SHIP GATE est prêt à être remis.
