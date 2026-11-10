---
type: cours
matiere: statistiques
chapitre: 04
title: La moyenne arithmétique — série brute, variable discrète, variable continue (et quel graphique pour quel paramètre)
date_cours: 2026-11-05
source: raw/cours/statistiques/2026-11-05-cours-04-notes.md + raw/cours/statistiques/2026-11-05-cours-04-transcript.md
support_prof: raw/cours/statistiques/2026-09-17-syllabus-Q1.pdf (Chapitre I, 3. La moyenne arithmétique + tableau de synthèse paramètres / graphiques)
enseignante: la seconde enseignante (« Madame »), comme au chapitre 03
bruit_ecarte: 34
updated: 2026-11-05
tags: [etudes, statistiques]
---

# La moyenne arithmétique

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant les notes de Raji, le transcript audio et le syllabus (Chapitre I, § 3 La moyenne arithmétique, et le tableau de synthèse « paramètres et graphiques »). Premier cours après les vacances de Toussaint. L'enseignante rappelle la médiane et le mode, puis donne le **troisième paramètre de l'ordre de grandeur : la moyenne arithmétique**, dans les trois cas (brute, discrète, continue), avec son graphique et sa première propriété.

## Le cours

### 1. Rappel : les deux premiers paramètres

- **La médiane** : on range la série de la plus petite valeur à la plus grande et on garde l'élément du milieu. Sa valeur est la médiane (voir chapitre 03).
- **Le mode** : la valeur qui revient le plus souvent, la réponse la plus souvent donnée dans le panel de répondants. Sur le graphique, on trouve le mode **sans calcul préalable** : on le lit sur le **diagramme en bâtonnets** (ou sur le polygone).

Repère du syllabus (§ 2) : « Dans une série statistique donnée, le mode est la valeur correspondant à la plus haute fréquence. » Exemple des enfants : **Mo = 4 enfants** (30 personnes, l'effectif le plus élevé).

**Le troisième paramètre est la moyenne arithmétique.** Quand les trois paramètres auront été vus, l'enseignante fera faire **des exercices comme ceux de l'examen**.

### 2. Définition

**La moyenne arithmétique, notée x̄, est égale à la somme des valeurs observées divisée par le nombre d'observations.** Elle donne la **tendance moyenne**.

### 3. Rappel : série brute ou série distribuée

L'enseignante repose la distinction, parce que c'est elle qui décide de la formule à utiliser. Elle a insisté : « c'est la première chose que vous devez faire ».

- **Série brute** : une série pour laquelle on **énumère simplement les valeurs observées**, sans classement.
- **Série distribuée** : un **tableau**. En première colonne, les valeurs observées, rangées par ordre croissant (**xᵢ**). En deuxième colonne, en vis-à-vis, le nombre de fois qu'elles ont été observées (**nᵢ**). C'est simplement une autre présentation, plus facile pour synthétiser l'information.

Dans la série distribuée, deux cas :

- **Variable discrète** : un **nombre fini** de valeurs observées. On peut anticiper facilement les réponses possibles. Exemples de l'enseignante : le **nombre de sandwiches** mangés en une semaine, le **nombre de frères et sœurs** (réponses de 0 à 7, pas plus).
- **Variable continue** : un **nombre infini** de valeurs. Exemple de l'enseignante : **combien d'argent vous gagnez par mois** (travail étudiant et argent de poche). On n'aura pas deux fois la même réponse, autant de réponses que d'étudiants dans la classe. Rappel : **on les met dans des intervalles** (des classes). Avec 50 étudiants, la liste des 50 montants ne donne aucune vision. Le tableau par classes donne un condensé de l'information.

### 4. Série brute

On additionne toutes les valeurs, de la première à la dernière, et on divise par le nombre de valeurs **n**.

$$\bar{x} = \frac{x_1 + x_2 + \dots + x_n}{n} = \frac{\sum_{i=1}^{n} x_i}{n}$$

**Lire le symbole Σ (somme)** :
- sous le Σ, **i = 1** : **i sert de compteur**, il part de la première valeur ;
- au-dessus du Σ, **n** : le compteur va jusqu'à la dernière valeur ;
- Σ xᵢ = x₁ + x₂ + x₃ + … + xₙ.

**Exemple : les températures** (syllabus § 3.1.1, mêmes données que pour le mode) : 14°, 17°, 17°, 15°, 18°, 16°, 17° à midi, n = 7.

x̄ = (14 + 17 + 17 + 15 + 18 + 16 + 17) / 7 = 114 / 7 = **16,2857… ≈ 16,29 °C**

> ⚠️ [doute : le transcript dit « 16,28 », la note de Raji dit « 7,2857 degrés ». Le calcul donne 114 / 7 = 16,2857. La note a perdu le « 16 », et « 16,28 » est sans doute 16,2857 tronqué. À deux décimales, l'arrondi correct est **16,29**. Vérifier dans tes notes ce que l'enseignante a écrit au tableau.]

**Toujours noter l'unité** : la moyenne s'exprime dans la même unité que les xᵢ (ici des degrés).

### 5. Série distribuée — variable discrète

Exemple : **le nombre d'enfants** (exercice III.1, n = 120).

**Ce qui change par rapport à la série brute** : au lieu de faire « plus, plus, plus », on fait **une multiplication**. Raisonnement de l'enseignante :
- la valeur 0 apparaît 2 fois : au lieu de 0 + 0, on fait **0 × 2** ;
- la valeur 1 apparaît 4 fois : au lieu de 1 + 1 + 1 + 1, on fait **1 × 4** ;
- la valeur 2 apparaît 6 fois : **2 × 6** ;
- et ainsi de suite jusqu'à la dernière ligne.

On additionne ces produits : c'est le **numérateur**. Puis on divise, comme en série brute, par le nombre d'observations : la **somme de tous les nᵢ**, c'est-à-dire n.

$$\bar{x} = \frac{n_1 x_1 + n_2 x_2 + \dots + n_k x_k}{n_1 + n_2 + \dots + n_k} = \frac{\sum_{i=1}^{k} n_i x_i}{n}$$

- **k** = le **nombre de lignes** du tableau (le nombre de catégories). Le compteur i va de 1 à k.
- Entre les produits, en haut **et** en bas, ce sont des **plus** (une question posée en classe).
- Le syllabus l'appelle la moyenne **pondérée**, et donne aussi la forme avec les fréquences : x̄ = Σ fᵢxᵢ / Σ fᵢ.

| xᵢ | nᵢ | nᵢxᵢ |
|---|---|---|
| 0 | 2 | 0 |
| 1 | 4 | 4 |
| 2 | 6 | 12 |
| 3 | 13 | 39 |
| 4 | 30 | 120 |
| 5 | 15 | 75 |
| 6 | 27 | 162 |
| 7 | 15 | 105 |
| 8 | 7 | 56 |
| 9 | 1 | 9 |
| **Total** | **120** | **582** |

x̄ = 582 / 120 = **4,85 enfants** (soit presque 5).

**Interprétation** : les familles interrogées ont **en moyenne 4,85 enfants** vivant sous leur toit.

### 6. Série distribuée — variable continue

Exemple : **le shopping** (exercice III.2, n = 180 personnes).

> ⚠️ [doute : à l'oral, l'enseignante présente les 180 personnes comme donnant « le budget de dépense en vêtements pour leurs achats de Noël ». L'énoncé du syllabus est la dépense **par mois**, pour soi, en tenues vestimentaires, accessoires et chaussures. Pour l'interprétation, garder l'énoncé du syllabus.]

**Le problème.** Le principe ne change pas : pour la moyenne, il faudrait additionner les 180 montants et diviser par 180. Mais on ne connaît pas les réponses exactes : on sait seulement que 12 personnes dépensent entre 50 et 100 €, puisqu'on les a placées dans une classe.

**La solution : on « triche », entre guillemets.** On fait **comme si toutes les personnes d'une classe avaient donné la même valeur : le centre de la classe**.

**Centre de la classe** : xᵢ = (borne inférieure + borne supérieure) / 2.
Exemple : [50 ; 100[ → (50 + 100) / 2 = **75**. On fait comme si 12 personnes dépensaient 75 €.
Pour [100 ; 150[ : (100 + 150) / 2 = 125.

Ensuite, même formule qu'en discret : **nᵢ × xᵢ** pour chaque ligne, on additionne, on divise par la somme des nᵢ.

$$\bar{x} = \frac{\sum_{i=1}^{k} n_i x_i}{\sum_{i=1}^{k} n_i} \qquad (x_i = \text{centre de la classe } i)$$

| Prix (€) | nᵢ | xᵢ (centre) | nᵢxᵢ |
|---|---|---|---|
| [50 ; 100[ | 12 | 75 | 900 |
| [100 ; 150[ | 28 | 125 | 3 500 |
| [150 ; 250[ | 62 | 200 | 12 400 |
| [250 ; 350[ | 38 | 300 | 11 400 |
| [350 ; 500[ | 40 | 425 | 17 000 |
| **Total** | **180** | | **45 200** |

x̄ = 45 200 / 180 = **251,11 €**

**Interprétation** : les personnes interrogées dépensent **en moyenne 251,11 € par mois**.

**Arrondis** : garder un **maximum de chiffres significatifs pour les calculs intermédiaires**, et deux chiffres après la virgule dans le résultat.
> ⚠️ [doute : le transcript dit « maximum de chez papa significatif pour les calculs imprimondiels et deux chiff sera dans le… ». Lecture retenue : « maximum de chiffres significatifs pour les calculs intermédiaires, deux chiffres après la virgule dans le résultat ». Le terme existe bien dans le cours : le syllabus le définit p. 12 (« Les chiffres significatifs d'un nombre sont constitués de l'ensemble des nombres exacts, à l'exclusion des séries de zéros »). Si c'est bien ça, ça tranche aussi l'arrondi de la médiane du chapitre 03 : **230,65 €** (calcul sans arrondir en route).]

L'enseignante : « J'essaye que vous compreniez ce que les formules représentent. »

### 7. Quel graphique pour quel paramètre

**L'enseignante ne dira pas quel graphique faire. Vous devez savoir, en fonction du paramètre, quel graphique il faut faire.** Elle renvoie à la synthèse de tous les calculs et graphiques (le tableau de synthèse du syllabus).

**Pour la moyenne arithmétique** :
1. On **calcule** d'abord la moyenne.
2. On fait le graphique adéquat : le **polygone** ou le **diagramme des effectifs** (ordonnée = les nᵢ, abscisse = les xᵢ).
3. On **reporte la moyenne sur l'axe des abscisses** et on trace **une barre verticale** à cet endroit.

Rappel : le **polygone** est celui qui **relie les sommets** des bâtonnets.

**En continu, la subtilité, c'est la longueur des intervalles.** Les classes du shopping n'ont pas toutes la même longueur : l'ordonnée est la **densité**, pas l'effectif (voir chapitre 02 § 8.1). Densités du shopping : 12 · 28 · 31 · 19 · 13,33 (longueurs 50 / 50 / 100 / 100 / 150, référence = 50, yᵢ = 1 / 1 / 2 / 2 / 3). Le syllabus place la verticale de x̄ = 251,11 sur l'**histogramme ou le polygone des effectifs**.

**Tableau de synthèse du syllabus** (pour les trois paramètres vus) :

| Variable | Paramètre | Graphique | Abscisse | Ordonnée |
|---|---|---|---|---|
| Discrète | **Médiane** | fréquences cumulées (escalier) | valeurs xᵢ | Fᵢ |
| Discrète | **Mode** | diagramme en bâtons | valeurs xᵢ | nᵢ ou fᵢ |
| Discrète | **Moyenne** | polygone des effectifs (ou diagramme en bâtons) | valeurs xᵢ | nᵢ ou fᵢ |
| Continue | **Médiane** | fréquences cumulées | bornes supérieures | Fᵢ |
| Continue | **Mode** | histogramme | bornes des classes | **densité** |
| Continue | **Moyenne** | polygone des effectifs (ou histogramme) | **centres** des classes | **densité** |

Raisonnement donné en classe : la médiane se cherche avec les fréquences cumulées, donc **graphique des fréquences cumulées**. Pour la moyenne, on travaille avec les effectifs (les nᵢ), donc **polygone ou diagramme des effectifs**.

### 8. Propriété : la somme des écarts à la moyenne vaut zéro

**La somme des écarts positifs par rapport à la moyenne est égale à la somme des écarts négatifs** :

$$\sum (x_i - \bar{x}) = 0$$

**La démonstration faite en classe** :
1. On calcule la moyenne arithmétique.
2. On **compare chaque valeur observée à la moyenne** : x₁ − x̄, x₂ − x̄, x₃ − x̄, …
3. Certains écarts sont positifs (valeur au-dessus de la moyenne), d'autres négatifs (valeur en dessous).
4. On fait la somme de tous les écarts : on trouve **0**.

Illustration sur les températures (x̄ = 16,2857) :

| xᵢ | xᵢ − x̄ |
|---|---|
| 14 | −2,2857 |
| 17 | +0,7143 |
| 17 | +0,7143 |
| 15 | −1,2857 |
| 18 | +1,7143 |
| 16 | −0,2857 |
| 17 | +0,7143 |
| **Somme** | **0** |

Écarts positifs : 0,7143 × 3 + 1,7143 = **3,8571**. Écarts négatifs : 2,2857 + 1,2857 + 0,2857 = **3,8571**. Ils s'annulent.

> ⚠️ [doute : le transcript ne permet pas de savoir sur quel exemple l'enseignante a fait la démonstration (« le deuxième écart… le troisième écart, c'est par rapport à 14 »). Les chiffres ci-dessus sont refaits sur l'exemple des températures. La méthode est celle de la note de Raji : « x₁ − la réponse, x₂ − la réponse… ça montre l'écart de zéro ».]

### 9. Suite annoncée

Syllabus § 3.3.2 : la **relation entre médiane, mode et moyenne** (distribution symétrique : les trois coïncident ; aplatie à droite : Mo < Mé < x̄ ; aplatie à gauche : x̄ < Mé < Mo).

> ⚠️ [doute : la fin du transcript contient « mode, médiane et… » et « effectif… pour chaque classe ». L'enseignante a peut-être commencé cette relation. Le reste est inaudible, à vérifier dans tes notes.]

## Fiche

**Les 3 paramètres de l'ordre de grandeur** : médiane (le milieu) · mode (la valeur la plus fréquente) · **moyenne arithmétique** (somme des valeurs ÷ nombre d'observations).

**D'abord : série brute ou distribuée ? Discrète ou continue ?** C'est ça qui choisit la formule.

| Cas | Formule | Exemple |
|---|---|---|
| Brute | x̄ = Σ xᵢ / n | températures : 114 / 7 ≈ 16,29 °C |
| Discrète | x̄ = Σ nᵢxᵢ / Σ nᵢ | enfants : 582 / 120 = 4,85 enfants |
| Continue | x̄ = Σ nᵢxᵢ / Σ nᵢ avec xᵢ = **centre** de la classe | shopping : 45 200 / 180 = 251,11 € |

- i = compteur · n = nombre d'observations · k = nombre de lignes du tableau.
- Discret : on **multiplie** (nᵢ × xᵢ) au lieu d'additionner la même valeur plusieurs fois.
- Continu : on fait comme si tout le monde dans la classe avait répondu le **centre** = (borne inf + borne sup) / 2.
- **Unité toujours** (°C, enfants, €). Calculs intermédiaires sans arrondir, résultat à 2 décimales.

**Graphique de la moyenne** : polygone ou diagramme des effectifs (densité en continu) → verticale à x̄ sur l'axe des abscisses.

**Graphique selon le paramètre** : médiane → fréquences cumulées · mode → bâtonnets (discret) / histogramme (continu) · moyenne → polygone des effectifs.

**Propriété** : Σ(xᵢ − x̄) = 0. Les écarts positifs compensent exactement les écarts négatifs.

**Interprétation type** : « Les [population] [verbe] en moyenne [x̄ + unité]. »

## À retenir par cœur

**Définition** : la moyenne arithmétique, notée x̄, est égale à la somme des valeurs observées divisée par le nombre d'observations.

**Série brute** : x̄ = (x₁ + x₂ + … + xₙ) / n = Σ xᵢ / n. La moyenne s'exprime dans la même unité que les xᵢ.

**Série distribuée, variable discrète** (moyenne pondérée) : x̄ = (n₁x₁ + n₂x₂ + … + nₖxₖ) / (n₁ + n₂ + … + nₖ) = Σ nᵢxᵢ / n, ou x̄ = Σ fᵢxᵢ / Σ fᵢ.

**Série distribuée, variable continue** : on calcule la moyenne comme si toutes les données d'une classe avaient la valeur du centre de la classe. x̄ = Σ nᵢxᵢ / Σ nᵢ, xᵢ = centre de la iᵉ classe.

**Centre de classe** = (borne inférieure + borne supérieure) / 2.

**Propriété** : la somme des écarts positifs par rapport à la moyenne est égale à la somme des écarts négatifs : Σ(xᵢ − x̄) = 0.

**Les résultats des exemples fixes** : températures 16,29 °C · enfants 4,85 · shopping 251,11 €.

**Graphique** : on place la moyenne sur le polygone ou le diagramme des effectifs en traçant une verticale. En continu, ordonnée = densité.

## Questions du prof

- **« Je ne vous dis pas quel graphique il faut faire. Vous devez savoir, en fonction du paramètre, quel graphique vous devriez faire. »** Apprendre le tableau de synthèse du syllabus (§ 7).
- **Série brute ou série distribuée : « c'est la première chose que vous devez faire »** avant tout calcul.
- Après les trois paramètres (médiane, mode, moyenne) : **exercices comme à l'examen**.
- Pour la moyenne : on la **calcule d'abord**, puis on la **reporte** sur le diagramme avec une verticale.
- En continu, **la subtilité, c'est la longueur des intervalles** (densité).
- **Toujours noter l'unité** dans le résultat.
- **Arrondis** : maximum de chiffres significatifs dans les calculs intermédiaires, 2 décimales dans le résultat ⚠️ (transcript haché, voir § 6).
- La démonstration Σ(xᵢ − x̄) = 0 a été faite au tableau. ⚠️ [doute : le transcript contient « démonstrations pour l'examen » au milieu d'une conversation privée. Impossible de savoir si l'enseignante a dit que la démonstration est à connaître pour l'examen. Repère : le syllabus (p. 52) place sous la propriété 3.3.1 une rubrique « Démonstration » vide, à compléter en classe. À lui demander.]
- Les exemples fixes reviennent : **températures** (brute), **enfants** (discret), **shopping** (continu).
- ⚠️ [doute : la phrase « il n'y a jamais de R », déjà notée au chapitre 03, revient pendant l'écriture de la formule avec Σ. C'est peut-être une remarque sur sa façon d'écrire au tableau (une lettre qui ressemble à un R n'en est pas un). À vérifier.]
