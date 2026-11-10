---
type: cours
matiere: statistiques
chapitre: 01
title: Introduction à la statistique
date_cours: 2026-09-17
source: raw/cours/statistiques/2026-09-17-cours-01-transcript.md
support_prof: raw/cours/statistiques/2026-09-17-syllabus-Q1.md
bruit_ecarte: 14
updated: 2026-09-17
tags: [etudes, statistiques]
---

# Introduction à la statistique

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant le transcript du cours et le syllabus (pages 4 à 12). Le cours 01 couvre le § I Généralités et l'entrée du § II Présentation des résultats.

## Le cours

### 1. Ce qu'est la statistique

> **Définition du syllabus.** « La statistique est une méthode scientifique destinée à recueillir des données chiffrées sur des ensembles nombreux, à les présenter, à les analyser, en vue de mieux cerner la réalité sous-jacente et de prendre des décisions en meilleure connaissance de cause. »
> ⚠️ [doute : la phrase du PDF est corrompue — « destinée à recueillirrelations causales influentes et non déterminantes des données chiffrées ». Un fragment du § I.3 s'y est inséré. La version ci-dessus est la phrase remise d'aplomb ; à faire confirmer par le prof.]

Point clé : **la statistique ne s'intéresse pas aux éléments d'un ensemble de façon individuelle, mais seulement à leurs caractéristiques globales.**

**Historique.** Les premières collectes de données — les **recensements** — existaient déjà avant J.-C. chez les Chinois, les Égyptiens et les Hébreux. La statistique moderne se développe surtout à partir du **XVIIᵉ siècle** avec le calcul des probabilités ; au **XVIIIᵉ** apparaissent des analyses plus méthodiques. Elle devient de plus en plus un **outil de prévision**.

### 2. L'exercice fait en classe (c'est le fil du cours)

Le prof a organisé la classe en **îlots de 7-8 personnes** (un peu plus de 40 étudiants). Chacun remplit un **carton anonyme** avec une série d'informations sur lui : prénom, distance domicile–école, niveau d'énergie du jour sur une échelle, prix maximum qu'il mettrait pour une paire de baskets, marque, objet qu'il emporterait sur une île, etc.

Les cartons sont ensuite **récupérés, mélangés et redistribués**. Chaque groupe pose des **questions ouvertes** pour retrouver à qui appartient le carton qu'il détient — sans jamais nommer la personne. Puis un représentant par groupe présente « son » individu en 20 secondes.

**Pourquoi cet exercice.** Il fabrique un jeu de données réel. Le prof enchaîne directement : « Imaginez, c'est un questionnaire que vous posez à des clients potentiels. Vous obtenez des prénoms, des 4 km, des niveaux d'énergie, des marques, des prix. **Qu'est-ce qu'on en fait ? Comment est-ce qu'on peut traiter cette information ?** » — c'est la question qui ouvre tout le cours.

### 3. La typologie des caractères (le cœur du cours 01)

Toute la suite du cours dépend de ce classement. **On ne peut pas calculer de moyenne ou de dispersion sur n'importe quoi.**

```
                                        ┌── DISCRÈTE  → catégories
            ┌── QUANTITATIF (un nombre) ┤
CARACTÈRE ──┤                           └── CONTINUE  → classes
            └── QUALITATIF (un libellé)
```

#### 3.1 Qualitatif vs quantitatif

Un **caractère quantitatif** est **mesuré par un nombre**. Il porte aussi le nom de **variable statistique**.

Un **caractère qualitatif** n'est **pas quantifiable** : il correspond à un **libellé**. On donne une *qualité* à ce qui est étudié, pas un chiffre.
Exemples du prof : triste / moyen / joyeux · le ressenti par rapport à un nouveau produit lancé sur le marché. « On ne sait pas vraiment quantifier la chose, on ne sait pas en faire une moyenne. Mais c'est une donnée qui est parfois importante. »
Exemples du syllabus : la couleur des yeux des étudiants de la classe.

> **Le test que donne le prof : est-ce que la moyenne a un sens ?**
> Le cas qu'il a tranché en classe — le **code postal**. Ce sont des nombres (4000 pour Liège, 1000 pour Bruxelles…), donc on croit à du quantitatif. C'est faux : **c'est qualitatif**, parce qu'on ne peut pas faire (4000 + 5000) / 2 et dire que les étudiants habitent « en moyenne » au 4500. Ce n'est pas une valeur, ça ne s'additionne pas. « Ça pourrait être A, B, C » — c'est un code, donc un libellé.

#### 3.2 Dans le quantitatif : discret vs continu

**Variable discrète** — elle ne peut **pas** prendre une infinité de valeurs dans un intervalle. On n'a pas besoin de tranches.
Exemple du prof : le **nombre d'enfants dans un ménage**, ou le nombre de frères et sœurs. « On a deux, on a trois. On ne dit pas : j'ai entre deux et cinq enfants. »
Les données discrètes se répartissent en **catégories**.

**Variable continue** — elle peut prendre une **infinité de valeurs** dans un intervalle donné.
Exemple du prof : le **salaire**. Chaque personne a un salaire au centime près, il sera différent de tous les autres, et il change chaque mois. On ne peut pas lister toutes les valeurs. Par contre on sait dire : « entre 2000 et 2500 € », « entre 2500 et 3000 € ».
Exemple du syllabus : la **taille** des étudiants.
Les données continues se répartissent en **classes** (des intervalles).

> **La logique qui fait basculer vers le continu, telle que le prof l'a expliquée.** Avec 5 personnes, les réponses brutes sont lisibles : on voit qui dépense plus, qui dépense moins. Avec **3000 clients dans une base de données**, ce n'est plus tenable. On est obligé de regrouper : ceux qui dépensent 60 € ou moins, ceux entre 60 et 100 €, etc. **Dès qu'on a des tranches, on est dans le continu.**

Catégories comme classes sont dénombrées par la variable **k** (le nombre de catégories ou de classes).
Exemple du syllabus : si les réponses varient de 0 à 6, il y a **7 catégories**.

#### 3.3 Les cas tranchés en classe

| Donnée du carton | Verdict | Pourquoi |
|---|---|---|
| **Prix max pour des baskets** | quantitatif **continu** | on pourra regrouper les réponses en tranches (moins de 60 €, de 60 à 100 €…). Les réponses données en classe allaient de ~100 à 250 € |
| **Code postal** | **qualitatif** | ce sont des nombres, mais leur moyenne n'a aucun sens : c'est un code, pas une valeur |
| **Distance domicile–école** | quantitatif **continu** | « on va reprendre tous les étudiants qui ont entre 5 et 10 km » — donc des tranches |
| **Nombre de frères/sœurs, d'enfants** | quantitatif **discret** | valeurs entières, pas de tranches |
| **Niveau d'énergie de 1 à 10** | ⚠️ voir ci-dessous | |
| **Prénom, marque, objet emporté** | **qualitatif** | des libellés |

> ⚠️ [doute sérieux : **le niveau d'énergie de 1 à 10**. Le transcript est très haché sur ce passage. On y lit d'abord « Le niveau d'énergie de 1 à 10. C'est qualitatif », puis un échange où le prof semble corriger vers le **quantitatif discret** : « tu pourrais avoir trois personnes qui ont neuf, dix personnes qui ont trois… tu n'auras pas une réponse différente par personne, c'est possible que les gens aient la même ». Cet argument est celui du **discret**. À vérifier auprès du prof : c'est exactement le genre de cas-limite qui tombe à l'examen — une échelle de notation est-elle qualitative (une qualité ordonnée) ou quantitative discrète ?]
> Repère utile : l'**énoncé 5** du syllabus (intention d'achat notée de 1 à 5) calcule des **moyennes, écarts-types et CV** sur cette échelle. Donc dans ce cours, une échelle de notation est bien **traitée comme quantitative**.

### 4. Le vocabulaire de base

Tout part d'une **question statistique**. Cette question définit la **population** et le ou les **caractères** à observer. On mène ensuite une **enquête statistique** sur cette population.

| Terme | Définition | L'exemple du cours |
|---|---|---|
| **Population** | l'ensemble comprenant **la totalité** des éléments se référant au phénomène étudié (recensement) | l'ensemble des réponses de **toute la classe** |
| **Échantillon** | l'ensemble comprenant **une partie** des éléments de la population (sondage) | **un îlot**, un groupe de 7-8 étudiants |
| **Individu** (ou unité statistique) | **un élément** de la population | un étudiant, un carton |
| **Caractère** | un **trait ou une caractéristique** de la population, l'information observée sur l'individu | « je dépenserais 250 € pour une paire de baskets » |

Exemples de populations donnés par le syllabus : la population belge au 31.12.2025 · le nombre total d'établissements industriels au 30.06.2026 · le nombre total d'étudiants inscrits en BAC1 au campus Guillemins au 15 septembre 2026. → Noter que **la date fait partie de la définition de la population**.

Exemples d'échantillons : 1.000 personnes tirées au hasard dans la population belge pour connaître les intentions de vote · 200 magasins de chaussures pour estimer le prix moyen d'une paire · 400 francophones pour estimer les taux d'écoute des radios.

> **⚠️ Piège du syllabus : la distinction population / échantillon est CONVENTIONNELLE.** « Un échantillon peut être considéré dans une situation comme une population, et inversement. » Ça dépend de la question posée, pas de la taille.

Le choix d'un caractère permet un **découpage de la population en classes disjointes et exhaustives** selon les différentes **modalités** du caractère. (*Disjointes* = un individu ne peut pas être dans deux classes ; *exhaustives* = aucun individu ne reste dehors.)

### 5. Statistique descriptive vs statistique stochastique

La distinction population / échantillon en entraîne une autre, **quant à la méthode** :

| | Objet | Ce qu'elle fait |
|---|---|---|
| **Statistique DESCRIPTIVE** | une **population** donnée | se limite à **décrire ou analyser** cette population, **sans tirer de conclusions** pour une population plus grande |
| **Statistique STOCHASTIQUE** | un **échantillon** | étudie des phénomènes à partir de l'observation d'un échantillon, et **construit des estimations sur la population** → d'où un usage abondant des **probabilités** |

La descriptive est le **passage obligé** vers la stochastique. C'est l'ordre du cours : Q1 = descriptive, Q2 = stochastique.

### 6. Les limites de la statistique

Deux limites de principe, données par le syllabus :

1. Étudiant des **ensembles non homogènes**, la statistique doit faire usage de la théorie des probabilités et **ne peut pas conduire à la certitude** : elle traduit des **normes inapplicables individuellement**. (Une moyenne ne dit rien d'un individu donné.)
2. Elle ne peut dégager de ses observations que des **associations causales influentes et non déterminantes**. (Corrélation ≠ causalité déterminante.)

## Fiche

**Statistique** = recueillir · présenter · analyser des données chiffrées sur des ensembles nombreux, pour cerner la réalité et décider. Elle regarde les **caractéristiques globales**, jamais l'individu.

**Les 4 mots de base**
- **Population** = tout l'ensemble étudié (recensement)
- **Échantillon** = une partie (sondage) — distinction **conventionnelle**
- **Individu** = un élément
- **Caractère** = le trait observé

**La typologie** (à savoir dessiner)

```
                                        ┌── DISCRÈTE  → catégories  (nbre d'enfants)
            ┌── QUANTITATIF (un nombre) ┤
CARACTÈRE ──┤                           └── CONTINUE  → classes     (salaire, taille)
            └── QUALITATIF (un libellé)                             (couleur des yeux, code postal)
```

- **k** = nombre de catégories ou de classes
- **Le test** : si la moyenne n'a aucun sens, c'est qualitatif — même si ce sont des chiffres (code postal).
- **Le test discret/continu** : peut-on lister les valeurs, ou faut-il des tranches ?

**Descriptive** (décrit une population, ne généralise pas) → passage obligé vers → **stochastique** (estime la population à partir d'un échantillon, via les probabilités).

**Deux limites** : pas de certitude, normes inapplicables individuellement · associations causales **influentes et non déterminantes**.

## À retenir par cœur

**La statistique** : « méthode scientifique destinée à recueillir des données chiffrées sur des ensembles nombreux, à les présenter, à les analyser, en vue de mieux cerner la réalité sous-jacente et de prendre des décisions en meilleure connaissance de cause. »

**Elle ne s'intéresse pas aux éléments de façon individuelle mais seulement à leurs caractéristiques globales.**

**Population** = totalité des éléments se référant au phénomène étudié. **Individu / unité statistique** = un élément de la population. **Échantillon** = une partie des éléments de la population.

**Caractère** = un trait ou une caractéristique de la population. Il découpe la population en **classes disjointes et exhaustives** selon ses **modalités**.

**Caractère quantitatif** = mesuré par un **nombre** ; s'appelle aussi **variable statistique** ; **discret** ou **continu**.
**Caractère qualitatif** = non quantifiable, correspond à un **libellé**.

**Variable continue** = peut prendre **une infinité de valeurs dans un intervalle donné**. **Discrète** = dans le cas contraire.
**Discrète → catégories. Continue → classes. k = leur nombre.**

**Variable** = un symbole (x, y…) pouvant prendre toutes les valeurs d'un ensemble donné, appelé le **domaine**.

**Statistique descriptive** = décrit ou analyse une population donnée **sans tirer de conclusions pour une population plus grande**.
**Statistique stochastique** = étudie des phénomènes **à partir d'un échantillon** et construit des **estimations sur la population** → usage abondant des probabilités.

**Les deux limites** : (1) ensembles non homogènes → probabilités → pas de certitude, normes inapplicables individuellement ; (2) seulement des **associations causales influentes et non déterminantes**.

**Dates historiques** : recensements avant J.-C. (Chinois, Égyptiens, Hébreux) · XVIIᵉ = calcul des probabilités · XVIIIᵉ = analyses méthodiques, outil de prévision.

## Questions du prof

- **PAS DE FORMULAIRE À L'EXAMEN** — dit explicitement en classe, écrit dans le syllabus. Toutes les formules du Q1 sont à connaître par cœur.
- **Note de l'UE = moyenne géométrique Q1 × Q2.**
- **Examen de janvier** : réussi = dispensé pour l'année. Le prof insiste : ne pas se dire « je le ferai en juin », la session de juin est déjà surchargée.
- Le syllabus est **à annoter et à compléter** — les corrigés y sont à trous (« Calcul – démarche », interprétations à remplir). Le remplir, c'est une partie du travail.
- Le syllabus a **très peu changé** par rapport à l'an dernier.
- **La suite du cours est donnée par une autre enseignante** ⚠️ [doute : nom brouillé — « Madame Spney » / « Madame Curban » / « Katia Ur ». À vérifier.]
- Cours participatif : le prof construit à partir de données produites par la classe. Les exemples viennent de la vie quotidienne (baskets, salaire, enfants, code postal) — ce sont ceux qu'il faut resservir.
- Le syllabus annonce qu'on est jugé sur la **complétude, l'exactitude et la précision** des réponses, et demande explicitement de **choisir le paramètre pertinent**, d'**interpréter** et d'**analyser sous l'angle marketing**. → Un calcul sans phrase d'interprétation est une réponse incomplète.
