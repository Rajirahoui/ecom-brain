---
type: cours
matiere: statistiques
chapitre: 02
title: Séries distribuées, graphiques et début de la médiane
date_cours: 2026-09-24
source: raw/cours/statistiques/2026-09-24-cours-02-transcript.md
support_prof: raw/cours/statistiques/2026-09-17-syllabus-Q1.pdf (pages 8 à 33)
bruit_ecarte: 39
updated: 2026-09-24
tags: [etudes, statistiques]
---

# Séries distribuées, graphiques et début de la médiane

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant le transcript du cours et le syllabus. Le cours 02 couvre : les exercices III.1 et III.2 (pages 13-15), les graphiques des variables quantitatives et qualitatives (IV à VI, pages 17-28), puis l'entrée du Chapitre I — **la médiane** pour une série brute et une série discrète (pages 31-33). La médiane d'une variable continue n'a pas encore été vue.

## Le cours

### 1. Rappel du cours précédent : discret ou continu

Le prof repart de la distinction vue la semaine dernière.

- **Variable discrète** : exemple du **nombre d'enfants**. Un enfant ne se divise pas par deux : on n'a que des nombres entiers. On **ne regroupe pas** en tranches (« on ne va pas regrouper ceux qui ont entre 0 et 5 enfants et entre 5 et 10 enfants »). Les données vont dans des **catégories**.
- **Variable continue** : exemple du **salaire**. Vu le nombre important de réponses différentes (chacun a un salaire différent), on est obligé de **catégoriser** : entre 2000 et 2500 €, entre 2500 et 3000 €, etc. Ces catégories s'appellent des **classes**.

### 2. Les définitions d'une classe (variable continue)

Pour une variable continue, on regroupe les valeurs observées en **classes**. Il faut alors définir :

| Terme | Définition | Exemple : la classe [50 ; 100[ |
|---|---|---|
| **Bornes** | la borne inférieure et la borne supérieure de la classe | 50 et 100 |
| **Amplitude** (ou longueur de l'intervalle) | la **différence entre les 2 bornes** de la classe : la fin moins le début | 100 − 50 = **50** |
| **Centre** | la **moyenne arithmétique** des deux bornes : le milieu de la classe | (50 + 100) / 2 = **75** |
| **Étendue des données** | la différence entre la **plus grande** et la **plus petite** valeur observée parmi **toutes** les données | voir exercice III.2 : 500 − 50 = **450** |
| **k** | le nombre de classes | |
| **i** | le numéro de la classe | |

Le prof a présenté l'amplitude comme **l'épaisseur, la largeur de la catégorie**, et a précisé qu'elle sera **utile pour le graphique** (voir § 5.2).

> ⚠️ [doute : en classe, le prof a appelé la largeur d'une classe « l'étendue, on va aussi dire l'amplitude ». Le syllabus sépare les deux mots : **amplitude = largeur d'une classe** (50 pour [50 ; 100[) ; **étendue = plus grande valeur − plus petite valeur de toute la série** (450 € pour le shopping, confirmé au syllabus p. 61). Pour l'examen, retenir la distinction du syllabus. À faire confirmer par le prof.]

Règle du syllabus pour choisir les classes : l'intervalle ne doit être **ni trop grand** (on perd des détails utiles) **ni trop petit** (la répartition reste erratique, sans caractère de groupe). Les observations d'une classe sont traitées comme **réparties également** sur toute la classe : c'est pour ça que le **centre** représente la classe.

### 3. Série brute et série distribuée

**Série brute** (ou série simple) : les données telles que l'enquête les rend, le relevé pour chaque individu de la valeur observée. Exemple du prof : les 120 réponses notées « en vrac » dans l'exercice III.1.

**Série distribuée** : dès qu'on **organise les données dans un tableau**, on parle de série distribuée. Quand l'échantillon est grand, une série brute ne se lit pas (« imaginez devoir lire 350 réponses à une question »). Le tableau met en lien :
- 1ʳᵉ colonne : les **valeurs de la variable**, classées par ordre croissant → des **catégories** (discrète) ou des **classes** (continue) ;
- 2ᵉ colonne : le **nombre de fois** que chaque valeur a été observée → l'**effectif**.

### 4. Effectifs et fréquences

| Notation | Nom | Définition | Formule |
|---|---|---|---|
| **nᵢ** | effectif (ou fréquence absolue) | le nombre d'éléments observés dans la classe ou la catégorie i | — |
| **n** | effectif total | la somme des effectifs, le nombre total d'éléments observés | n = Σ nᵢ (i = 1 à k) |
| **fᵢ** | fréquence (ou fréquence relative) | le rapport entre l'effectif de la classe et l'effectif total | fᵢ = nᵢ / n, et Σ fᵢ = 1 (100 %) |
| **Nᵢ** | effectif cumulé | le nombre d'individus pour lesquels la variable a une valeur **≤ xᵢ** | Nᵢ = n₁ + n₂ + … + nᵢ |
| **Fᵢ** | fréquence cumulée | la fréquence des individus pour lesquels la variable a une valeur **≤ xᵢ** | Fᵢ = f₁ + f₂ + … + fᵢ |

Comment le prof calcule en classe :
- **Fréquence** : « c'est le ratio sur le total ». Pour le zéro de l'exercice III.1 : 2 réponses sur 120 → 2 / 120 = **1,67 %**. Très souvent, les fréquences s'expriment **en %**, avec **deux chiffres après la virgule**.
- **Effectif cumulé** : on part du premier effectif, puis on ajoute à chaque ligne l'effectif de la ligne : 2 → 2 + 4 = 6 → 6 + 6 = 12 → 12 + 13 = 25 → 25 + 30 = 55 → 55 + 15 = 70… La dernière ligne donne forcément **l'effectif total**.
- **Fréquence cumulée** : même logique avec les fréquences : 1,67 % → 1,67 + 3,33 = 5 % → … La dernière ligne donne **100 %**.

### 5. Exercice III.1 — Le nombre d'enfants (fait en classe)

Énoncé : 120 personnes de 25 à 45 ans, interrogées le 30 août 2025 à Belle-Île : « Combien avez-vous d'enfants habitant sous votre toit au moins 1 jour par semaine ? »

1. **Caractère étudié** : le nombre d'enfants habitant sous le toit au moins 1 jour par semaine. **Quantitatif** (c'est un nombre). Pour comparaison, un caractère qualitatif serait la couleur des yeux.
2. **Discrète** : un enfant ne se divise pas, pas de décimale possible.
3. **Effectif total** : n = **120** — c'est le nombre de personnes interrogées (on peut recompter les réponses, on retombe sur 120).
4. **Nombre de valeurs différentes** : **10** (de 0 à 9). **Attention à bien compter le zéro comme une valeur** : c'est une réponse.
5. **Tableau de la série distribuée** :

| xᵢ | nᵢ | Nᵢ | fᵢ | Fᵢ |
|---|---|---|---|---|
| 0 | 2 | 2 | 1,67 % | 1,67 % |
| 1 | 4 | 6 | 3,33 % | 5,00 % |
| 2 | 6 | 12 | 5,00 % | 10,00 % |
| 3 | 13 | 25 | 10,83 % | 20,83 % |
| 4 | 30 | 55 | 25,00 % | 45,83 % |
| 5 | 15 | 70 | 12,50 % | 58,33 % |
| 6 | 27 | 97 | 22,50 % | 80,83 % |
| 7 | 15 | 112 | 12,50 % | 93,33 % |
| 8 | 7 | 119 | 5,83 % | 99,17 % |
| 9 | 1 | 120 | 0,83 % | 100,00 % |
| **Total** | **120** | | **100 %** | |

### 6. Exercice III.2 — Shopping (fait en classe)

Énoncé : n personnes de 25 à 35 ans, interrogées le 30 août 2025 à la Médiacité : « Combien dépensez-vous par mois pour vous personnellement pour vos tenues vestimentaires, accessoires et chaussures ? »

1. **Caractère étudié** : le montant dépensé par mois pour soi en vêtements, accessoires et chaussures. **Quantitatif**.
2. **Continue** : un montant au centime près, réponses regroupées en classes de prix.
3. **Effectif total** : 12 + 28 + 62 + 38 + 40 = **180**.
4. **Nombre de classes** : k = **5**.
5. **Tableau complet** :

| Prix (€) | nᵢ | Nᵢ | fᵢ | Fᵢ | Centre xᵢ | Amplitude |
|---|---|---|---|---|---|---|
| [50 ; 100[ | 12 | 12 | 6,67 % | 6,67 % | 75 | 50 |
| [100 ; 150[ | 28 | 40 | 15,56 % | 22,22 % | 125 | 50 |
| [150 ; 250[ | 62 | 102 | 34,44 % | 56,67 % | 200 | 100 |
| [250 ; 350[ | 38 | 140 | 21,11 % | 77,78 % | 300 | 100 |
| [350 ; 500[ | 40 | 180 | 22,22 % | 100,00 % | 425 | 150 |
| **Total** | **180** | | **100 %** | | | |

**Étendue** = 500 − 50 = **450 €**.

### 7. Les graphiques d'une variable discrète

Exemple du syllabus : 250 personnes réparties selon leur **nombre de paires de chaussures d'été**.

| xᵢ (paires) | nᵢ | fᵢ | Fᵢ |
|---|---|---|---|
| 1 | 73 | 29 % | 29 % |
| 2 | 14 | 6 % | 35 % |
| 3 | 44 | 18 % | 52 % |
| 4 | 13 | 5 % | 58 % |
| 5 | 27 | 11 % | 68 % |
| 6 | 14 | 6 % | 74 % |
| 7 | 45 | 18 % | 92 % |
| 8 | 20 | 8 % | 100 % |
| **Total** | **250** | **100 %** | |

#### 7.1 Diagramme des effectifs (ou diagramme en bâtonnets)

- **Abscisse** : les valeurs de la variable **xᵢ** (le nombre de paires).
- **Ordonnée** : l'effectif **nᵢ** (le nombre de personnes). On part souvent de **zéro** et on va jusqu'à l'effectif maximum.
- À chaque valeur on associe un **bâtonnet** (ou une simple ligne verticale) de hauteur égale à l'effectif : 73 pour 1 paire, 14 pour 2 paires, 44 pour 3 paires…
- Même chose avec les fréquences → **diagramme des fréquences** (ordonnée = fᵢ).

> **Le point sur lequel le prof a insisté : les bâtonnets ne se touchent PAS.** Ce peut être des droites ou des bâtonnets, mais il doit y avoir un **espace** entre 1 et 2, entre 2 et 3, etc. — même petit, mais un espace. Pourquoi : en discret, on a un enfant ou deux, **rien entre les deux**. En continu, au contraire, un salaire peut être au centime près à la fin d'une classe et le suivant au début de la classe d'après : les valeurs **se suivent**, donc les rectangles **se touchent** (§ 8).

#### 7.2 Polygone des effectifs (ou des fréquences)

On **relie le sommet de chaque bâtonnet** par des segments.

#### 7.3 Diagramme des fréquences cumulées : l'escalier

- **Abscisse** : les valeurs xᵢ. **Ordonnée** : la fréquence cumulée **Fᵢ**.
- À la valeur 1, on place un **point à 29 %**. La réponse « 1 » vaut pour le chiffre 1 dans son entièreté, et rien n'arrive avant 2 : on trace donc un **segment horizontal** depuis ce point **jusqu'à juste avant 2**.
- À la valeur 2, un point à **35 %**, et un palier horizontal jusqu'à juste avant 3. Et ainsi de suite : on obtient un **escalier**.
- **Le dernier point (100 %) n'a pas de palier** : tout le monde a répondu, le sondage s'arrête là.
- Raison donnée par le syllabus : les segments sont horizontaux **car la fréquence est constante entre deux valeurs**.

Même forme d'escalier pour le **diagramme des effectifs cumulés** (ordonnée = Nᵢ).

### 8. Les graphiques d'une variable continue

Exemple du syllabus : étude de marché sur les véhicules d'occasion, **350 conducteurs** répartis selon le **nombre de kilomètres parcourus en 1 an**. On considère un **minimum de 0** et un **maximum de 45 000 km** (ce qui ferme la première et la dernière classe).

Lecture du prof : 16 personnes affirment parcourir moins de 5 000 km par an, 62 entre 5 000 et 10 000, 85 entre 10 000 et 15 000…

#### 8.1 Histogramme des effectifs — et pourquoi il faut la densité

- **Abscisse** : les valeurs de la variable, **en respectant la longueur réelle de chaque classe**.
- Les rectangles **se touchent** (valeurs continues, voir § 7.1).
- Entre 0 et 5 000 km, les 16 réponses peuvent être n'importe où dans la classe : on ne sait pas où exactement, **on sait seulement qu'elles sont dedans**. L'effectif est donc représenté par une **surface**, pas par une hauteur.
- **Ordonnée** : **pas l'effectif nᵢ, mais la densité dᵢ** (l'effectif par unité d'intervalle).

**Le raisonnement du prof.** La classe [25 000 ; 35 000[ a une amplitude de 10 000, soit **deux fois plus large** que les classes de 5 000. Si on dessinait sa hauteur à 38, sa surface compterait double. Rapport des amplitudes : 10 000 / 5 000 = 2. On prend l'effectif, 38, et on le **divise par 2** → 19. « On a deux fois plus de largeur, mais deux fois moins de hauteur. »

**Le procédé du syllabus pour calculer la densité** :
1. Calculer la **longueur** (l'amplitude) de chaque classe.
2. Choisir une **longueur de référence = le PGCD** des longueurs. But : répartir les effectifs comme si toutes les classes avaient la même longueur, pour pouvoir les comparer.
3. Calculer la proportion **yᵢ = longueur de la classe / longueur de référence**.
4. Calculer la **densité dᵢ = nᵢ / yᵢ**.

Longueur de la classe × effectif par unité d'intervalle = effectif de la classe. La densité prend toute son importance **quand les classes sont inégales**.

| Kilomètres | nᵢ | Longueur | yᵢ | dᵢ |
|---|---|---|---|---|
| [0 ; 5 000[ | 16 | 5 000 | 1 | 16 |
| [5 000 ; 10 000[ | 62 | 5 000 | 1 | 62 |
| [10 000 ; 15 000[ | 85 | 5 000 | 1 | 85 |
| [15 000 ; 20 000[ | 71 | 5 000 | 1 | 71 |
| [20 000 ; 25 000[ | 50 | 5 000 | 1 | 50 |
| [25 000 ; 35 000[ | 38 | 10 000 | 2 | 19 |
| [35 000 ; 45 000[ | 28 | 10 000 | 2 | 14 |
| **Total** | **350** | | | |

Référence = PGCD = 5 000.

Même calcul pour le shopping (exercice III.2) : longueurs 50, 50, 100, 100, 150 → PGCD = 50 → yᵢ = 1, 1, 2, 2, 3 → dᵢ = 12, 28, **31**, 19, 13,33.

> Attention : la référence est le **PGCD**, pas forcément la plus petite classe. Exemple du syllabus (énoncé 3, prix des voitures) : longueurs de 2 000 à 100 000, avec 2 500 et 3 000 → PGCD = **500**.

Remarque du syllabus : la **densité de fréquence** est le quotient de la fréquence d'une classe par sa longueur.

#### 8.2 Polygone des effectifs

- **Abscisse** : les **centres des classes**. **Ordonnée** : la **densité**.
- On relie le milieu du sommet de chaque rectangle.
- Pour fermer le graphique : on reporte à l'extrême gauche une classe fictive de la **longueur de la première classe**, à l'extrême droite une classe fictive de la **longueur de la dernière classe**, et on prend leurs **milieux**, à densité 0.

> ⚠️ [doute : pour le shopping, cette règle donne un point de fermeture à gauche à 25 (milieu de [0 ; 50[) et à droite à **575** (milieu de [500 ; 650[). Le graphique Excel du syllabus (p. 51 et 72) place le point de droite vers **675**. À faire confirmer par le prof : la règle écrite ou le graphique.]

#### 8.3 Types de distribution

On peut **lisser** la ligne du polygone pour obtenir une courbe régulière qui donne **l'allure générale de la distribution**. Les formes données en classe :

- **symétrique** : la courbe est la même de part et d'autre du sommet ;
- **aplatie à droite** : le sommet est à gauche et la courbe s'étale longuement vers la droite ;
- **aplatie à gauche** : le sommet est à droite et la courbe s'étale longuement vers la gauche.

Le lien de ces formes avec le mode, la médiane et la moyenne vient plus loin dans le Chapitre I (syllabus p. 53-55).

#### 8.4 Diagramme des fréquences cumulées (variable continue)

| Kilomètres | nᵢ | fᵢ | Fᵢ |
|---|---|---|---|
| [0 ; 5 000[ | 16 | 4,57 % | 4,57 % |
| [5 000 ; 10 000[ | 62 | 17,71 % | 22,29 % |
| [10 000 ; 15 000[ | 85 | 24,29 % | 46,57 % |
| [15 000 ; 20 000[ | 71 | 20,29 % | 66,86 % |
| [20 000 ; 25 000[ | 50 | 14,29 % | 81,14 % |
| [25 000 ; 35 000[ | 38 | 10,86 % | 92 % |
| [35 000 ; 45 000[ | 28 | 8 % | 100 % |
| **Total** | **350** | | |

- **Abscisse** : la **borne supérieure** de chaque classe. **Ordonnée** : le **Fᵢ** correspondant. Le premier point est la borne inférieure de la première classe, à 0 %.
- On **relie les points par des segments de droite** — pas d'escalier ici.
- Hypothèse : la fréquence se répartit **de façon uniforme** à l'intérieur de chaque classe. C'est ce qui permet d'**interpoler**, c'est-à-dire de trouver les coordonnées d'un point intermédiaire (ça servira pour la médiane d'une variable continue).

Même construction pour le **diagramme des effectifs cumulés** (ordonnée = Nᵢ).

### 9. Les graphiques d'une variable qualitative

Exemple du syllabus : 250 personnes réparties selon leur **profession** et leur **sexe**.

- **Bâtonnets juxtaposés** : pour chaque profession, un bâtonnet hommes et un bâtonnet femmes, côte à côte.
- **Bâtonnets superposés** : pour chaque profession, un seul bâtonnet, avec les hommes en bas et les femmes au-dessus.
- **Graphique sectoriel** (le « camembert ») : la répartition d'un groupe en parts. Exemple : les hommes par profession.

Le prof : « évidemment, ils ne se touchent pas » — les modalités d'un caractère qualitatif sont séparées, les bâtonnets aussi.

### 10. Remarques et pièges des graphiques

a) **Les origines des axes sont escamotées** (l'axe ne commence pas à 0).
b) **Il n'est pas dit à quoi les axes correspondent** — le syllabus met une rangée de points d'exclamation.
c) Le **choix de la période de référence** pour faire apparaître une augmentation ou une diminution.
d) La **comparaison de valeurs non comparables**.
e) La **représentation en lignes, surfaces, volumes**.
f) La **mauvaise corrélation**.
g) Le **choix de l'échantillon**.
h) La **marge d'erreur**.

> ⚠️ [doute : sur le piège a, le prof a pris l'exemple d'un axe qui va de 0 à 12 alors qu'il n'y a « rien du tout » entre 0 et 10, puis a dit « ça, c'est acceptable » à condition de **bien mentionner à partir de quelle valeur l'axe démarre**. Le transcript est très haché sur ce passage. À faire confirmer par le prof.]

### 11. Début du Chapitre I : la médiane

**Définition.** Lorsque les termes statistiques sont **rangés par ordre croissant**, la médiane est le **terme central**. Idée à garder : **50 %, la moitié**.

Chaque paramètre du Chapitre I se voit en 3 cas : la série brute, la série distribuée d'une variable discrète, la série distribuée d'une variable continue.

#### 11.1 Série brute

La médiane est le terme du milieu, ou la demi-somme des deux termes centraux, selon que le nombre de termes est impair ou pair. **Toujours commencer par ranger les termes par ordre croissant.**

- **n impair** : la médiane est la valeur du terme de rang **(n + 1) / 2**.
  Exemple : les points sur 20 de 5 étudiants au cours de droit : 12, 14, 10, 6, 18.
  Rangés : 6, 10, **12**, 14, 18. (5 + 1) / 2 = 3ᵉ terme → **Mé = 12**.
- **n pair** : la médiane est la **demi-somme** des termes de rang **n / 2** et **n / 2 + 1**.
  Exemple : 6 étudiants : 12, 14, 10, 6, 18, 13.
  Rangés : 6, 10, **12**, **13**, 14, 18. 3ᵉ et 4ᵉ termes → (12 + 13) / 2 → **Mé = 12,5**.

#### 11.2 Série distribuée — variable discrète

La médiane est **la valeur de la variable** dans la catégorie où l'on **atteint la moitié de l'échantillon**, ou encore la valeur de la variable correspondant à une **fréquence cumulée de 50 % (acquise)**.

Méthode du prof : **on part dans les effectifs cumulés** (ou les fréquences cumulées) et on cherche la **première** ligne qui atteint ou dépasse 50 %.

Exemple du nombre d'enfants (§ 5) : n / 2 = 60.
- à 4 enfants : N = 55, F = 45,83 % → la moitié n'est pas encore atteinte ;
- à 5 enfants : N = 70, F = 58,33 % → **c'est la première ligne qui dépasse 50 %**.

→ **Mé = 5 enfants.**
Interprétation : **la moitié des 120 personnes âgées de 25 à 45 ans ont 5 enfants ou moins vivant sous leur toit.**

**Sur le graphique** des fréquences cumulées (l'escalier), la médiane est **l'abscisse du point dont l'ordonnée vaut 50 %** : on part de 50 % sur l'axe vertical, on va à l'horizontale jusqu'à l'escalier, on descend → 5.

**Fin du cours 02 ici.** La suite (syllabus p. 34-36) : la médiane d'une variable continue, par **interpolation linéaire** dans la classe médiane.

## Fiche

**Série brute** = les réponses en vrac. **Série distribuée** = rangées dans un tableau valeurs / effectifs.

**Les colonnes du tableau**
- nᵢ = effectif · n = Σ nᵢ = effectif total
- fᵢ = nᵢ / n (en %, 2 décimales) · Σ fᵢ = 100 %
- Nᵢ = effectifs additionnés ligne après ligne → finit à n
- Fᵢ = fréquences additionnées ligne après ligne → finit à 100 %
- **Compter le 0 comme une valeur.**

**Une classe [a ; b[** : amplitude = b − a · centre = (a + b) / 2.
**Étendue** = plus grande valeur − plus petite valeur de toute la série.

**Densité** (continue, classes inégales) : réf = PGCD des longueurs → yᵢ = longueur / réf → **dᵢ = nᵢ / yᵢ**.

**Quel graphique, quels axes**

| Variable | Graphique | Abscisse (x) | Ordonnée (y) | Forme | Sert à lire |
|---|---|---|---|---|---|
| Discrète | diagramme en bâtonnets | valeurs xᵢ | nᵢ ou fᵢ | bâtonnets **séparés** | mode |
| Discrète | polygone | valeurs xᵢ | nᵢ ou fᵢ | sommets reliés | moyenne, écart-type |
| Discrète | fréquences cumulées | valeurs xᵢ | Fᵢ | **escalier**, dernier point sans palier | **médiane**, quartiles, déciles |
| Continue | histogramme | bornes des classes (longueurs réelles) | **densité dᵢ** | rectangles **collés** | mode |
| Continue | polygone | **centres** des classes | densité dᵢ | milieux reliés + 2 classes fictives à 0 | moyenne, écart-type |
| Continue | fréquences cumulées | **bornes supérieures** | Fᵢ | points reliés par des segments | **médiane**, quartiles, déciles |
| Qualitative | bâtonnets juxtaposés / superposés, sectoriel | modalités | nᵢ ou fᵢ | bâtonnets séparés | |

(Colonne « sert à lire » : tableau récapitulatif du syllabus p. 88 ; les paramètres autres que la médiane seront vus aux cours suivants.)

**Formes d'une distribution** : symétrique · aplatie à droite · aplatie à gauche.

**Pièges des graphiques** : origine escamotée · axes sans titre · période de référence choisie · valeurs non comparables · lignes / surfaces / volumes · mauvaise corrélation · choix de l'échantillon · marge d'erreur.

**Médiane** = le terme central, 50 %.
- brute : ranger, puis terme (n + 1) / 2 si n impair, demi-somme des termes n / 2 et n / 2 + 1 si n pair ;
- discrète : première valeur dont Fᵢ ≥ 50 % (ou Nᵢ ≥ n / 2) ;
- graphique : abscisse du point d'ordonnée 50 % sur les fréquences cumulées.

## À retenir par cœur

**Effectif** nᵢ = nombre d'éléments observés dans la classe. **Effectif total** : n = Σ nᵢ, pour i = 1 à k.

**Fréquence** : fᵢ = nᵢ / n. Σ fᵢ = 1.

**Fréquence cumulée** Fᵢ = fréquence des individus pour lesquels la variable a une valeur **≤ xᵢ**. **Effectif cumulé** Nᵢ = nombre d'individus pour lesquels la variable a une valeur **≤ xᵢ**.

**Amplitude** (longueur de l'intervalle) = la différence entre les 2 bornes de la classe.
**Centre** = la moyenne arithmétique des valeurs limites de la classe.
**Étendue des données** = la différence entre la plus grande et la plus petite valeur observée parmi toutes les données.
**k** = nombre de classes · **i** = numéro de classe.

**Densité** (effectif par unité d'intervalle) :
- longueur de référence = **PGCD** des longueurs ;
- yᵢ = longueur de la classe / longueur de référence ;
- **dᵢ = nᵢ / yᵢ**.
- Longueur de la classe × effectif par unité d'intervalle = effectif de la classe.
- Densité de fréquence = fréquence de la classe / sa longueur.

**Bâtonnets (discret) : ne se touchent pas. Rectangles de l'histogramme (continu) : se touchent.**

**Ordonnée de l'histogramme et du polygone d'une variable continue = la densité, pas l'effectif.**

**Médiane** : lorsque les termes sont rangés par ordre croissant, la médiane est le terme central.
- n impair : terme de rang (n + 1) / 2.
- n pair : demi-somme des termes de rang n / 2 et n / 2 + 1.
- Série distribuée : valeur de la variable correspondant à une fréquence cumulée de 50 % acquise.

## Questions du prof

- **Forme de l'examen annoncée par le prof** : on vous donne ce type d'information — **les deux premières colonnes** (xᵢ et nᵢ) — et on vous demande de **calculer les fréquences** et le reste du tableau. « C'est obligé, vous allez devoir le calculer. »
- Fréquences **en %, avec deux chiffres après la virgule**.
- **Bien compter le zéro** comme une valeur de la variable (exercice III.1 : 10 valeurs, pas 9).
- **Point important, répété** : dans un diagramme en bâtonnets, les bâtonnets **ne doivent pas se toucher**. Il faut un espace, même petit.
- L'amplitude des classes n'est pas toujours demandée, mais il faut savoir la calculer : **elle sert au graphique** (densité).
- Diagramme des fréquences cumulées d'une variable discrète : **en escalier**, et **pas de palier après le dernier point**.
- ⚠️ Vocabulaire à faire préciser par le prof : « étendue » et « amplitude » (voir § 2).
