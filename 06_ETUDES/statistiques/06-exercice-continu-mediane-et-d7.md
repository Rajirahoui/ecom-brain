---
type: cours
matiere: statistiques
chapitre: 06
title: Exercice sur une variable continue (n = 518) — fréquences, médiane par interpolation, décile D7
date_cours: ⚠️ non donnée (déposé le 2026-11-21)
source: raw/cours/statistiques/2026-11-21-cours-06-notes.md + raw/cours/statistiques/2026-11-21-cours-06-transcript.md
support_prof: non (la feuille d'exercice n'a pas été transmise ; repère : syllabus p. 32)
enseignante: la seconde enseignante (« la prof », « Madame »), comme aux chapitres 03 à 05
bruit_ecarte: 27
updated: 2026-11-26
tags: [etudes, statistiques]
---

# Exercice sur une variable continue : fréquences, médiane par interpolation, décile D7

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant les notes de Raji et le transcript audio. Comme au chapitre 05, la séance est un **exercice fait par les étudiants**, mais cette fois sur une **variable continue** (des classes). Le transcript capte surtout les calculs entre étudiants ; la voix de l'enseignante n'apparaît que par moments (classe médiane, interpolation linéaire, renvoi au syllabus p. 32, longueur de référence). **La feuille d'exercice manque** : seules les deux premières classes du tableau sont connues.

## Le cours

### 1. L'énoncé

- **n = 518** personnes interrogées.
- Le **caractère étudié** est un **taux**. ⚠️ [doute : le transcript dit « le pourcentage de personnes qui avait ce taux d'incline » puis « la moitié des individus ont un taux d'acc… ». Les classes 0 à 0,3 puis 0,3 à 0,5 font penser au **taux d'alcoolémie** (en g/L). À vérifier sur la feuille.] → **Confirmé au chapitre 07** : taux d'alcoolémie, en grammes.
- Les valeurs sont données **en intervalles** : c'est une **série distribuée**, **variable continue**.

### 2. Construire le tableau

On part des colonnes reçues (les classes et les nᵢ) et on calcule le reste, comme au tableau du syllabus p. 32.

**Les colonnes** (notes de Raji) :
- **nᵢ** = l'**effectif** = le **nombre de personnes** dans la classe.
- **fᵢ** = la **fréquence**, en **pourcentage**.
- Pour trouver fᵢ : **fᵢ = nᵢ / n × 100**, pour **chaque case**. Exemple : 156 / 518 × 100 = **30,12 %**.
- Fᵢ = les fréquences **cumulées** : on additionne les fᵢ ligne après ligne. La dernière classe arrive à **100 %**.
- La ligne **Total** n'a pas de cumul : c'est la somme des nᵢ (= n = 518) et la somme des fᵢ (= 100 %).

**Ce que le transcript donne du tableau** :

| Classe (taux) | nᵢ | Nᵢ | fᵢ | Fᵢ | Longueur |
|---|---|---|---|---|---|
| [0 ; 0,3[ | 156 | 156 | 30,12 % | 30,12 % | 0,3 |
| [0,3 ; 0,5[ | 213 | 369 | 41,12 % | 71,24 % | 0,2 |
| classes suivantes | ⚠️ | ⚠️ | ⚠️ | ⚠️ → 100 % | ⚠️ |
| **Total** | **518** | | **100 %** | | |

⚠️ [doute : seules les deux premières lignes sont sûres. nᵢ = 213 vient du transcript (« tu prends ton truc 213 ») et colle avec fᵢ = 41,12 % (213 / 518) et Fᵢ = 71,24 % (cité deux fois). Les chiffres « 98 », « 85 », « 63,98 », « 89,75 » apparaissent sans qu'on sache de quelle ligne. Compléter avec la feuille.]

**La longueur de chaque classe** = borne supérieure − borne inférieure : entre 0 et 0,3, ça vaut **0,3** ; entre 0,3 et 0,5, ça vaut **0,2** ; « tu fais ça pour tout ».

Question de l'enseignante à la classe : « Dans toutes vos longueurs, **quel est le plus grand nombre qui les divise** ? » → c'est la **longueur de référence = le PGCD** des longueurs (chapitre 02 § 8.1). Elle sert à calculer la **densité** pour le mode et l'histogramme d'une variable continue. ⚠️ [doute : le transcript coupe la phrase (« qui est le plus grand nombre qui les… »). La suite (yᵢ, densités, mode) n'est pas dans le transcript.]

### 3. Le schéma du syllabus, rappelé par l'enseignante

« Dans le syllabus, je fais chaque fois le calcul pour une **série brute**, puis pour une **série distribuée** (quand on a les tableaux). Et pour une série distribuée, pour une **variable discrète** et pour une **variable continue**. » L'exercice modèle est **page 32**.

Conséquence : avant de calculer, on cherche **dans quel cas on est**. Les formules ne sont **pas les mêmes** en discret et en continu (une étudiante : « tu calcules pas de la même manière »).

### 4. La médiane d'une variable continue

**Rappel de l'enseignante** : la médiane, c'est la valeur telle que **50 % des gens sont en dessous** et **50 % des gens sont au-dessus**. Elle représente le **terme du milieu**. On cherche **la personne qui fait le 50ᵉ pourcentage**.

**Étape 1 — trouver la classe médiane.** Phrase du syllabus lue en classe : la classe médiane est **la première classe dont l'effectif cumulé atteint n / 2**, ou **celle pour laquelle la fréquence cumulée est plus grande ou égale à 50 %**.

- Avec les **Nᵢ** : n / 2 = 518 / 2 = **259**. À 0,3, Nᵢ = 156 : la 259ᵉ personne n'est pas encore atteinte. À 0,5, Nᵢ = 369 : elle est dépassée.
- Avec les **Fᵢ** : à 0,3, Fᵢ = 30,12 % (pas encore 50 %). À 0,5, Fᵢ = 71,24 % (50 % atteint).

→ **Classe médiane = [0,3 ; 0,5[.** L'enseignante : « je sais que je suis ici, donc c'est la classe médiane ».

À ce stade, **on n'a pas encore la médiane**. On sait seulement que la personne du milieu a un taux entre 0,3 et 0,5. Erreur entendue en classe : « t'as trouvé l'intervalle dans lequel il était, mais t'as pas trouvé la médiane ».

**Étape 2 — l'interpolation linéaire.** L'enseignante : « on sait bien qu'on est entre 0,3 et 0,5, et on se dit que **les personnes sont réparties de manière linéaire** » dans cet intervalle : c'est la **droite qui passe par les deux points** de la classe, (0,3 ; 30,12 %) et (0,5 ; 71,24 %). Avec ça, on **estime** où se trouve exactement le 50ᵉ pourcentage.

⚠️ [doute : l'enseignante dit aussi « c'est une autre façon de voir les choses », « c'est une technique plus rapide », « différemment dans la théorie ». Le transcript ne dit pas par rapport à quoi. Les notes de Raji parlent de **deux façons** : 1) trouver l'intervalle avec les cumulés, 2) l'interpolation. Lecture retenue : ce sont les deux étapes d'un même calcul, l'étape 2 donne la valeur exacte.]

**La formule** (la même qu'au chapitre 03) :

$$\frac{Mé - x_a}{x_b - x_a} = \frac{50\,\% - y_a}{y_b - y_a}$$

- xₐ = 0,3 (début de la classe médiane), x_b = 0,5 (fin de la classe médiane)
- yₐ = 30,12 % (Fᵢ de la classe **d'avant**), y_b = 71,24 % (Fᵢ de la classe médiane)

Notes de Raji : « (médiane − le début) divisé par (la fin − le début), puis la formule ; tu poses l'équation et ça donne la médiane ». Une étudiante : « tu remplaces tout par ce qui est dans la formule, puis tu fais l'équation, tu simplifies, et ça donne la médiane ».

**Le calcul :**

1. On remplace : (Mé − 0,3) / (0,5 − 0,3) = (50 − 30,12) / (71,24 − 30,12)
2. On calcule chaque différence : (Mé − 0,3) / 0,2 = **19,88 / 41,12** (astuce de la classe : 50 − 30 = 20, puis − 0,12 → 19,88)
3. Le 0,2 passe de l'autre côté (il multiplie) : Mé − 0,3 = 0,2 × 0,4835 = 0,0967
4. Le 0,3 passe de l'autre côté (en plus) : Mé = 0,3 + 0,0967 = **0,3967**

→ **Mé ≈ 0,39** (réponse donnée en classe).

⚠️ [doute sur l'arrondi : le calcul donne 0,3967. Arrondi à deux décimales, ça fait **0,40** ; la classe a écrit **0,39** (chiffres coupés, pas arrondis). Même question qu'au chapitre 03 (230,64 ou 230,65) : demander à l'enseignante combien de décimales et si on arrondit.]

**Interprétation** (entendue en classe, phrase obligatoire d'après les notes de Raji : « la réponse en phrase, il en faut une ») : **la moitié des individus ont un taux inférieur à 0,39 ; l'autre moitié a un taux supérieur.** ⚠️ [doute : ajouter l'unité du taux quand l'énoncé sera connu.]

**Erreur entendue en classe** : prendre « les deux chiffres au milieu » et en faire la moyenne (exemple : la moitié de 71 et de 89,75). L'enseignante a répondu : « regarde cet exercice-là, c'est pour une **série brute** ». La moyenne des deux termes du milieu (rangs n / 2 et n / 2 + 1) ne vaut que pour une série brute avec un nombre pair de données. Pour un tableau en classes : classe médiane puis interpolation.

### 5. Le décile D7

Explication entendue en classe : « On a la médiane, qui est à **50 %**. Le **décile 7**, c'est : on divise **en 10** et on prend le **septième** » → **70 %**.

En effectifs : « 518 ÷ 10 × 7 » → on cherche la **362,6ᵉ personne**.

**Étape 1 — la classe du D7.** À 0,3, Nᵢ = 156 (Fᵢ = 30,12 %) : pas encore. À 0,5, Nᵢ = 369 (Fᵢ = 71,24 %) : atteint. → **Classe du D7 = [0,3 ; 0,5[**, la même que celle de la médiane (« on va dans le même intervalle »).

**Étape 2 — l'interpolation**, avec la même formule, en remplaçant 50 % par 70 % :

1. (D7 − 0,3) / (0,5 − 0,3) = (70 − 30,12) / (71,24 − 30,12)
2. (D7 − 0,3) / 0,2 = 39,88 / 41,12
3. D7 − 0,3 = 0,2 × 0,9698 = 0,1940
4. D7 = 0,3 + 0,1940 = **0,4940**

→ **D7 ≈ 0,49.**

⚠️ [doute : le transcript donne la démarche (70 %, 518 ÷ 10 × 7) mais **pas le résultat**. Le calcul ci-dessus est refait à partir du tableau et de la formule de la médiane. Vérifier avec la correction.]

**Interprétation** (même gabarit que la médiane) : **70 % des individus ont un taux inférieur à 0,49 ; 30 % ont un taux supérieur.**

**Différence avec le chapitre 05** : en variable **discrète**, le D7 est directement la valeur xᵢ où Fᵢ atteint 70 % (D7 = 6 SMS), sans calcul. En variable **continue**, on trouve d'abord la classe, puis on **interpole**.

### 6. Suite de l'exercice

Questions citées par la classe, dans l'ordre : **médiane, D7, moyenne arithmétique**, puis le **mode** (« on fait le mode là »). Le transcript s'arrête au calcul des longueurs de classe et de la longueur de référence (§ 2). ⚠️ [doute : le mode et la moyenne ne sont pas dans le transcript, ni leur méthode en continu, ni leur résultat.] → **La moyenne est au chapitre 07** : x̄ = 251,75 / 518 ≈ 0,486 g par personne.

## Fiche

- **Ordre de travail** : brute ou distribuée ? → discrète ou continue ? → tableau comme p. 32 → chaque paramètre + **sa phrase d'interprétation**.
- **fᵢ = nᵢ / n × 100**, pour chaque ligne. Fᵢ = cumul des fᵢ, finit à 100 %.
- **Longueur d'une classe** = borne sup − borne inf. **Longueur de référence** = le plus grand nombre qui divise toutes les longueurs (PGCD).
- **Médiane, variable continue** :
  1. n / 2 dans les Nᵢ, ou 50 % dans les Fᵢ → **classe médiane** = première classe qui atteint la moitié.
  2. **Interpolation** dans cette classe : (Mé − xₐ) / (x_b − xₐ) = (50 − yₐ) / (y_b − yₐ).
  3. La classe n'est **pas** la réponse : la réponse est une **valeur**.
- **Décile Dₖ, variable continue** : même démarche, avec **k × 10 %** (ou k × n / 10 en effectifs) à la place de 50 %.
- **Exercice n = 518** : classe médiane [0,3 ; 0,5[ → Mé ≈ 0,39 (0,3967) · D7 ≈ 0,49 ⚠️ (calcul refait).
- **Piège** : « moyenne des deux termes du milieu » = série brute seulement.

## À retenir par cœur

- **fᵢ = nᵢ / n × 100**
- **Classe médiane** : la première classe dont l'effectif cumulé atteint n / 2, ou celle pour laquelle la fréquence cumulée est plus grande ou égale à 50 %.
- **Interpolation de la médiane** : (Mé − xₐ) / (x_b − xₐ) = (50 % − yₐ) / (y_b − yₐ)
  - xₐ, x_b = bornes de la classe médiane ; yₐ = Fᵢ de la classe d'avant ; y_b = Fᵢ de la classe médiane.
- **Décile Dₖ** : k × 10 % (D7 → 70 %) ; en effectifs, k × n / 10 (D7 → 518 × 7 / 10 = 362,6ᵉ personne).
- **Interprétation de la médiane** : « La moitié des [individus] ont [un taux] inférieur à [Mé] ; l'autre moitié a [un taux] supérieur. »
- **Interprétation de D7** : « 70 % des [individus] ont [un taux] inférieur à [D7] ; 30 % ont [un taux] supérieur. »

## Questions du prof

- L'exercice à refaire est **à la page 32 du syllabus** (tableau modèle).
- Le syllabus traite chaque paramètre en **série brute**, puis en **série distribuée** (discrète, puis continue) : il faut savoir dans quel cas on est.
- Chaque résultat se donne **avec une phrase d'interprétation** (notes de Raji).
- « Dans toutes vos longueurs, quel est le plus grand nombre qui les divise ? » : la longueur de référence, à savoir trouver.
- ⚠️ À demander : l'arrondi attendu (0,39 ou 0,40), l'unité du taux, le reste du tableau, la correction du D7, du mode et de la moyenne.
