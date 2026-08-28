---
type: gabarit
title: Stratégie générale — objectifs, capacité, critères d'arrêt
cerveau: MERE
updated: 2026-08-08
tags: [strategie, objectifs, capacite, criteres-arret]
---

# 🎯 Stratégie générale

> **Mission.** Fixer, hors de toute pression d'actualité, les objectifs chiffrés, les marchés couverts, la capacité de production et surtout les **critères d'arrêt d'une niche — définis avant le lancement**, jamais pendant. Ce fichier existe pour que les décisions difficiles soient prises à froid.
> **Entrées** : marges réelles du catalogue consolidé, temps réellement passé par étape, trésorerie disponible, décisions de Raji.
> **Sorties** : seuils opposables à chaque niche (continuer, itérer, tuer), plafond de niches en parallèle, calendrier de revue. Les gates de publication restent portés par [[00_CERVEAU_MERE/05_SHIP GATE]].
> **Hub du cerveau** : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 1. Objectifs

Aucun chiffre n'est repris d'un modèle extérieur : les seuils descendent des marges réelles du catalogue et de la trésorerie disponible. Tout objectif est daté et mesurable, sinon c'est une intention.

| Horizon | Chiffre d'affaires TTC | Marge brute cible | Nombre de stores en ligne | Nombre de niches testées | Trésorerie engagée max | Statut |
|---|---|---|---|---|---|---|
| `<mois M+3>` | `<… €>` | `<… %>` | `<…>` | `<…>` | `<… €>` | À REMPLIR |
| `<mois M+6>` | `<… €>` | `<… %>` | `<…>` | `<…>` | `<… €>` | À REMPLIR |
| `<mois M+12>` | `<… €>` | `<… %>` | `<…>` | `<…>` | `<… €>` | À REMPLIR |

| Paramètre structurant | Valeur | D'où il vient |
|---|---|---|
| Marge brute minimale acceptable par produit | `<… %>` | catalogue consolidé, jamais un standard lu ailleurs |
| Panier moyen visé | `<… € TTC>` | ventes réelles ou, à défaut, marqué `hypothèse` |
| Coût d'acquisition maximum par commande (CPA plafond) | `<… €>` | formule §5 |
| Part de marge conservée après acquisition | `<… %>` | décision Raji |
| Budget de test par niche (plafond ferme) | `<… €>` | trésorerie, pas espoir |

> [!warning] Objectif non mesurable = objectif absent
> « Augmenter les ventes », « percer sur une niche » ne sont pas des objectifs. Un objectif porte un chiffre, une date et une source de mesure identifiée (admin Shopify, analytics, relevé bancaire).

### 1 bis. Plancher de trésorerie — pourquoi sous-capitalisé signifie perdu d'avance

Point structurant venu d'une source externe (`wiki/sources/2026-08-12-guide-rayecom-free-debutant` §1.B) `asserted`, à confronter aux chiffres réels de Raji avant d'être adopté.

**Le mécanisme, lui, n'est pas discutable : on avance avant d'encaisser.** Publicité, produit et livraison sortent de la trésorerie avant le premier euro entrant, et le décalage va de quelques jours à plusieurs semaines selon le processeur de paiement (voir `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Compte_Shopify_et_Paiements` §4).

| Trésorerie disponible | Ce que la source dit possible |
|---|---|
| **< 3 000 €** | ne pas lancer d'acquisition payante. Économiser d'abord |
| **3 000 – 5 000 €** | tests sérieux, premiers produits rentables visés |
| **5 000 – 15 000 €** | itérer et scaler sans contrainte de trésorerie |
| **> 15 000 €** | plusieurs marchés simultanés |

> [!important] L'argument qui compte n'est pas le seuil, c'est la qualité de décision
> Un lancement sous-capitalisé échoue rarement parce que la méthode est mauvaise. Il échoue parce qu'on n'a **pas les moyens d'aller au bout des tests**, et parce que le stress biaise l'arbitrage : on coupe un produit qui n'avait pas encore de données, on prolonge un produit qu'on aurait dû tuer. Le budget n'achète pas des ventes, il achète **le droit de décider froidement** — ce que `05_SHIP GATE` et les critères d'arrêt §4 supposent.

**À trancher par Raji** : le plancher réel, et le **plafond ferme de test par niche** du tableau §1. Ces deux chiffres commandent tout le reste — sans eux, aucun critère d'arrêt n'est opposable.

### 1 ter. Modèle de croissance — dupliquer plutôt que diversifier

Toujours `asserted`, même source (§1.C) :

- **La niche se dessine à partir du produit gagnant**, pas l'inverse. On identifie d'abord un produit à traction, puis on construit l'identité et le catalogue autour. C'est cohérent avec l'ordre du pipeline : validation produit (étapes 0-1) **avant** marque et persona (étape 2).
- **Un seul produit ne tient pas.** « Un produit qui scale à 10 000 €/jour peut s'essouffler en quelques semaines » — aucun produit ne dure indéfiniment.
- **La stabilité vient de la duplication, pas de la diversification** : un modèle validé sur un marché se rejoue sur des marchés voisins, mêmes créas adaptées, même produit, même structure.

> [!warning] Ce que la duplication implique ici, et que la source ne dit pas
> Chaque marché supplémentaire ajoute une entité de conformité complète : TVA du pays, traduction **intégrale** des pages légales, délai réellement tenable vers cette destination, SAV dans la langue. Dupliquer une boutique n'est pas dupliquer un fichier. Le plafond de niches en parallèle du §3 doit intégrer ce coût, sinon la duplication produit des stores non conformes plus vite qu'elle ne produit du chiffre.

### 1 quater. Doctrine d'entrée sur une niche — décision Raji du 2026-08-28

Valable pour **toutes** les niches, sans exception :

- **On n'arrive jamais « pareil en mieux » : on arrive avec une différenciation ÉMOTIONNELLE.** Le produit peut être générique, l'angle ne l'est pas. La différenciation se construit à l'étape 2b (persona + angle, cerveau CRÉATION) et s'appuie sur une analyse de ce qui fonctionne déjà **sur tous les pays** (pas seulement la France) — on identifie les mécaniques gagnantes à l'étranger et on les rejoue, filtrées par le gate.
- **La page d'accueil porte une promesse forte et simple à comprendre** — une phrase, comprise en 3 secondes par le persona, dérivée de l'angle du BRIEF §3. Pas de promesse → pas de home. La promesse respecte le gate (tenable, constatée, jamais embellie).
- Corollaire copy : sur les pages produit, les bullets de la buy box sont émotionnels (problème → solution), jamais des specs — règle détaillée dans `02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)`.

Ordre imposé par cette doctrine dans le pipeline : **sourcing constaté → analyse marché internationale (ce qui marche, tous pays) → persona + angle → offre → copy/design.** L'émotion s'écrit après le persona, jamais avant.

## 2. Marchés géographiques

| Marché | Statut | Langue du store | Devise | TVA appliquée | Transporteur / délai | Contraintes spécifiques |
|---|---|---|---|---|---|---|
| France | `<principal / secondaire / hors périmètre>` | français | EUR | `<taux et régime à confirmer>` | `<…>` | prix **TTC** affichés · rétractation **14 j** · mentions légales · CGV · RGPD (bannière cookies conforme, politique de confidentialité) · médiateur de la consommation à désigner |
| `<autre pays UE>` | `<…>` | `<…>` | EUR | `<régime OSS ou seuil de vente à distance à confirmer>` | `<…>` | mêmes droits consommateurs UE · traduction complète des pages légales, pas seulement de la vitrine |
| `<hors UE>` | `<…>` | `<…>` | `<…>` | `<…>` | `<…>` | droits de douane et taxes à l'import annoncés avant achat · délai souvent > 30 j → vérifier la compatibilité avec le plafond de délai |

Règles fixes, indépendantes du marché :

- Un marché n'est ouvert que si le **délai réel** vers ce pays reste ≤ 30 jours et que les pages légales y sont conformes et lisibles dans la langue locale.
- Frais de port et taxes annoncés **avant** le checkout.
- Publicité : allégations santé et finance encadrées par les politiques Meta et Google ; transparence publicitaire (DSA) — toute annonce reste identifiable comme telle.

## 3. Capacité de production

La capacité se mesure en travail réellement disponible, pas en ambition. Le dépassement du plafond ne produit pas plus de stores : il produit des stores bâclés qui échouent au gate.

| Paramètre | Valeur | Notes |
|---|---|---|
| Niches en construction simultanément (plafond ferme) | `<…>` | limite d'encours ; au-delà, une niche attend qu'une place se libère |
| Stores en ligne suivis simultanément | `<…>` | un store en ligne consomme du temps de suivi, pas seulement du temps de build |
| Heures réellement disponibles par semaine | `<…>` | mesurées sur 2 semaines avant d'être inscrites |
| Durée moyenne constatée d'une passe complète de pipeline | `<… j>` | à remplir après le premier store, `hypothèse` avant |
| Goulot d'étranglement identifié | `<sourcing / images / validation Raji / …>` | à réévaluer à chaque revue mensuelle |
| Règle de file d'attente | `<premier entré / priorité à la marge attendue>` | décision Raji, appliquée sans exception |

> [!danger] Règle d'encours
> Ouvrir une niche supplémentaire pendant qu'une autre est bloquée ne débloque rien : cela double le nombre de choses inachevées. Une place ne se libère que lorsqu'une niche passe en ligne ou est arrêtée.

## 4. Critères d'arrêt d'une niche — définis AVANT le lancement

> [!danger] Règle d'antériorité
> Les seuils ci-dessous se remplissent **avant** la première dépense publicitaire de la niche, et se copient dans la fiche de la niche. Un seuil modifié après coup pour justifier de continuer n'est plus un critère : c'est un attachement. Toute modification en cours de test est datée et motivée par une donnée nouvelle, pas par un ressenti.

### a. Fenêtre minimale avant toute décision

Une décision prise sur trop peu de données est un tirage au sort. Aucune décision d'arrêt ou d'accélération avant d'avoir atteint **les deux** seuils :

| Condition | Seuil | Notes |
|---|---|---|
| Budget réellement dépensé sur la niche | `<… €>` | à calibrer sur le CPA plafond §5, pas sur une durée seule |
| Volume de trafic qualifié reçu | `<… sessions>` ou `<… clics>` | un test sans volume ne prouve rien, même après plusieurs semaines |
| Durée écoulée | `<… jours>` | condition nécessaire, jamais suffisante |

### b. Grille de décision

| Métrique | Source de mesure | Seuil ARRÊT | Seuil ITÉRER | Seuil ACCÉLÉRER |
|---|---|---|---|---|
| Ventes sur la fenêtre de test | admin Shopify | `<…>` | `<…>` | `<…>` |
| Taux de conversion visiteur → commande | analytics Shopify | `<… %>` | `<… %>` | `<… %>` |
| Coût d'acquisition par commande | régie publicitaire + Shopify | `> CPA plafond` | `<…>` | `<…>` |
| Marge nette par commande après acquisition | calcul §5 | `< 0` durablement | `<…>` | `<…>` |
| Taux d'ajout au panier | analytics | `<… %>` | `<… %>` | `<… %>` |
| Taux de retour / réclamation | SAV | `> <… %>` | `<…>` | `<…>` |
| Fiabilité fournisseur (délai constaté) | commandes réelles | `> 30 j` ou promesse non tenue | `<…>` | `<…>` |
| Trafic organique après `<… mois>` | Search Console | `<…>` | `<…>` | `<…>` |

### c. Motifs d'arrêt immédiat (sans attendre la fenêtre)

| Motif | Décision |
|---|---|
| Non-conformité au gate religieux impossible à corriger (produit illicite, contrefaçon, images non conformes sans alternative) | arrêt immédiat, [[00_CERVEAU_MERE/04_Conformité HALAL]] |
| Impossibilité de tenir un délai ≤ 30 jours | arrêt ou changement de fournisseur avant toute publicité |
| Marge brute réelle sous le minimum acceptable après recalcul complet du COGS | arrêt, le volume ne rattrape pas une marge négative |
| Obligation légale intenable (produit réglementé, allégation nécessaire mais interdite) | arrêt |
| Fournisseur unique devenu injoignable ou en rupture prolongée | passage des SKU en `test`, store en pause |

### d. Que signifie « arrêter »

| Action | Détail |
|---|---|
| Publicité coupée | immédiatement, avant toute autre opération |
| Commandes en cours | honorées jusqu'au bout, délais et remboursements respectés — l'arrêt commercial ne libère d'aucun engagement |
| Store | mis hors ligne ou laissé en vitrine passive selon `<décision>` |
| Trace écrite | raison chiffrée de l'arrêt consignée dans la fiche de la niche et dans le journal de sessions |
| Réouverture | interdite sans **donnée nouvelle** (nouveau fournisseur, nouveau prix d'achat, nouvel angle validé) — jamais sur une simple envie de réessayer |

## 5. Seuils économiques — formules de référence

Ces formules ne contiennent aucun chiffre : elles se nourrissent des marges réelles du catalogue consolidé.

| Grandeur | Formule | Usage |
|---|---|---|
| Marge brute par commande `M` | `Prix HT − COGS` | base de tout seuil |
| CPA au point mort | `= M` | au-dessus, chaque vente coûte de l'argent |
| CPA plafond opérationnel | `M × (1 − part de marge conservée)` | seuil réellement utilisé en pilotage |
| ROAS au point mort | `1 ÷ (M ÷ Prix HT)` | à convertir en objectif de régie |
| Budget de test d'une niche | `CPA plafond × <nombre de commandes jugé nécessaire pour conclure>` | plafond ferme §1 |
| Point mort mensuel | `charges fixes ÷ M` | nombre de commandes à atteindre chaque mois |

> [!note] Ordres de grandeur externes
> Les repères de marge, de conversion ou de ROAS lus dans des contenus tiers sont des **repères à vérifier**, jamais des faits opposables. Seuls les chiffres issus des stores et des factures de la marque servent de seuil.

## 6. Horizon de décision

Chaque décision a sa fenêtre. Une décision prise hors de sa fenêtre est presque toujours une réaction émotionnelle à une variation normale.

| Fréquence | Ce qui se décide | Ce qui ne se décide PAS |
|---|---|---|
| Quotidien | corrections d'exécution (bug, rupture, réponse SAV, coupure d'une annonce non conforme) | arrêt d'une niche, changement de prix, changement d'angle |
| Hebdomadaire | ajustement des créas et des budgets à l'intérieur du plafond, priorisation de la file d'attente | objectifs, structure de l'offre |
| Mensuel | grille de revue §7 : arrêt / itération / accélération, ouverture d'une nouvelle niche, révision des prix | objectifs annuels, marchés |
| Trimestriel | objectifs §1, marchés §2, capacité §3, révision des seuils §4 | — |

## 7. Grille de revue mensuelle

Bloc à dupliquer et à dater à chaque revue.

```markdown
## Revue <YYYY-MM>

### 1. Chiffres du mois (source : admin Shopify, régie, relevé bancaire)
| Indicateur | Valeur | vs mois précédent | vs objectif §1 |
|---|---|---|---|
| CA TTC | <…> | <…> | <…> |
| Marge brute € / % | <…> | <…> | <…> |
| Dépense publicitaire | <…> | <…> | <…> |
| CPA moyen | <…> | <…> | <…> |
| Marge nette après acquisition | <…> | <…> | <…> |
| Commandes | <…> | <…> | <…> |
| Taux de retour / réclamation | <…> | <…> | <…> |
| Délai moyen réellement constaté | <… j> | <…> | plafond 30 j : <tenu / non tenu> |

### 2. Revue niche par niche
| Niche | Étape | Fenêtre §4.a atteinte ? | Verdict (ARRÊT / ITÉRER / ACCÉLÉRER) | Motif chiffré |
|---|---|---|---|---|
| <…> | <…> | <oui/non> | <…> | <…> |

### 3. Conformité du mois
- [ ] Aucun délai annoncé dépassé ; tout dépassement listé avec la mesure prise
- [ ] Aucun chiffre, avis ou témoignage non sourcé publié
- [ ] Aucune urgence ou rareté non adossée à un fait réel
- [ ] Images et créas conformes (zéro visage d'homme, aucune femme)
- [ ] Pages légales à jour sur tous les stores (mentions, CGV, rétractation 14 j, confidentialité, cookies)

### 4. Capacité
| Question | Réponse |
|---|---|
| Plafond d'encours respecté ? | <oui/non — si non, ce qui a été mis en attente> |
| Goulot du mois | <…> |
| Heures réellement disponibles vs prévues | <…> |

### 5. Décisions prises (avec date d'effet)
1. <…>

### 6. Seuils à réviser (avec la donnée nouvelle qui le justifie)
1. <…>
```

## 8. Anti-patterns

1. **Critère d'arrêt écrit après le lancement** — le seuil s'adapte alors au résultat qu'on espère. Les seuils du §4 se figent avant la première dépense.
2. **Seuil déplacé « juste cette fois »** — sans donnée nouvelle, c'est un renoncement à décider. Toute modification est datée et motivée.
3. **Décision sur trop peu de volume** — arrêter ou accélérer avant les seuils §4.a revient à interpréter du bruit.
4. **Seuil importé de l'extérieur** — un taux de conversion ou un ROAS lu quelque part n'est pas un fait de la marque, seulement un repère à vérifier.
5. **Marge calculée sur un COGS incomplet** — port, frais de paiement et emballage oubliés : la niche paraît rentable et ne l'est pas.
6. **Ouvrir une niche pour fuir une niche bloquée** — l'encours double, rien n'avance ; le plafond §3 existe pour cela.
7. **Arrêt commercial confondu avec arrêt des obligations** — les commandes en cours restent dues, livrées ou remboursées dans les délais annoncés.
8. **Revue mensuelle sans décision** — une revue qui ne produit ni arrêt, ni itération, ni accélération n'est qu'un rapport.
9. **Objectif sans source de mesure** — impossible à contredire, donc impossible à piloter.
10. **Marché ouvert avant vérification du délai et des pages légales locales** — le plafond de 30 jours et la conformité priment sur l'opportunité commerciale.

## 9. Definition of done

- [ ] §1 : objectifs à 3, 6 et 12 mois chiffrés et datés, chacun avec sa source de mesure identifiée.
- [ ] §1 : marge brute minimale acceptable et CPA plafond renseignés, dérivés des marges réelles du catalogue.
- [ ] §2 : chaque marché ouvert a un délai vérifié ≤ 30 jours, un régime de TVA confirmé et des pages légales conformes dans sa langue.
- [ ] §3 : plafond d'encours fixé en nombre de niches, et respecté au moment de la lecture.
- [ ] §4 : grille de décision remplie **avant** la première dépense publicitaire de chaque niche, et recopiée dans la fiche de la niche.
- [ ] §4.a : fenêtre minimale (budget + volume + durée) définie, aucune décision d'arrêt prise avant qu'elle soit atteinte.
- [ ] §4.c : motifs d'arrêt immédiat connus et appliqués sans délai de réflexion.
- [ ] §5 : formules utilisées telles quelles, aucun seuil externe traité comme un fait.
- [ ] §7 : revue du mois écoulé réalisée, datée, et close par au moins une décision explicite par niche.
- [ ] Aucune niche arrêtée sans raison chiffrée consignée ; aucune niche rouverte sans donnée nouvelle.
- [ ] `updated` en frontmatter à la date de la dernière modification réelle.
