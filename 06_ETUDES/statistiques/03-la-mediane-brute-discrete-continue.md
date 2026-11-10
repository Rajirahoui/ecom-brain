---
type: cours
matiere: statistiques
chapitre: 03
title: La médiane — série brute, variable discrète, variable continue (interpolation linéaire)
date_cours: 2026-10-01
source: raw/cours/statistiques/2026-10-01-cours-03-notes.md + raw/cours/statistiques/2026-10-01-cours-03-transcript.md
support_prof: raw/cours/statistiques/2026-09-17-syllabus-Q1.pdf (Chapitre I, 1. La médiane, pages 31 à 36)
enseignante: la seconde enseignante (« Madame »), pas le titulaire du cours 02
bruit_ecarte: 18
updated: 2026-10-01
tags: [etudes, statistiques]
---

# La médiane — série brute, variable discrète, variable continue

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant les notes de Raji, le transcript audio du cours et le syllabus (Chapitre I, 1. La médiane). L'enseignante reprend la médiane depuis le début — série brute et variable discrète, déjà vues au chapitre 02 § 11 — puis donne **la médiane d'une variable continue** et **la propriété** de la médiane. Le transcript s'arrête au moment où commencent les quartiles (Q1).

## Le cours

### 1. Le schéma du cours : brute, puis distribuée

L'enseignante pose le schéma qui servira pour tous les paramètres, **jusqu'en décembre** :

1. **Données brutes** : on travaille toujours d'abord sur les données telles qu'elles arrivent.
2. **Données distribuées** : on range les données **en tableau**, avec les valeurs de la variable (xᵢ) et le **nombre de fois** que chaque valeur apparaît (l'effectif nᵢ = le nombre de personnes qui ont donné cette réponse). Exemple : combien ont 1 enfant, combien en ont 2, 3, 4…
3. Dans les données distribuées, on distingue encore deux cas :
   - **Variable discrète** : un **nombre fini** de valeurs.
   - **Variable continue** : elle peut prendre **une infinité de valeurs**. Si on interroge 500 personnes et qu'elles répondent au centime près, on obtient 500 valeurs différentes. Comme c'est trop, on attribue à chaque **classe** de données le nombre de personnes qui sont dedans.

> ⚠️ [doute : le transcript dit « il n'y a jamais de R dans ce qu'on va faire ensemble ». Le sens est perdu — à demander à l'enseignante ou à un camarade.]

### 2. Définition de la médiane

**Lorsque les termes statistiques sont rangés par ordre croissant, la médiane est le terme central.** Notation : **Mé**.

La première chose à faire est donc **toujours** de ranger les données par ordre croissant. Ensuite, la manière de trouver le terme du milieu change selon que le nombre de données est **pair** ou **impair**.

### 3. Série brute

#### 3.1 Nombre impair de données

Démarche :
1. Ranger par ordre croissant.
2. Rechercher le terme du milieu.
3. Le vérifier avec la formule.

- **Intuitivement** : on cherche le terme du milieu à l'œil. Avec beaucoup de données, on peut **barrer les extrémités** une par une (la plus petite, la plus grande, puis la suivante de chaque côté…) jusqu'à arriver au milieu.
- **Avec la formule** : la médiane est la valeur du terme de rang **(n + 1) / 2**. La formule sert surtout dans les **cas extrêmes**, quand il y a trop de données pour trouver le milieu à l'œil (exemple de l'enseignante : 300 données).

Exemple du syllabus : 12, 14, 10, 6, 18. Rangés : 6, 10, **12**, 14, 18. n = 5 → (5 + 1) / 2 = **3ᵉ terme** → **Mé = 12**.

**Interprétation** : la moitié des valeurs est inférieure à la médiane, l'autre moitié est supérieure.

> ⚠️ [doute : pour l'interprétation, le transcript dit « la moitié des clients font moins de 12 000, l'autre moitié plus ». L'exemple du syllabus porte sur des points sur 20 (Mé = 12). Soit l'enseignante a pris un autre exemple au tableau, soit le transcript a déformé. La phrase type reste la même : « la moitié … moins de [Mé], l'autre moitié plus ».]

> ⚠️ [doute : une question a été posée en classe — « à l'examen, on doit utiliser la formule ou l'autre façon ? ». La réponse est inaudible dans le transcript. À redemander.]

#### 3.2 Nombre pair de données

Démarche : même début (ordre croissant), mais il n'y a pas un terme du milieu, il y en a **deux**. On prend la valeur entre les deux : **(a + b) / 2**.

**Avec la formule** : on prend le terme de rang **n / 2** et le terme de rang **n / 2 + 1**, et on en fait la **moyenne** (la demi-somme).

Exemple du syllabus : 12, 14, 10, 6, 18, 13. Rangés : 6, 10, **12**, **13**, 14, 18. n = 6 → n / 2 = **3ᵉ terme** (12) et n / 2 + 1 = **4ᵉ terme** (13) → (12 + 13) / 2 → **Mé = 12,5**.

### 4. Série distribuée — variable discrète

Exemple utilisé : le **nombre d'enfants** (exercice III.1, n = 120 personnes).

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

Le raisonnement de l'enseignante : les 120 personnes sont **rangées en file**, par ordre croissant de leur réponse. On cherche **ce qu'a répondu la personne du milieu**. La moitié des personnes a répondu cette valeur ou moins, l'autre moitié cette valeur ou plus.

Démarche :
1. **Chercher la position du milieu** : n / 2 = 120 / 2 = **60** → on cherche la **60ᵉ et la 61ᵉ personne**.
2. **Utiliser soit les effectifs cumulés (Nᵢ), soit les fréquences cumulées (Fᵢ).**
3. **Chercher dans quelle catégorie on atteint n / 2.** La médiane est la valeur **xᵢ** de cette catégorie.

**Méthode 1 — les effectifs cumulés.** On ajoute les personnes ligne après ligne : 2 personnes ont 0 enfant ; j'ajoute les 4 qui ont 1 enfant, j'arrive à la 6ᵉ personne ; j'ajoute les 6 qui en ont 2, j'arrive à la 12ᵉ ; puis 25, puis 55. À 4 enfants, on n'en est qu'à la **55ᵉ personne** : la 60ᵉ n'est pas encore atteinte. J'ajoute les 15 personnes qui ont répondu 5 enfants : j'arrive à la **70ᵉ**. Les personnes de la 56ᵉ à la 70ᵉ ont toutes répondu 5 : la 60ᵉ et la 61ᵉ sont **forcément dedans**.
→ **Mé = 5 enfants.**

**Méthode 2 — les fréquences cumulées.** On calcule d'abord les fréquences : **fᵢ = nᵢ / n** (exemple : 2 / 120 = 1,67 %), puis on les cumule (**Fᵢ**). On cherche la **première ligne qui atteint 50 %** : à 4 enfants, F = 45,83 % (pas encore) ; à 5 enfants, F = **58,33 %**.
→ **Mé = 5 enfants.**

**Les deux méthodes fonctionnent toujours.** On choisit la sienne.

**Interprétation** : la moitié des 120 personnes âgées de 25 à 45 ans ont 5 enfants ou moins vivant sous leur toit.

#### 4.1 Détermination graphique (variable discrète)

- Pour représenter les effectifs d'une variable discrète : le **diagramme en bâtonnets**. Les bâtonnets **ne se touchent jamais**.
- Pour trouver la médiane : le **diagramme des effectifs cumulés** ou des **fréquences cumulées** — abscisse = **xᵢ**, ordonnée = **Fᵢ** (ou Nᵢ). On le construit **sur base du tableau** déjà calculé : on reporte simplement les valeurs trouvées.
- Construction dite en classe : on place un point, on trace une ligne, un point, et ensuite on relie.
- Lecture de la médiane : on part de **50 % sur l'axe des ordonnées**, on trace une **horizontale** ; **là où elle intercepte** le graphique, on descend à la verticale et on lit la valeur sur l'axe des abscisses → **5**.

> ⚠️ [doute : la note dit pour ce diagramme « ils se touchent », et le transcript « un point, une ligne, un point, puis on relie ». Au chapitre 02 (§ 7.3), le titulaire dessinait un **escalier** : un palier horizontal jusqu'à juste avant la valeur suivante. Reste à confirmer si l'enseignante relie aussi les paliers par des traits verticaux.]

### 5. Série distribuée — variable continue

Exemple utilisé : le **shopping** (exercice III.2, n = 180 personnes). L'enseignante a annoncé qu'elle reprendra **chaque fois l'exemple des enfants pour le discret et celui du shopping pour le continu**.

Le début est **le même** qu'en discret : on calcule les effectifs cumulés ou les fréquences cumulées, et on cherche le milieu (180 / 2 = la **90ᵉ personne** : combien dépense-t-elle ?). En continu, l'enseignante travaille avec les **fréquences cumulées Fᵢ** (en discret, elle avait utilisé les Nᵢ).

**Le tableau.** On ne reçoit que **les deux colonnes grises** (les classes et les nᵢ) ; **c'est à nous de calculer le reste**.

| Prix (€) | nᵢ | fᵢ | Fᵢ |
|---|---|---|---|
| [50 ; 100[ | 12 | 6,67 % | 6,67 % |
| [100 ; 150[ | 28 | 15,56 % | 22,22 % |
| [150 ; 250[ | 62 | 34,44 % | 56,67 % |
| [250 ; 350[ | 38 | 21,11 % | 77,78 % |
| [350 ; 500[ | 40 | 22,22 % | 100,00 % |
| **Total** | **180** | **100 %** | |

Calcul : 12 / 180 = 6,67 % ; 28 / 180 = 15,56 % ; on cumule : 6,67 + 15,56 = 22,22 %…

**Lire un Fᵢ.** Interprétation donnée en classe : **22,22 % des personnes dépensent moins de 150 €.** (Le Fᵢ se lit à la **borne supérieure** de la classe.)

**Démarche en 3 étapes** (syllabus) :
a) Calculer les Nᵢ ou les Fᵢ (et donc les fᵢ).
b) Déterminer la **classe médiane** : la première classe pour laquelle l'effectif cumulé atteint n / 2, ou celle pour laquelle **Fᵢ ≥ 50 %**.
c) Calculer la valeur de la médiane par **interpolation linéaire** au sein de cette classe.

#### 5.1 La classe médiane

La classe médiane est **l'intervalle (la fourchette de prix) dans lequel se trouve la personne qui fait le 50ᵉ pourcentage** — le 50 % « acquis ».

- Jusqu'à 150 €, on n'a que **22,22 %** des personnes : la personne du 50ᵉ pourcentage n'est pas encore là.
- On ajoute les **34,44 %** de personnes qui dépensent entre 150 et 250 € : on arrive à **56,67 %**. On a dépassé 50 %.

→ **Classe médiane = [150 ; 250[.** On sait que la personne du milieu dépense **entre 150 et 250 €**, mais **on ne sait pas encore combien exactement**. C'est l'interpolation qui va le dire.

#### 5.2 L'interpolation linéaire

**Interpoler**, c'est trouver **où se trouve exactement le 50ᵉ pourcentage** à l'intérieur de la classe médiane. On suppose que les personnes sont réparties uniformément dans la classe, donc on raisonne **proportionnellement** : la part de la classe qu'on parcourt en euros est la même que la part qu'on parcourt en pourcentage.

**Formule** :

$$\frac{Mé - x_a}{x_b - x_a} = \frac{50\,\% - y_a}{y_b - y_a}$$

| Lettre | Ce que c'est | Shopping |
|---|---|---|
| **xₐ** | la **borne inférieure** de la classe médiane | 150 |
| **x_b** | la **borne supérieure** de la classe médiane | 250 |
| **yₐ** | le Fᵢ de **la classe juste avant** la classe médiane | 22,22 % |
| **y_b** | le Fᵢ de **la classe médiane** | 56,67 % |

Repère dans le tableau : yₐ est **toujours sur la ligne au-dessus** de la classe médiane, parce que c'est un pourcentage cumulé plus petit (en dessous de 50 %).

**Le calcul, étape par étape :**

1. On remplace : (Mé − 150) / (250 − 150) = (50 − 22,22) / (56,67 − 22,22)
2. On calcule chaque différence : (Mé − 150) / 100 = 27,78 / 34,45
3. Le 100 passe de l'autre côté (il multiplie) : Mé − 150 = 100 × 27,78 / 34,45 ≈ 80,64 (80,645 avec les valeurs non arrondies)
4. Le 150 passe de l'autre côté (en plus) : Mé = 150 + 80,645

→ **Mé ≈ 230,65 €** (résultat donné par l'enseignante ; le syllabus écrit 230,64 €, voir le doute ci-dessous).

L'enseignante a mis les pourcentages **sur 100** pour travailler avec des fractions : 27,78 / 100 divisé par 34,45 / 100, les « / 100 » s'annulent, le résultat est le même. **Attention aux parenthèses** : à gauche, c'est **(Mé − xₐ)** en entier.

> ⚠️ [doute : en classe, une étudiante a repéré une erreur au tableau — « c'est Mé − Xa ». Probablement le membre de gauche écrit sans le − xₐ. Retenir la formule ci-dessus, avec (Mé − xₐ).]

> ⚠️ [doute sur l'arrondi : l'enseignante a donné **230,65 €**, le syllabus écrit **230,64 €**. Les deux sont justes selon l'arrondi : avec les pourcentages arrondis (27,78 / 34,45) on tombe sur 230,64 ; avec les valeurs exactes on tombe sur 230,645, arrondi à 230,65. À faire confirmer : quel arrondi est attendu à l'examen.]

**Interprétation** : **la moitié des personnes interrogées dépensent moins de 230,65 € par mois pour leurs tenues vestimentaires, accessoires et chaussures ; l'autre moitié dépense plus.** C'est la même phrase type que pour le tableau. **Ne surtout pas oublier l'unité** (les euros, avec les centimes).

#### 5.3 Détermination graphique (variable continue)

Il y a **deux manières** de trouver la médiane : **par calcul** (ce qu'on vient de faire) ou **graphiquement**.

- On trace le **diagramme des fréquences cumulées** : abscisse = **la borne supérieure** de chaque classe, ordonnée = **Fᵢ**. On prend **toujours le chiffre de droite** de la classe (la borne supérieure), **jamais celui de gauche** : pour [150 ; 250[, le point se place à 250.
- On part de **50 %** sur l'axe des ordonnées, on trace une **horizontale** jusqu'à la courbe, puis on **descend** : on lit une **estimation** de la médiane sur l'axe des abscisses.
- Cette estimation doit **correspondre au calcul**. Si le graphique et le calcul ne tombent pas au même endroit, il y a une erreur quelque part.

Ajout du syllabus : géométriquement, la médiane est la valeur d'abscisse correspondant à la **verticale qui divise le polygone des effectifs en deux parties d'aires équivalentes**.

> ⚠️ [doute — notation des classes : un passage (surtout des échanges entre étudiants) explique les crochets. Lecture retenue : dans [150 ; 250[, le crochet tourné « dos au chiffre » à 250 veut dire que **250 n'est pas compris** (il appartient à la classe suivante). Une classe sans fin aurait une flèche vers la droite. Le transcript est très haché — à vérifier.]

### 6. La propriété de la médiane

**La propriété essentielle de la médiane est l'absence d'influence des termes extrêmes sur sa valeur.** L'enseignante a dit que c'était **très important**.

**La médiane est une valeur réelle.** Conséquence dite en classe : à la fin d'un calcul, **ne surtout pas oublier les unités** (les euros, les centimes).

> ⚠️ [doute : le lien entre « valeur réelle » et « ne pas oublier les unités » vient du transcript, qui est haché à cet endroit. À faire préciser.]

### 7. Suite annoncée

Le transcript s'arrête sur l'arrivée des **quartiles** (« Q1 »). Syllabus § 1.3 : les quartiles, déciles et centiles se calculent avec **la même méthode que la médiane**, et se déterminent graphiquement de la même façon (Q1 = 25 %, Q3 = 75 %, D6 = 60 %, C95 = 95 %).

## Fiche

**Médiane** = le terme central des données rangées par ordre croissant. Idée : **50 %, la moitié**.

**Toujours en premier : ranger par ordre croissant.**

| Cas | Méthode | Exemple |
|---|---|---|
| Brute, n impair | terme de rang (n + 1) / 2 | 6, 10, **12**, 14, 18 → Mé = 12 |
| Brute, n pair | moyenne des termes de rang n / 2 et n / 2 + 1 | 3ᵉ et 4ᵉ de 6 → (12 + 13) / 2 = 12,5 |
| Discrète | n / 2, puis première catégorie où Nᵢ ≥ n / 2 (ou Fᵢ ≥ 50 %) → Mé = son xᵢ | enfants : 60ᵉ personne → Mé = 5 |
| Continue | 1) Fᵢ · 2) classe médiane (1ʳᵉ classe où Fᵢ ≥ 50 %) · 3) interpolation | shopping : [150 ; 250[ → Mé ≈ 230,65 € |

**Interpolation** : (Mé − xₐ) / (x_b − xₐ) = (50 % − yₐ) / (y_b − yₐ)
- xₐ, x_b = bornes de la classe médiane
- yₐ = Fᵢ de la classe juste avant (ligne au-dessus) · y_b = Fᵢ de la classe médiane

**Graphique** (discret ou continu) : diagramme des fréquences cumulées → 50 % sur l'axe des ordonnées → horizontale → on descend → Mé. En continu, abscisse = **borne supérieure** (le chiffre de droite). **Zéro calcul.**

**Interprétation type** : « La moitié des [population] [verbe] moins de [Mé + unité], l'autre moitié plus. »

**Propriété** : la médiane n'est pas influencée par les termes extrêmes. C'est une valeur réelle : **toujours l'unité**.

## À retenir par cœur

**Définition** : lorsque les termes statistiques sont rangés par ordre croissant, la médiane est le terme central.

**Série brute** : la médiane est le terme du milieu ou la demi-somme des termes centraux, suivant que le nombre de termes est impair ou pair.
- n impair : valeur du terme de rang **(n + 1) / 2**.
- n pair : demi-somme des termes de rang **n / 2** et **n / 2 + 1**.

**Série distribuée** : la médiane est la valeur de la variable dans la catégorie où on atteint la moitié de l'échantillon, ou la valeur de la variable correspondant à une fréquence cumulée de **50 % (acquise)**.

**Variable continue — 3 étapes** : a) calculer Nᵢ ou Fᵢ · b) déterminer la **classe médiane** (première classe où l'effectif cumulé atteint n / 2, ou Fᵢ ≥ 50 %) · c) calculer la médiane par **interpolation linéaire** dans cette classe.

**Formule d'interpolation** (pas de formulaire à l'examen) :

$$\frac{Mé - x_a}{x_b - x_a} = \frac{50\,\% - y_a}{y_b - y_a}$$

**Graphique** : la médiane est l'abscisse du point dont l'ordonnée vaut 50 % sur le graphique des fréquences cumulées.

**Propriété** : la propriété essentielle de la médiane est **l'absence d'influence des termes extrêmes** sur sa valeur. La médiane est une valeur réelle.

## Questions du prof

- **Propriété de la médiane : « très important »** (absence d'influence des termes extrêmes).
- **Détermination graphique à l'examen** : si on demande la détermination graphique, on **construit le graphique** à partir du tableau et on **lit** la médiane — **zéro calcul**.
- **Forme de l'exercice, redite** : on reçoit **les deux colonnes grises** (classes ou valeurs, et nᵢ) ; **le reste du tableau est à calculer**.
- **Unités obligatoires** dans le résultat et dans l'interprétation (euros, centimes).
- **Interprétation** : même phrase type pour le calcul, le tableau et le graphique.
- En discret, **les deux méthodes (Nᵢ ou Fᵢ) fonctionnent toujours** : choisir la sienne.
- Graphique des fréquences cumulées en continu : **toujours la borne supérieure**, jamais le chiffre de gauche.
- Exemples fixes de l'enseignante : **les enfants** pour le discret, **le shopping** pour le continu — à connaître par cœur, ils reviendront pour chaque paramètre.
- ⚠️ À redemander : formule ou méthode intuitive à l'examen (série brute) · arrondi attendu (230,64 ou 230,65) · le diagramme cumulé discret relie-t-il les paliers.
