---
type: cours
matiere: mathematiques
chapitre: 01
title: B. Fonctions — fonctions linéaires et exponentielles
date_cours: 2026-10-01
source: raw/cours/mathematiques/2026-10-01-cours-01-transcript.md
support_prof: raw/cours/mathematiques/2026-10-01-syllabus-Q1-Q2.pdf (pages 5 et 7 à 16) + raw/cours/mathematiques/2026-10-01-slides-ch4-fonctions.pdf (slides du prof, 22 diapos)
bruit_ecarte: 40
updated: 2026-10-01
tags: [etudes, mathematiques]
---

# B. Fonctions — fonctions linéaires et exponentielles

> Matière : [[06_ETUDES/mathematiques/_index]]
> Reconstitué en croisant le transcript du cours, le syllabus et les slides du prof (« Chapitre 4 : Les fonctions — Linéaires & exponentielles », Gilles Gribomont). Les slides annoncent pour les fonctions linéaires : **« Contenu réduit par rapport au syllabus »**.
> Ce cours couvre : la fin des rappels (tracé des droites, p. 5), puis la partie **B. Fonctions** (p. 7 à 14) : les deux types de fonction, la fonction linéaire et ses applications (interpolation, point mort), puis la fonction exponentielle. Le prof a fini sur l'exercice 9 de la page 16.

## Le cours

### 0. Fin des rappels : tracer les droites (exercice d, p. 5)

Le cours reprend sur la correction de l'exercice d des rappels : donner l'équation de la droite, puis la tracer.

| Énoncé | Réponse |
|---|---|
| a. coefficient angulaire −5, passe par (−3 ; 2) | y = −5x − 13 |
| b. passe par (5 ; −2) et (4 ; 4) | y = −6x + 28 |
| c. passe par (5 ; 4) et (5 ; −8) | x = 5 (droite verticale) |

Pour tracer, on choisit des points. Si on remplace x par 0, on obtient l'ordonnée à l'origine : −13 pour la droite a, 28 pour la droite b. Ces points tombent trop bas et trop haut sur le graphique. Le prof a donc tracé avec une échelle de −5 à +5 et pris d'autres points.

⚠️ [doute : la transcription de ce passage est hachée (« je l'ai laissé faire […] dans une échelle de plus 5 et −5 »). Idée retenue : choisir des points qui tiennent dans l'échelle du graphique.]

### 1. Introduction : l'exemple du centime qui double

Le prof propose un « marché » à la classe : il donne les questions de l'examen si chaque étudiant fait une donation à une association, selon cette règle :
- 1 centime le premier jour,
- 2 centimes le deuxième jour,
- 4 centimes le troisième, 8 centimes le quatrième, et ainsi de suite — **le montant double chaque jour**, pendant un mois.

Plusieurs étudiants étaient prêts à accepter. Résultat : on part d'un centime et on arrive à **plus de 10 millions d'euros**. C'est l'introduction à la **fonction exponentielle** (on retrouve le calcul au § 5.2).

⚠️ [doute : « plus de 10 millions » = le total payé sur les 30 jours (10 737 418,23 €). Le montant du **30ᵉ jour seul** est 5 368 709,12 € (réponse du syllabus, exercice 8). Le prof donne bien ce 5 368 709,12 € plus loin dans le cours.]

### 2. Généralités (syllabus p. 7)

Le prof le dit : les fonctions linéaires et exponentielles, c'est de la matière du secondaire, « rien de chinois », il ne les réinvente pas. **Le principe du cours, c'est de les appliquer à des problématiques économiques.**

**Graphique d'une fonction** (syllabus, pas commenté en classe). Le graphique d'une fonction f est l'ensemble des points du plan de coordonnées (x ; f(x)) où x ∈ dom f : tous les points du graphique ont une ordonnée y égale à l'image f(x) de leur abscisse. **L'équation du graphique de f est y = f(x).** Une courbe où une même abscisse a plusieurs images n'est pas le graphique d'une fonction : un x a **au maximum une** image.

**Croissance et décroissance** (syllabus, pas commenté en classe). Quels que soient a et b avec a < b :
- f est **croissante** sur I si f(a) < f(b) ;
- f est **décroissante** sur I si f(a) > f(b).

### 3. Les deux types de fonction

| | LINÉAIRE | EXPONENTIELLE |
|---|---|---|
| Évolution | **identique** de période en période | **de plus en plus importante** de période en période |
| Exprimée par | **une pente (m)** — la « fameuse pente » des rappels | **un %** |
| Graphique | **une droite** | **une courbe** |

**Exemple du prof : linéaire ou exponentielle ?**
- « Le chiffre d'affaires augmente de 100 € tous les ans » → **linéaire** : le CA augmente de manière stable, du même montant chaque année.
- « Le chiffre d'affaires augmente de 10 % depuis 5 ans » → **exponentielle** : c'est exprimé en %, l'évolution grandit. 100 € + 10 % = 110 € après un an ; après deux ans, ce n'est pas 110 + 10 € mais 110 + 10 % = **121 €**, et ainsi de suite.

### 4. La fonction linéaire

#### 4.1 Définition (syllabus p. 8)

> **f(x) = m·x + p**, où m et p ∈ ℝ

Son graphique est une **droite** d'équation y = m·x + p :
- **m = la pente** (le coefficient angulaire) ;
- **p = l'ordonnée à l'origine**.

Elle est strictement **croissante si m > 0**, strictement **décroissante si m < 0**.
Quand x varie d'une quantité constante Δx, y varie d'une quantité constante Δy : **m = Δy / Δx**.

**Exemple de la slide du prof** : la droite passe par (0 ; 5) et (3 ; 3). p = 5 (le point où x = 0). Avec y − y₁ = m·(x − x₁) : y − 5 = m·(x − 0).
⚠️ [doute : la slide écrit « m = 0 − 3 / 5 − 3 = −3 » et conclut Y = −3X + 5. Avec la formule du cours, m = (3 − 5) / (3 − 0) = **−2/3**, et le graphique de la même slide (points (0 ; 5), (3 ; 3), (6 ; 1)) donne bien −2/3. La slide contient une erreur de calcul : à signaler au prof. Retenir la formule, pas ce résultat.]

#### 4.2 Les deux formules à retenir

Le prof : « Ça, c'est **deux formules à retenir et à savoir appliquer** dans les fonctions linéaires. » Ce sont les deux formules des rappels.

1. **La pente** : m = (y₂ − y₁) / (x₂ − x₁) = Δy / Δx
2. **L'équation de la droite** qui passe par un point (x₁ ; y₁) avec la pente m : **y − y₁ = m·(x − x₁)**

#### 4.3 Toujours commencer par : qui est X, qui est Y ?

Première étape de tout exercice : **poser le problème**, définir X et Y.

**C'est toujours Y qui varie en fonction de X.** X, c'est la donnée qui suit son cours (souvent le temps) ; Y, c'est ce qu'on observe et qui change.
- Ce sont **les habitants qui varient en fonction des années**, pas les années qui varient en fonction des habitants. On ne passe pas de 1998 à 1999 parce qu'il y a des habitants en plus.
- C'est **la valeur de l'action qui varie en fonction du temps**. « On ne passe pas au 8 octobre parce que mon action a perdu 3 euros. »

#### 4.4 Existe-t-il une relation linéaire entre deux grandeurs ?

Question qui se pose souvent : existe-t-il une relation entre deux grandeurs x et y ? (Exemple du syllabus : x = CA d'une entreprise, y = salaire moyen versé à chaque ouvrier.)

**1ʳᵉ méthode — une série d'observations.** On dispose de n mesures (x₁ ; y₁), …, (xₙ ; yₙ). On calcule la pente entre la **première observation** et chacune des autres. **Si la pente est chaque fois la même**, les points sont alignés : ils font partie de la même droite, la relation est linéaire.

> (y₂ − y₁)/(x₂ − x₁) = (y₃ − y₁)/(x₃ − x₁) = … = (yₙ − y₁)/(xₙ − x₁)

Ces rapports sont tous égaux à la pente m. L'ordonnée à l'origine se trouve en écrivant qu'un des points vérifie l'équation : y − yᵢ = m·(x − xᵢ).
Dans la réalité, les points ne sont jamais tous alignés : la statistique cherche alors la droite qui s'en approche au mieux → la **régression linéaire** (syllabus).
Exemple du syllabus (budgets des familles américaines, prévision pour une dépense de 4 000 $) : pas corrigé en classe.

**2ᵉ méthode — la variation (m) est connue.** Si y varie d'une quantité constante Δy chaque fois que x augmente d'une quantité constante Δx, alors y varie linéairement en fonction de x, et **m = Δy / Δx**. On trouve la relation avec les deux formules.

**Exemple fait en classe (p. 9).** La population d'une commune était de 10 000 habitants en 1998. Depuis, elle s'est accrue de 500 habitants tous les deux ans. Relation entre le nombre d'habitants et l'année ? Population en 2010 ?

1. **Poser** : Y = les habitants, X = les années. Première observation : (1998 ; 10 000).
2. **Pente** : +500 habitants (Δy) pour +2 ans (Δx) → m = 500 / 2 = **250**. La population augmente de 250 habitants par an.
3. **Équation** : y − 10 000 = 250·(x − 1998) → **y = 250·(x − 1998) + 10 000**.
   On **ne distribue pas** le 250 sur le 1998 : **1998 est une date**.
4. **Population en 2010** : on remplace x par 2010 → 2010 − 1998 = 12 ans → y = 12 × 250 + 10 000 = **13 000 habitants**.

**Deuxième possibilité, « plus propre mathématiquement »** : poser que **1998 → x = 0**. Alors 10 000 est l'ordonnée à l'origine et **y = 250x + 10 000**. En 2010, x vaut 12.
**Les deux options sont correctes**, au choix.
**Le graphique** (slide du prof ; l'énoncé demande aussi « représenter graphiquement l'évolution ») : axe X = les années (98, 00, 02 … 10), axe Y = la population en milliers (10 à 13). La droite part de (1998 ; 10 000) et monte jusqu'à (2010 ; 13 000). Comme l'axe ne part pas de 0, le prof dessine une **coupure d'axe** (deux petits traits //) près de l'origine.
Notation de la slide : X = années, Y = population, Y₀ = 10 000, X₀ = 1998.

#### 4.5 Application 1 : l'interpolation linéaire (syllabus p. 10)

On étudie la relation entre x et y, mais on ne dispose que de **deux valeurs** y₁ et y₂ pour x₁ et x₂. On veut estimer la valeur y₃ pour un x₃ différent. L'**interpolation linéaire** donne ce résultat en supposant que le point (x₃ ; y₃) est sur la droite qui passe par (x₁ ; y₁) et (x₂ ; y₂). Dit par le prof : avec des données à disposition, on peut **estimer une valeur économique à un autre moment**.

**Exemple fait en classe.** Une action vaut 150 € le 7 octobre et 125 € le 25 octobre. On suppose que sa valeur varie linéairement dans le temps. Que vaut-elle le 20 octobre ?

1. **Poser** : Y = la valeur de l'action, X = la date (le jour d'octobre). Points : (7 ; 150) et (25 ; 125).
2. **Pente** (1ʳᵉ formule) : m = (125 − 150) / (25 − 7) = −25 / 18 ≈ **−1,39**. Slide du prof : « perte journalière de 1,39 € ».
3. **Équation** (2ᵉ formule) : y − 150 = −1,39·(x − 7) → **y = −1,39·(x − 7) + 150**. Encore une fois, on ne distribue pas le 1,39 sur le 7 : **le 7 est une date**.
4. **Le 20 octobre** : on remplace x par 20 → y = −1,39 · (20 − 7) + 150 = **131,93 €**.

**Autre option** : poser **7 octobre → x = 0**. Alors **y = −1,39x + 150**, et pour le 20 octobre on remplace x par **13** (13 jours entre le 7 et le 20), **pas par 20**.

Correctif du prof (slide) : **131,93 €**, le point (20 ; 131,93) sur le graphique (X = jours, Y = valeur de l'action en €). Avec la pente exacte −25/18 gardée en calculatrice, on trouverait 131,94 €.

#### 4.6 Application 2 : point mort, pertes et profits (syllabus p. 12)

Si vous lancez votre entreprise, votre **premier objectif** est ce point au milieu du graphique : le **seuil de rentabilité**, aussi appelé **point mort** ou **break-even point** — les trois veulent dire la même chose.

**Le point mort** = la bascule entre la **zone de pertes** (à sa gauche) et la **zone de bénéfices** (à sa droite). À ce point : **zéro perte, zéro bénéfice**. Au-delà de cette quantité (et de ce chiffre d'affaires), l'entreprise génère des bénéfices ; en dessous, des pertes. Il donne à la fois **une quantité à vendre** (abscisse x\*) et **un chiffre d'affaires à atteindre** (ordonnée, en euros).

**Les quatre fonctions du graphique :**

| Fonction | Formule | Ce que c'est | Sur le graphique |
|---|---|---|---|
| **R** — recette = revenu total = chiffre d'affaires | **R = p·x** | p = prix de vente unitaire. Le montant qui rentre. | droite qui part de **(0 ; 0)** : rien produit, aucun revenu |
| **CF** — coûts fixes | **CF = b** | ne dépendent pas de la quantité fabriquée | **droite horizontale** (un montant unique, constant) |
| **CV** — coûts variables | **CV = a·x** | a = **coût variable unitaire** (qui reste fixe) | droite qui part de (0 ; 0) |
| **CT** — coût total | **CT = a·x + b = CV + CF** | la somme des coûts variables et des coûts fixes | droite qui part de (0 ; b), **parallèle à CV** |

Exemples du prof :
- **Recette** : je lance un stylo à 2 € → R = 2x.
- **Coûts variables** : le prix des matières premières. Si je produis 0 marqueurs, je n'en commande pas ; si j'en produis 100, j'achète 100 bouchons, 100 marqueurs, 100 fois la quantité d'eau… Aussi l'**électricité, l'énergie**, qui varient avec la quantité produite. Stylo vendu 2 € avec un coût variable de 1,20 € → CV = 1,2x.
- **Coûts fixes** : les **salaires**, les **frais de l'usine** (« j'ai investi 1 million d'euros dans une usine flambant neuve pour produire mes nouveaux marqueurs »). ⚠️ [doute : la **publicité** est aussi citée comme coût fixe, mais on n'entend pas si c'est le prof ou un étudiant.]

**Observation** : la pente de CV (et donc de CT) est **inférieure** à la pente de R. C'est logique : le prix de vente doit être plus élevé que le coût variable unitaire. « Sinon, il faut s'inquiéter. »

**Le point mort se calcule en posant R = CT.** On trouve x\* (la quantité), puis on remplace x\* dans R pour trouver le chiffre d'affaires.

Définition de la slide du prof : « **Quantité où on ne génère ni bénéfice, ni pertes. Bénéfices = 0.** Seuil où nos coûts totaux sont égaux à nos revenus / recettes (**R = CT**). » « À droite du point mort = profits et à sa gauche = pertes. »

**Exemple fait en classe = exercice 2 du syllabus (p. 15).** Un fabricant vend son produit à 50 € la pièce. Les coûts fixes sont de 3 000 €, les coûts variables valent 40 % du revenu total.

Dans son correctif manuscrit (slides 11-12), le prof écrit la quantité **q** : « soit q la quantité fabriquée et vendue », avec l'**hypothèse que toute la quantité fabriquée est vendue**. Les montants sont en **u.m.** (unités monétaires). Ci-dessous, x = q.

1. **Les fonctions** :
   - R = 50x
   - CF = 3 000
   - CV = 40 % du revenu total = 0,4 × R = 0,4 × 50x = **20x** (40 % = 0,4 ; on écrit 0,4 pour ne pas multiplier 40 par 50)
   - CT = CV + CF = **20x + 3 000**
2. **Le break-even point — à calculer AVANT le graphique.** Le graphique n'a aucune utilité si son échelle ne contient pas le point mort, « aussi beau soit-il ». On calcule donc le point d'abord, puis on adapte l'échelle.
   R = CT → 50x = 20x + 3 000 → 30x = 3 000 → **x = 100**
   On remplace dans R : y = 50 × 100 = **5 000**
   → **Break-even point : (100 unités ; 5 000 €).** Phrase du correctif : « Il faut produire 100 unités pour être au point mort. »
3. **Le graphique.** R, CF, CV et CT sont toutes des « y » : quatre fonctions tracées sur le même graphique.
   - **CF** : le plus simple, une horizontale à 3 000 €, quelle que soit la quantité.
   - **R** : passe par (0 ; 0) et par le point mort (100 ; 5 000) → on relie les deux points.
   - **CT** : tableau de valeurs. x = 0 → 20 × 0 + 3 000 = **3 000** ; x = 100 → 20 × 100 + 3 000 = **5 000**. Elle passe donc aussi par le point mort.
   - **CV** : x = 0 → 0 ; x = 100 → **2 000**.
   - **CT est parallèle à CV** : l'écart entre les deux est toujours le même, **les 3 000 € de coûts fixes**.
4. **Quantité qui couvre les frais fixes** : on pose **R = CF** → 50x = 3 000 → x = 3 000 / 50 = **60**
   → **(60 unités ; 3 000 €)** : à partir de 60 pièces, la recette couvre les coûts fixes.
   Sur le graphique du correctif (axe X = quantité, axe Y = coût / revenu en u.m.) : **B** = le point mort (100 ; 5 000), à l'intersection de R et CT ; **A** = la couverture des frais fixes (60 ; 3 000), à l'intersection de R et CF.

#### 4.7 Équilibre et compétitivité d'un marché (syllabus p. 11 — pas traité dans ce cours)

Le prof a présenté le point mort comme la **dernière** application des fonctions linéaires et n'a pas expliqué cette page. Sur la slide « Applications », il a **barré** « Équilibre du marché (O/D) » (seuls restent l'interpolation linéaire et le point mort).
⚠️ [doute : barré = probablement retiré de la matière cette année (« contenu réduit par rapport au syllabus »). Mais les exercices 3 et 4 du syllabus en parlent toujours : à confirmer avec le prof.]

Contenu du syllabus :
- Offre et demande dépendent du prix unitaire p : **demande qD = a·p + b**, **offre qS = c·p + d**. Le modèle vaut dans l'intervalle de prix où qD et qS sont tous deux positifs.
- En général, **la demande diminue quand le prix augmente (a < 0)** ; **l'offre augmente quand le prix augmente (c > 0)**.
- **Prix d'équilibre p\*** (offre = demande) : le point d'intersection des deux droites.
- Règle d'or d'un marché compétitif : **augmenter le prix quand la demande dépasse l'offre, le diminuer dans le cas contraire.**
- Exemple du syllabus (montre : demande 400 à 80 €, 800 à 60 € ; offre 0 à 60 €, 800 à 70 €) : pas corrigé en classe.

### 5. La fonction exponentielle

Le prof : « Vous allez voir, ce n'est pas très compliqué. » **Deux formules à savoir appliquer.**

#### 5.1 Définition et propriétés (syllabus p. 13)

En formant les puissances d'exposant variable d'un nombre positif fixe a, on obtient la fonction exponentielle en base a : **f(x) = aˣ**, définie sur ℝ, et **aˣ > 0 pour tout x**.
- a > 1 → strictement **croissante** ;
- a < 1 → strictement **décroissante** ;
- a = 1 → fonction constante f(x) = 1.

Propriétés : (aˣ)ʸ = aˣʸ · aˣ·aʸ = aˣ⁺ʸ · a⁻ˣ = 1/aˣ · a⁰ = 1 · ⁿ√a = a^(1/n)

#### 5.2 Formule 1 : la forme générale y = b·aˣ

> **f(x) = b·aˣ**, avec a, b > 0

- **b = la valeur de départ** (la valeur de base) : la valeur de y quand x = 0.
- **a = le facteur constant** : ce par quoi on multiplie une observation pour passer à la suivante.

**Relation exponentielle entre deux grandeurs** (syllabus p. 14) : si chaque fois que x varie d'une quantité fixe, y est **multiplié par un facteur constant**, alors y dépend exponentiellement de x.

**Retour à l'exemple du centime** : valeur de départ = 1 centime → b = 0,01 ; chaque jour on multiplie par 2 → a = 2.
→ **y = 0,01 × 2ˣ**, avec x = 0 le premier jour.
Le **30ᵉ jour** : entre le 1ᵉʳ et le 30ᵉ jour, il y a 29 jours → x = 29 → y = 0,01 × 2²⁹ = **5 368 709,12 €**, à payer pour ce seul 30ᵉ jour. « Ça, c'est l'explosion. »

**Trouver le facteur constant à partir d'un %** — exemple du prof (tableau p. 14) :

| X (année) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Y (CA) | 100 | 110 | 121 | 133,1 |

On multiplie par 1,1 pour passer de 100 à 110, puis de 110 à 121 : une augmentation de **+10 %** à chaque fois.
**Moyen mnémotechnique : facteur constant = 100 % de base + l'augmentation en %**, remis sur une base 1 → 100 % + 10 % = 110 % = **1,1**.
b = 100 (valeur en x = 0) → **y = 100 × 1,1ˣ**.

#### 5.3 Formule 2 : quand l'exposant est l'inconnue → le logarithme

Pour isoler un exposant inconnu, il faut un **logarithme** :

> logₐ xⁿ = n·logₐ x
> si y = xⁿ → log y = n·log x → **n = log y / log x**

On met le log des deux côtés ; l'exposant passe devant le log ; puis on isole n (le log d'un nombre n'est qu'une valeur, on peut diviser par lui).

**Exemple du syllabus fait en classe** : 2 = 1,05ⁿ, trouver n.
log 2 = n·log 1,05 → n = log 2 / log 1,05 ≈ **14,2** (slide du prof)

Le calcul se fait à la calculatrice.

#### 5.4 Exemple fait en classe : la population qui double (p. 14)

La population d'une ville est de 100 000 habitants ; elle augmente tous les 2 ans d'une unité par 20 habitants. Écrire l'évolution de la population et déterminer après combien de temps elle aura doublé.

1. **Valeur de départ** : b = 100 000.
2. **Le facteur constant — attention, c'est la difficulté de l'exercice.** « Une unité par 20 habitants » = 1/20 = 0,05 = **+5 %**. Mais c'est **tous les 2 ans** : en 2 ans, on multiplie par 100 % + 5 % = 1,05. Donc **a² = 1,05** → a = √1,05 = **1,05^(1/2)**. On laisse en exposant 1/2, on ne calcule pas la racine.
   Erreur entendue en classe : diviser par deux pour faire « 10 habitants par an ». Non : ce n'est pas un nombre d'habitants, c'est **un taux de +5 % tous les 2 ans**.
3. **La fonction** : y = 100 000 × (1,05^(1/2))ˣ = **100 000 × 1,05^(x/2)**
   Exemple de la slide : pour x = 3 → 100 000 × 1,05^(3/2) = **107 592,98 habitants**.
   Règle des exposants : pour enlever la parenthèse, on **multiplie l'exposant extérieur par l'exposant intérieur** : (a^(1/2))ˣ = a^(x/2).
4. **Après combien de temps a-t-elle doublé ?** X est la durée, c'est l'inconnue. Doublée = 2 × 100 000 = **200 000** → on remplace y par 200 000 :
   200 000 = 100 000 × 1,05^(x/2)
   **On simplifie d'abord** (avant d'utiliser le logarithme) : 2 = 1,05^(x/2)
   Puis le logarithme : log 2 = (x/2)·log 1,05 → x/2 = log 2 / log 1,05 → x = 2 × (log 2 / log 1,05) = 2 × 14,2 = **28,4 ans**.
   → **La population aura doublé après 28,4 ans.** (correctif du prof, slide 19)

#### 5.5 Exercice fait en classe : exercice 9 (p. 16)

Le chiffre d'affaires d'une entreprise augmente de 30 % tous les 4 ans. Donner l'expression du CA au cours du temps et déterminer après combien de temps il aura triplé.

1. **Difficulté : pas de valeur de départ.** On pose une valeur abstraite : **b = Y₀**.
2. **Facteur constant** : 100 % + 30 % = 1,3, mais **tous les 4 ans** → **a⁴ = 1,3** → a = 1,3^(1/4).
3. **La fonction** : (1,3^(1/4))ˣ = 1,3^(x/4) → **Y = Y₀ × 1,3^(x/4)**
4. **Triplé** : Y = 3·Y₀ → 3·Y₀ = Y₀ × 1,3^(x/4) → on simplifie les Y₀ → **3 = 1,3^(x/4)**
   log 3 = (x/4)·log 1,3 → x/4 = log 3 / log 1,3 ≈ 4,19 → x ≈ **16,75 ans** (réponse du syllabus).

## Fiche

- **Linéaire** = même évolution chaque période (une pente m, une droite). **Exponentielle** = évolution en %, de plus en plus forte (une courbe).
- **Toujours commencer** par poser Y (ce qui varie) et X (ce en fonction de quoi ça varie, souvent le temps).
- **Linéaire** : f(x) = m·x + p. Deux formules : m = (y₂ − y₁)/(x₂ − x₁) puis y − y₁ = m·(x − x₁). **Ne jamais distribuer m sur une date** — ou bien poser l'année de départ = 0.
- **Relation linéaire ?** Pente identique entre la 1ʳᵉ observation et chacune des autres. Ou variation connue : m = Δy/Δx.
- **Interpolation** : deux points connus → la droite → on estime la valeur à une autre date.
- **Point mort** (= seuil de rentabilité = break-even point) : **R = CT**. Zéro perte, zéro bénéfice. Pertes à gauche, bénéfices à droite. **Le calculer avant de tracer le graphique.**
- R = p·x · CF = b · CV = a·x · CT = a·x + b. CT parallèle à CV, écart = CF.
- **Couverture des frais fixes** : **R = CF**.
- **Exponentielle** : y = b·aˣ ; b = valeur de départ, a = facteur constant = 100 % + augmentation, en base 1.
- **« Tous les n ans »** → aⁿ = facteur → a = facteur^(1/n) → y = b × facteur^(x/n).
- **Pas de valeur de départ** → b = Y₀.
- **Exposant inconnu** → simplifier, puis log : n = log y / log x.
- **Doubler** → remplacer y par 2b · **tripler** → par 3b.

**Trucs de Raji (session du 2026-11-08, exercice 9)**
- Un % s'écrit avec 2 chiffres après la virgule : 5 % = 0,05 → facteur 1,05 · 30 % → 1,30.
- « Par an » → a = le facteur, on s'arrête. « Tous les n ans » → aⁿ = facteur → **la puissance traverse le = et se retourne** : a = facteur^(1/n).
- y = le CA **à l'année x** (une photo à l'année x). Y₀ = la toute première photo (année 0).
- **Ce chiffre, c'est du temps ou du CA ?** Du temps → à droite, il remplace x. Du CA (doublé, triplé, un montant) → à gauche, il remplace y.
- **y = ce qu'on vise.** Triplé = 3 × le départ = 3Y₀ ; le Y₀ part des deux côtés : le temps pour tripler ne dépend pas du départ, seulement de la vitesse.
- **Le log fait descendre l'exposant devant.** Test : 2³ = 8 → log 8 = 3 · log 2 (0,903 = 3 × 0,301).

**Trucs de Raji (exercice 10, tableau de valeurs)**
- **Linéaire = on AJOUTE toujours la même chose. Exponentielle = on MULTIPLIE toujours par le même nombre.** Pour le prouver : diviser chaque valeur par la précédente (64/32 = 128/64 = 256/128 = 2) → rapport constant → exponentielle.
- **x = année demandée − première année du tableau** (2010 − 2002 = 8). Jamais l'année elle-même.
- Vérifier le résultat avec le tableau : en 2004, x = 2 → 32 · 2¹ = 64 ✓.

**Trucs de Raji (session du 2026-11-11, linéaire guidée)**
- **Partir de la question, pas des chiffres.** « Donner la relation » → j'écris y − y₁ = m·(x − x₁) → elle a 3 trous (y₁, x₁, m) → je les cherche dans l'énoncé.
- **Formule 1 = l'outil, formule 2 = le résultat.** m = Δy / Δx fabrique m ; y − y₁ = m·(x − x₁) utilise m et donne la relation.
- **Il manque le 2ᵉ point ? Fabrique-le.** « +6 000 € tous les 3 ans » depuis (2018 ; 40 000) → (2021 ; 46 000). Le haut et le bas de m sont les deux chiffres de la phrase : m = 6 000 / 3.
- **X et Y sont des tiroirs** avec une étiquette (les années, le CA) ; les chiffres vont dedans.
- **p seul à la fin = départ** (y = m·x + p) ; **p collé au x = prix** (R = p·x).
- « Estimer le CA en 2027 » = combien d'euros en 2027 → 2027 remplace x, le montant trouvé est y.

## À retenir par cœur

- **Fonction linéaire** : f(x) = m·x + p, m = pente (coefficient angulaire), p = ordonnée à l'origine. Croissante si m > 0, décroissante si m < 0.
- **Pente** : m = (y₂ − y₁) / (x₂ − x₁) = Δy / Δx
- **Droite par un point** : y − y₁ = m·(x − x₁)
- **Recette** : R = p·x (p = prix de vente unitaire)
- **Coûts variables** : CV = a·x (a = coût variable unitaire)
- **Coûts fixes** : CF = b
- **Coût total** : CT = a·x + b = CV + CF
- **Point mort / seuil de rentabilité / break-even point** : intersection de CT et R (R = CT). Zone de profits à droite, zone de pertes à gauche.
- **Couverture des frais fixes** : R = CF
- **Demande / offre** (syllabus) : qD = a·p + b (a < 0), qS = c·p + d (c > 0). Équilibre : qD = qS.
- **Fonction exponentielle** : f(x) = b·aˣ, a, b > 0 ; b = valeur de y quand x = 0 ; a = facteur constant.
- **Facteur constant** = 100 % + augmentation en % (ex. +10 % → 1,1).
- **Exposant inconnu** : logₐ xⁿ = n·logₐ x ; si y = xⁿ → **n = log y / log x**
- **Propriétés** : (aˣ)ʸ = aˣʸ · aˣ·aʸ = aˣ⁺ʸ · a⁻ˣ = 1/aˣ · a⁰ = 1 · ⁿ√a = a^(1/n)

## Questions du prof

- **« Deux formules à retenir et à savoir appliquer »** pour les fonctions linéaires : la pente et y − y₁ = m·(x − x₁). Et **deux formules** pour l'exponentielle : y = b·aˣ et le logarithme.
- **Poser X et Y en premier.** Le prof est revenu dessus à chaque exemple : c'est toujours Y qui varie en fonction de X.
- **Ne pas distribuer m sur une date** (1998, le 7 octobre). Les deux options (garder la date ou poser départ = 0) sont acceptées.
- **Calculer le break-even point avant de faire le graphique** : sans lui sur l'échelle, le graphique ne sert à rien.
- **La semaine prochaine : séance d'exercices sur les fonctions** (syllabus p. 15-16, exercices 1 à 14, réponses en fin de syllabus p. 83-84). Le prof conseille d'avoir ces pages sous la main ce jour-là (« deux ou trois pages par chapitre »). ⚠️ [doute : il a demandé qui avait imprimé — mot mal transcrit (« confirmé le de ») — probablement le syllabus.]
- **Correctifs.** Les slides corrigent les exemples faits en classe, dont l'exercice 2 (point mort) et l'exercice 9 (CA qui triple). Le **correctif des exercices du syllabus est sur HELMo Learn** ; les réponses finales sont en fin de syllabus (slide « Place aux exercices »). Il demande d'essayer **sans** regarder : « l'idée, c'est de se mettre en action ».
- **Exercice 12 (p. 16), correction du prof rapportée par Raji le 2026-11-11** : le PNB de 1 800 « $USD » est une erreur du syllabus, c'est **1 800 €**. La réponse finale (3 344,45) s'écrit donc en euros.
- **Contenu réduit** : les slides des fonctions linéaires précisent « contenu réduit par rapport au syllabus », et « Équilibre du marché (O/D) » est barré.
- **Vidéos** : le prof a enregistré des vidéos YouTube **non répertoriées** avec l'explication audio des exercices et de leur résolution, pour ce chapitre et deux autres (pas pour les rappels). Le lien est sur les slides (un petit triangle). Il conseille de les réécouter.
- **Attitude en classe** : celui qui est là fait les exercices et se tait ; ceux qui préfèrent leur téléphone peuvent sortir.
- ⚠️ [doute : un étudiant demande si on calcule avec la calculatrice ; la réponse du prof est coupée (« Bien sûr, l'examen, on… »). À vérifier : calculatrice autorisée à l'examen, et laquelle (scientifique ?).]
