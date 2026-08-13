---
type: journal
title: Journal sessions
updated: 2026-07-07
tags: [ecom, journal]
---

# 📜 Journal sessions

> Append-only. Une entrée par session de travail : date, ce qui a été fait, décisions, prochaine étape.

## [2026-08-11] — Marque par niche, GMC, optimisation du graph

- **Décision structurante : une niche = une marque = un store.** Abandon du modèle marque ombrelle.
  - `00_CERVEAU_MERE/01_Identite_Marque.md` → `01_Constantes_Operateur.md` : ne garde que la couche opérateur (entité juridique, refus non négociables, planchers de service, constantes exécutables). Tout ce qui relève d'une marque en sort.
  - Nouveau `02_CERVEAU_CREATION_ET_CONVERSION/marque.md` : méthode de construction d'identité **par niche** — naming et antériorité, mission étroite, 4 tests de valeur, test de substitution du positionnement, grille de voix, promesse.
  - `BRIEF NICHE` gagne un **§ 0 Marque**. Aucun second artefact par niche : la règle « le BRIEF est le seul artefact liable d'un cerveau à l'autre » tient.
  - Duplication résolue au passage : la tonalité de voix vivait déjà par niche dans `Charte_Editoriale` et était recopiée dans le Cerveau Mère.
- **Google Merchant Center promu en méthode propre** (`01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit.md`) : condition d'existence de toute l'acquisition Google, pas un réglage de campagne. Ordre de mise en place en 8 étapes, 7 pages exigées, règle du **délai décomposé**, champs du flux, motifs de suspension, fiches gratuites. Le §4 de `Structures_Campagnes_Google` est réduit à un pointeur — zéro duplication.
- **Contexte opérateur acté** : pas encore de société (live bloqué au SHIP GATE, tout l'amont faisable) · **dropshipping** (délai à constater par commande test, jamais déclaré) · **Google d'abord, Meta ensuite** · deux formations à ingérer sur ces deux canaux.
- **Graph** : discipline de liens étendue aux index (règle 6), 62 wikilinks dégradés, intra-lobe 68 % → 81 %, 0 orphelin, 0 lien cassé. `graph_audit.py` et `delink.py` corrigés sur 4 angles morts. 6 pages wiki créées depuis les candidats écartés à la 1re passe d'ingest.
- **Passe de rangement (audit fichier par fichier, contre la topologie de référence)** :
  - **Collision de nom corrigée** : `Google Merchant Center.md` existait en cerveau 01 **et** en `wiki/entities/`. Obsidian résolvait `[[Google Merchant Center]]` vers le fichier cerveau, ce qui avait détaché l'entité wiki de son index. Le fichier cerveau devient `Merchant_Center_et_Flux_Produit.md`. **Règle qui en découle : un fichier de cerveau ne porte jamais le nom d'une page wiki.**
  - **`wiki/index` raccroché à l'étoile centrale** — le lobe le plus lourd (51 % du degré) ne touchait pas l'orchestrateur. Étoile désormais complète : 6/6 hubs.
  - **`_Systeme` devient un vrai lobe** : nouveau hub `_Systeme/00_Outillage.md` avec son test d'appartenance (« quel cerveau s'en sert ? »), les 3 recettes reliées entre elles.
  - **`Niche — index (template)` déplacé** de `_Systeme/` vers `04_CERVEAU_NICHE_ET_SOURCING/` — c'est le cerveau qui ouvre les niches qui s'en sert. Il y était feuille isolée, il est maintenant relié à son hub.
  - **3 gabarits wiki reliés à `wiki/index`** (ils ne pendaient que depuis `_SCHEMA`).
  - Résultat : anomalies 33 → 20, **0 orphelin, 0 fichier détaché de son hub**, intra-lobe 81 % → 85 %. Les 20 restantes sont des franchissements assumés (BRIEF NICHE = artefact partagé, fichiers racine = index, `raw/` = sources indépendantes).
  - Vérifié au passage : **l'orchestrateur n'était pas isolé** — degré 14, relié aux 5 hubs et aux 5 fichiers du Cerveau Mère. C'est le nœud le plus sain du vault.
- **L'étoile devient une roue** (diagnostic fait sur capture réelle du graph) : l'étoile centrale était **pure** — 6 rayons vers l'orchestrateur, **zéro arête hub↔hub**. Chaque cerveau pendait au bout d'un seul ressort, d'où le cerveau INTENTION projeté à l'écart et les lobes étirés en longue chaîne au lieu d'une constellation compacte.
  - **Anneau de relais posé** : chaque hub déclare son amont et son aval dans le pipeline — `04 → 02 → 03 → 01 → 05 → wiki/index → 04`. Le cycle est réel, la boucle de feedback referme le wiki sur la niche suivante. Arêtes hub↔hub : 6 → **12**, chaque hub à degré-hub 3.
  - **Règle 3 de CLAUDE.md réécrite** : un hub lie l'orchestrateur (le rayon) **et** ses voisins de pipeline (l'anneau). Rayons + anneau = une roue, pas une étoile.
  - **Incohérence d'outillage corrigée** : `graph_audit.py` comptait l'anneau comme 8 violations alors que `delink.py` l'autorisait depuis toujours. Les deux outils partagent maintenant la même définition de hub.
  - **Forces du graph** : `centerStrength` 0 → **0,518** (c'est ce qui étalait tout sur la largeur du canvas) et `repelStrength` 19,2 → **12,4**.
  - Coût assumé : intra-lobe 85 % → 83 %, Q +0,551 → +0,540. Six arêtes inter-lobes en échange d'une topologie qui tient et d'une information vraie (qui passe le relais à qui).
- **Pipeline remis en cohérence** — le BRIEF avait gagné un § 0 Marque et le vault une méthode GMC, mais ni `📖 PLAYBOOK` ni la table de routage de l'orchestrateur ne les connaissaient : une session suivant le PLAYBOOK aurait sauté les deux. Sous-étapes créées sans renumérotation (qui aurait cassé les statuts DASHBOARD et la Base) : **2a marque / 2b persona** et **7a SEO / 7b Merchant Center**. Routage orchestrateur complété des deux entrées correspondantes.
- **Cerveau TECHNIQUE expertisé sur le Liquid.** Constat : le cerveau invoquait `shopify-plugin:shopify-liquid` à 5 endroits sans posséder **aucune** doctrine Liquid — il déléguait à un skill sans savoir quoi lui demander. Deux skills installés (`benjaminsehl/liquid-skills` : `shopify-liquid-themes`, `liquid-theme-a11y`) et nouveau fichier `03_.../Configuration_Shopify/Code_Theme_Liquid.md`. Choix éditorial : **ne pas dupliquer la syntaxe Liquid** (les skills la portent) mais écrire l'intersection Liquid × contraintes du vault — notamment §4 « où le mensonge s'écrit physiquement en code » qui donne à chaque interdit du gate HALAL sa forme concrète en `.liquid` (compteur `setInterval`, `{% assign stock = 7 %}`, `compare_at_price` fictif, metafield d'avis peuplé à la main) et la contre-mesure licite.
- **Deux décisions ouvertes tranchées.**
  - **Conformité aux plateformes** — le vault ne portait de règle que sur Shopify. Nouveau `00_CERVEAU_MERE/01_Constantes_Operateur` § 2 bis, étendu à toutes les régies et places de marché. Test retenu, volontairement symétrique de celui du gate client : **« est-ce que je le ferais si la plateforme me regardait le faire ? »** Ligne posée : optimiser dans les règles est licite, contourner un contrôle est refusé — donc utiliser normalement un compte neuf reste licite (un compte réellement utilisé *est* un compte réel), mais BM loués, filtres anti-détection de duplication, proxies de masquage et réouverture après suspension sont refusés. Argument doublé : c'est une tromperie **et** un pari sur la durée de vie du compte, or un bannissement publicitaire coûte le canal d'acquisition entier, sans préavis. La qualification religieuse reste à Raji — les deux lectures aboutissent au même refus.
  - **Révision le jour même, sur retour de Raji.** La première version rangeait sous un même « refusé » des choses de nature différente — c'était faux. Deux points de fait : l'application des règles publicitaires est **automatisée**, les faux positifs sont fréquents et le recours souvent inexistant ; et un proxy ou un VPN **ne ment à personne**. Se prémunir contre une sanction arbitraire est de la **continuité d'activité**, pas du contournement. § 2 bis réécrit sur **trois axes** au lieu d'un verdict unique : (1) envers le client → veto du gate, inchangé ; (2) bien d'autrui → refusé, indépendamment de toute plateforme ; (3) envers la plateforme → **arbitrage de risque, décision de Raji**. Conséquences : proxies, comptes et accès de secours, structures multi-comptes et chauffage de compte sont **libres** — les accès de secours sont même recommandés ; BM loué et réouverture après suspension deviennent des **risques assumés et documentés**, pas des interdits. Le filtre anti-duplication reste refusé mais **pour le bon motif** : le problème est le matériau (la vidéo d'un concurrent), pas le filtre — sur sa propre vidéo il ne pose aucun problème. Seul le *cloaking* bascule sur l'axe 1, parce que c'est l'acheteur qui est trompé. Ajout d'une consigne positive : prévoir la panne (domaine et pixel en propre, créas et audiences exportées, canal secondaire) plutôt que l'espérer absente.
  - **Rétention : pas de 6ᵉ cerveau, décision datée.** Le rattachement d'email/SMS à META est imparfait (écrire à une liste qu'on possède n'est pas de l'interruption) et reste assumé. Motif : **aucun store n'est live**, la rétention n'a rien sur quoi travailler, et un cerveau coûte un hub, une place dans l'anneau, une entrée au PLAYBOOK et au routage — c'est la structure vide que la discipline de liens sert justement à éviter. Condition de graduation écrite dans le fichier et pointée depuis `CLAUDE.md` : un store live avec base réelle, **plus** deux critères sur trois (part mesurée du CA · besoin de métriques propres LTV/réachat/attrition · sujet dépassant trois fichiers). La question n'est pas close, elle est datée.
- **Prochaine étape : les 4 chiffres de `03_Strategie_Generale`** (trésorerie engageable, plafond de test par niche, heures/semaine, marge brute minimale), puis ingestion des deux formations, une à la fois.

## [2026-07-07] — Naissance du système

- Création du vault **Ecom Brain** (cloné de la méthode Vinted, adapté Shopify full-auto).
- Décisions fondatrices (session de conception avec Raji) :
  - **Plateforme : Shopify** (MCP officiel connecté = full-auto sans risque ToS).
  - **Modèle : 1 store par niche** → le système est une USINE, pipeline re-jouable.
  - **Rôle des cerveaux : exécutent** (full-auto, validation Raji avant live uniquement — mode brouillon).
  - **« Optimisé 100 % » = les 4** : CRO, SEO, Perf, Brand → SHIP GATE séquentiel avec HALAL en veto 0.
  - **Persona = racine, pas pair** : produit le BRIEF NICHE, les 4 autres cerveaux le consomment.
- Écrit : CLAUDE.md, PLAYBOOK, DASHBOARD, SHIP GATE, Conformité HALAL e-commerce, BRIEF NICHE template, 5 cerveaux (_Brains/), ressources (recette MCP, design tokens, carte skills), templates, wiki vide.
- **Prochaine étape : choisir la première niche** → PLAYBOOK étape 0.
