---
type: cours
matiere: statistiques
chapitre: 08
title: La mesure interquartile · écart interquartile, coefficient interquartile, coefficient d'asymétrie (+ étendue réduite en variable continue)
date_cours: ⚠️ non donnée (probablement le jeudi 2026-12-03 ; déposé le 2026-12-05)
source: raw/cours/statistiques/2026-12-05-cours-08-notes.md + raw/cours/statistiques/2026-12-05-cours-08-transcript.md
support_prof: raw/cours/statistiques/2026-09-17-syllabus-Q1.pdf (Chapitre II § 2.2 B, § 3.1, § 3.2, § 3.3, pages 62 à 71)
enseignante: la seconde enseignante (« Madame »), comme aux chapitres 03 à 07
bruit_ecarte: ~100
updated: 2026-12-05
tags: [etudes, statistiques]
---

# La mesure interquartile : écart interquartile, coefficient interquartile, coefficient d'asymétrie

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant les notes de Raji, le transcript audio et le syllabus (pages 62 à 71). Le transcript est **surtout de la conversation entre étudiants** : le cours n'y passe que par morceaux. Les chiffres viennent du syllabus et des notes ; les insistances (« super important pour l'examen ») viennent de l'enseignante.

## Le cours

### 1. Reprise : l'étendue réduite à 80 % au centre, en variable continue

Rappel (chapitre 07, notes de Raji) : l'étendue réduite des données **centrée à 80 %** sert à **enlever les valeurs atypiques**. On enlève les **10 % les plus bas** et les **10 % les plus hauts**, parce qu'ils **ne sont pas représentatifs**. On coupe les extrémités.

**En variable continue** (exemple Shopping), on calcule les deux centiles **par interpolation linéaire**, « ce qu'on a appris au tout début d'année » (chapitre 03), puis on fait **simplement la différence entre les deux** :

- **C10 = 110,71 €**
- **C90 = 432,49 €**
- **C90 − C10 = 321,79 €**

**Interprétation** (syllabus p. 63) : « La série, lorsqu'elle est centrée et réduite aux 80 %, l'écart des dépenses pour les vêtements et chaussures s'élève à **321,79 €**. »

⚠️ [doute : le syllabus donne **D9 = 432,93 €** au Chapitre I (§ 1.3) et **C90 = 432,49 €** ici. D9 et C90 sont la **même** valeur (90 %). Le calcul par interpolation donne 432,49 €. Retenir 432,49 € ; le 432,93 est probablement une coquille.]

### 2. L'écart interquartile

**Définition** (syllabus § 3.1) : l'écart interquartile est un **paramètre de la dispersion autour de la médiane**. Il est défini par **Q3 − Q1**, la différence entre le troisième et le premier quartile. C'est **l'étendue des 50 % des données au centre** de la série.

Notes de Raji : la mesure interquartile, c'est l'étendue **centrée et réduite à 50 %**. On enlève 25 % en bas et 25 % en haut, il reste les 50 % du milieu.

**Séries brutes** : cette notion **n'est pas utilisée**. On l'utilise sur les **séries distribuées**.

#### 2.1 L'exemple des deux concessionnaires (syllabus p. 64)

Deux concessionnaires A et B. On a prélevé un échantillon de factures chez chacun. La médiane, Q1 et Q3 sont **donnés** :

| | A | B |
|---|---|---|
| Médiane | 120 € | 120 € |
| Q1 | 100 € | 20 € |
| Q3 | 180 € | 160 € |
| **Q3 − Q1** | **80 €** | **140 €** |

Ce que l'enseignante fait dire : pour les deux concessionnaires, **la moitié des factures est sous 120 €** et la moitié au-dessus. Chez un concessionnaire, **25 % des factures sont sous 100 €** ; chez l'autre, **25 % des factures sont sous 20 €**.

**Avant de comparer, on regarde la médiane.** Les deux médianes sont **identiques** (120 €), donc les deux séries sont **comparables par l'écart interquartile**. Si les médianes ne sont pas les mêmes, il faut **un calcul supplémentaire** (le coefficient interquartile, § 3).

**L'enseignante, super important pour l'examen** : si elle demande de **comparer des séries**, **la première chose à faire, c'est regarder la médiane**. Même médiane → pas de calcul supplémentaire, on compare facilement. Sinon → un calcul en plus.

Notes de Raji : c'est **par rapport au paramètre de position** observé, et **pareil pour la moyenne arithmétique**. ⚠️ [doute : le transcript dit « on verra plus tard … par rapport à la [moyenne] ». Lecture retenue : la même règle reviendra plus tard pour la dispersion autour de la moyenne. À vérifier.]

**La représentation de l'enseignante** : elle place les deux séries sur un axe (de 0 à 200 €, médiane à 120 €). Visuellement, **B est plus dispersée**. Le calcul le confirme :

- B : Q3 − Q1 = 160 − 20 = **140 €**
- A : Q3 − Q1 = 180 − 100 = **80 €**
- → **La série la plus dispersée est la série B** (notes de Raji).

**Ce que ça veut dire** :
- **B** : les 50 % des factures du centre sont **étalées**, elles descendent loin **vers le bas** (jusqu'à 20 €).
- **A** : les 50 % des factures du centre sont **plus concentrées**, sur 80 € (de 100 à 180 €).

⚠️ [doute : ces deux phrases sont reconstruites à partir de « plus passées en bas » et « plus concentrées en 80 ». Le sens suit les chiffres du tableau.]

**Interprétation** (gabarit du syllabus p. 65) : « L'écart de valeurs entre 25 % et 75 % des factures pour ce concessionnaire s'élève à **80 €** (A) / **140 €** (B). L'écart de valeurs pour 50 % des factures au centre de la série s'élève à 80 € (A) / 140 € (B). »

**Le regard du financier et le regard du marketeur** (l'enseignante) :
- **En tant que financier**, elle préfère être comptable de la **série A** : les montants des factures y sont **plus élevés et plus concentrés**.
- **En tant que marketeur**, ce ne sera pas des factures, mais une **intention d'achat**, une **satisfaction**, un **prix acceptable**. On recherche toujours **l'homogénéité** : si les gens ont **globalement la même opinion**, il est **beaucoup plus facile de communiquer**.

#### 2.2 Variable discrète : le nombre d'enfants (syllabus p. 65)

Même tableau que pour l'étendue (n = 120 familles). On lit les quartiles dans la colonne Fᵢ :

- **Q1 = 4** (Fᵢ passe de 20,83 % à 45,83 % sur la ligne 4 : on dépasse 25 %)
- **Q3 = 6** (Fᵢ passe de 58,33 % à 80,83 % sur la ligne 6 : on dépasse 75 %)
- **Écart interquartile = 6 − 4 = 2 enfants**

L'enseignante : **50 % des individus ont entre quatre et six enfants.**

**Interprétation** (gabarit du syllabus) : « La série, lorsqu'elle est centrée et réduite aux 50 %, l'écart du nombre d'enfants parmi les familles interrogées s'élève à **2 enfants**. Le nombre d'enfants au quart de la série s'élève à **4** et celui aux 3/4 vaut **6**, donc l'écart du nombre d'enfants entre le quart et les 3/4 de la série s'élève à **2 enfants**. »

#### 2.3 Variable continue : Shopping (syllabus p. 66)

Notes de Raji : en variable continue, on trouve les quartiles **par interpolation linéaire**. Le raisonnement est celui de la médiane (chapitre 03), avec 25 % ou 75 % à la place de 50 %. L'enseignante le présente comme **une équation de droite qui passe par deux points** : on connaît la fréquence cumulée aux deux bornes de la classe.

| Prix | nᵢ | fᵢ | Nᵢ | Fᵢ |
|---|---|---|---|---|
| [50 ; 100[ | 12 | 6,67 % | 12 | 6,67 % |
| [100 ; 150[ | 28 | 15,56 % | 40 | 22,22 % |
| [150 ; 250[ | 62 | 34,44 % | 102 | 56,67 % |
| [250 ; 350[ | 38 | 21,11 % | 140 | 77,78 % |
| [350 ; 500[ | 40 | 22,22 % | 180 | 100,00 % |
| **Total** | **180** | | | |

**Q1** : 25 % tombe dans la classe [150 ; 250[ (à 150 € on a 22,22 %, à 250 € on a 56,67 %).

(Q1 − 150) / (250 − 150) = (25 − 22,22) / (56,67 − 22,22) → **Q1 = 158,07 €**

**Q3** : 75 % tombe dans la classe [250 ; 350[ (à 250 € on a 56,67 %, à 350 € on a 77,78 %).

(Q3 − 250) / (350 − 250) = (75 − 56,67) / (77,78 − 56,67) → **Q3 = 336,83 €**

**Écart interquartile = 336,83 − 158,07 = 178,76 €**

**Ce que disent les quartiles** : **25 % des personnes** ont des dépenses **inférieures à 158,07 €**. Les **25 % de plus grande valeur** dépensent **plus de 336,83 €**.

⚠️ [doute : le transcript ne donne que « 158 » et « 35 % de … » pour Q3. Les valeurs exactes et les lignes de calcul viennent du syllabus, calculs refaits.]

**Interprétation** (gabarit du syllabus) : « La série, lorsqu'elle est centrée et réduite aux 50 %, l'écart des dépenses pour les vêtements et chaussures s'élève à **178,76 €**. La valeur des dépenses au quart de la série s'élève à **158,07 €** et la valeur aux 3/4 vaut **336,83 €**, donc l'écart des dépenses entre le quart et les 3/4 de la série s'élève à **178,76 €**. »

#### 2.4 Interpréter : la série est-elle dispersée ?

La question à se poser (notes de Raji) : **au regard de l'écart interquartile, la série est-elle dispersée ou non ?**

**La méthode** : on **compare l'écart interquartile à l'étendue**, afin d'évaluer si les données sont **homogènes** ou **hétérogènes**. On dit aussi si **la médiane est élevée ou non**.

⚠️ [doute : en classe, une série est jugée « homogène » en regardant les 50 % du centre **relativement** à l'étendue. Le transcript ne dit pas clairement laquelle. Sur l'exemple des enfants, les 50 % du centre tiennent dans 2 enfants (de 4 à 6) pour une étendue de 9 (de 0 à 9). Vérifier dans tes notes quel exemple a été jugé homogène.]

**Pourquoi c'est important pour un marketeur** : l'homogénéité des données, « c'est vraiment très intéressant ». Exemple de l'enseignante : un **nouveau projet innovant**, pour lequel on cherche un prix. Si les gens interrogés ont des **budgets super différents**, il est **beaucoup plus difficile d'établir un prix correct**. ⚠️ [doute : exemple très haché dans le transcript, seul le sens général est sûr.]

**À l'examen** (l'enseignante) : elle peut donner une série et demander si elle est **homogène ou hétérogène**.

### 3. Le coefficient interquartile

**À quoi il sert** (syllabus § 3.2) : comparer la dispersion de séries dont les **valeurs médianes sont très différentes**. C'est le « calcul supplémentaire » annoncé au § 2.1.

$$\text{Coefficient interquartile} = \frac{Q_3 - Q_1}{Mé} \times 100$$

**L'idée** (l'enseignante) : on **relativise** l'écart interquartile **par rapport à la médiane** de chaque série. Regarder les écarts en euros **ne suffit pas**.

**Exemple** (syllabus p. 67, de nouveau des concessionnaires) :

| | A | B |
|---|---|---|
| Médiane | 115 € | 300 € |
| Q3 − Q1 | 40 € | 60 € |
| **Coefficient interquartile** | 40 / 115 × 100 = **34,78 %** | 60 / 300 × 100 = **20 %** |

On ne peut pas comparer 40 € et 60 € directement, parce que les deux médianes sont **trop différentes**. 60 € sur une médiane de 300 €, ce n'est pas la même chose que 40 € sur une médiane de 115 €. → **C'est la série A qui a la plus grande dispersion** en termes de coefficient interquartile.

⚠️ [doute : le transcript dit « 34 … 78 % » pour le premier cas ; le second résultat (20 %) n'est pas entendu, il est recalculé.]

**À l'examen** (l'enseignante) : elle **ne dira pas** « calculez le coefficient interquartile ». La question sera : **« comparez les deux séries »**. C'est à l'étudiant de voir, **en regardant les médianes**, qu'il faut le calculer. Attention à bien relativiser **par rapport à la médiane**.

### 4. Le coefficient d'asymétrie

**À quoi il sert** (l'enseignante) : savoir si la courbe est **symétrique**, **aplatie à droite** ou **aplatie à gauche**. C'est **une autre méthode pour faire la même chose** que la comparaison du mode, de la médiane et de la moyenne (chapitre 07).

$$\alpha = \frac{(Q_3 - Mé) - (Mé - Q_1)}{Q_3 - Q_1} \times 100$$

**Deux méthodes pour la forme du graphique** (l'enseignante) : si elle demande de dessiner **à main levée** la forme de la courbe (cloche symétrique, aplatie à droite ou à gauche) :

1. comparer le **mode**, la **médiane** et la **moyenne arithmétique** ;
2. calculer le **coefficient d'asymétrie** avec **Q1, Q3 et la médiane**.

Les deux méthodes arrivent **forcément à la même conclusion**. Le choix dépend de **ce qu'on a déjà calculé**, pour faire **le moins de calculs possible**.

**Lire le signe** (syllabus § 3.3 et l'enseignante) :

| Résultat | Ce que ça veut dire | Forme | Relation (chapitre 07) |
|---|---|---|---|
| α = 0 | Q3 − Mé = Mé − Q1 : la médiane est **à égale distance** de Q1 et de Q3 | **symétrie parfaite** | Mo = Mé = x̄ |
| α > 0 (numérateur positif) | Q3 − Mé > Mé − Q1 : Q3 est **plus loin** de la médiane que Q1 | **aplatissement à droite** | Mo < Mé < x̄ |
| α < 0 (numérateur négatif) | Q3 − Mé < Mé − Q1 : Q1 est **plus loin** de la médiane que Q3 | **aplatissement à gauche** | x̄ < Mé < Mo |

**Les trois classes** (syllabus p. 69-70, l'exemple des cotes sur 10 du chapitre 07) : l'enseignante reprend la classe n°3 et trouve que **c'est égal** (Q3 − Mé = Mé − Q1), donc symétrique.

⚠️ [doute : seul le cas de la classe n°3 est entendu. Les quartiles ci-dessous sont lus dans le tableau Fᵢ du syllabus p. 69, calcul refait.]

| | Q1 | Mé | Q3 | Q3 − Mé | Mé − Q1 | α | Forme |
|---|---|---|---|---|---|---|---|
| Classe n°3 | 4 | 5 | 6 | 1 | 1 | 0 % | symétrique |
| Classe n°1 | 2 | 3 | 5 | 2 | 1 | + 33,33 % | aplatie à droite |
| Classe n°2 | 5 | 7 | 8 | 1 | 2 | − 33,33 % | aplatie à gauche |

**Variable continue, Shopping** (syllabus p. 71) : Q1 = 158,07 · Q3 = 336,83 · Mé = 230,64.

α = [(336,83 − 230,64) − (230,64 − 158,07)] / 178,76 × 100 = (106,19 − 72,57) / 178,76 × 100 = **18,81 %**

→ positif : **aplatissement à droite**. Confirmé par les trois paramètres : **Mo < Mé < x̄** (170 < 230,64 < 251,11).

⚠️ [doute : cet exemple vient du syllabus ; le transcript ne permet pas de dire s'il a été fait en classe.]

**C'est la même chose pour chaque variable** (l'enseignante), discrète ou continue. Le syllabus ajoute, pour la variable discrète : appliquer la formule et **conclure avec prudence**.

**À l'examen** (l'enseignante) : il faut **expliquer pourquoi** on conclut que la série est symétrique ou non.

### 5. Par rapport à quoi évalue-t-on la dispersion ?

L'enseignante pose deux questions :
- la série est-elle homogène **par rapport à la médiane** ? (écart interquartile, coefficient interquartile : ce chapitre)
- la série est-elle homogène **par rapport à la moyenne arithmétique** ? (la suite du chapitre II)

**« Ça, c'est super important, ça peut être une question d'examen : par rapport à quoi peut-on évaluer la dispersion ? »** C'est aussi la question théorique n°2 du syllabus.

Notes de Raji : question d'examen possible sur la dispersion (écart interquartile, « moyen »…). ⚠️ [doute : la fin du transcript est coupée (« la semaine prochaine, on… ») et cite « le 42 satisfaction », sens perdu.]

## Fiche

- **Comparer deux séries** : **d'abord regarder la médiane.**
  - Médianes **identiques** → comparer les **écarts interquartiles** (Q3 − Q1).
  - Médianes **différentes** → calcul en plus : le **coefficient interquartile**.
- **Écart interquartile** = Q3 − Q1 = étendue des **50 % du centre**. Dispersion **autour de la médiane**. Pas pour les séries brutes.
  - Discrète : lire Q1 et Q3 dans Fᵢ (25 %, 75 %). Enfants : 6 − 4 = **2 enfants**.
  - Continue : Q1 et Q3 par **interpolation linéaire**. Shopping : 336,83 − 158,07 = **178,76 €**.
  - Concessionnaires : A = 80 €, B = 140 € → **B plus dispersée**.
- **Interpréter** : comparer l'écart interquartile à l'**étendue** → homogène ou hétérogène ; dire si la médiane est élevée.
- **Marketeur** : on cherche l'**homogénéité** (même opinion → plus facile de communiquer, de fixer un prix).
- **Coefficient interquartile** = (Q3 − Q1) / Mé × 100. Exemple : A 34,78 % > B 20 % → **A plus dispersée**.
- **Coefficient d'asymétrie** α = [(Q3 − Mé) − (Mé − Q1)] / (Q3 − Q1) × 100.
  - α = 0 → symétrique · α > 0 → aplatie à droite · α < 0 → aplatie à gauche.
  - Même conclusion que Mo / Mé / x̄. Choisir la méthode qui demande le moins de calculs.
- **Étendue réduite à 80 %** en continu : C10 et C90 par interpolation, puis C90 − C10. Shopping : **321,79 €**.
- **Dispersion** : par rapport à la **médiane** ou par rapport à la **moyenne**.

## À retenir par cœur

- **Écart interquartile** = **Q3 − Q1** (étendue des 50 % des données au centre)
- **Coefficient interquartile** = **(Q3 − Q1) / Mé × 100**
- **Coefficient d'asymétrie** : **α = [(Q3 − Mé) − (Mé − Q1)] / (Q3 − Q1) × 100**
- α = 0 → **symétrie parfaite** · α > 0 → **aplatissement à droite** (Mo < Mé < x̄) · α < 0 → **aplatissement à gauche** (x̄ < Mé < Mo)
- **Interpolation d'un quartile** (continue) : (Q − xₐ) / (x_b − xₐ) = (25 % ou 75 % − yₐ) / (y_b − yₐ)
- **Shopping** : Q1 = 158,07 € · Q3 = 336,83 € · Q3 − Q1 = 178,76 € · α = 18,81 % · C10 = 110,71 € · C90 = 432,49 € · C90 − C10 = 321,79 €
- **Interprétation de l'écart interquartile** : « La série, lorsqu'elle est centrée et réduite aux 50 %, l'écart [du caractère] s'élève à [Q3 − Q1 + unité]. [Le caractère] au quart de la série s'élève à [Q1] et celui aux 3/4 vaut [Q3], donc l'écart entre le quart et les 3/4 de la série s'élève à [Q3 − Q1]. »
- **Interprétation de l'étendue réduite (continue)** : « La série, lorsqu'elle est centrée et réduite aux 80 %, l'écart [du caractère] s'élève à [C90 − C10]. »

## Questions du prof

- **Super important pour l'examen** : pour **comparer des séries**, la **première chose** est de **regarder la médiane**. Même médiane → on compare directement. Médianes différentes → calcul supplémentaire.
- La question ne dira pas quel paramètre calculer : « **comparez les deux séries** ». À l'étudiant de voir qu'il faut le **coefficient interquartile** quand les médianes diffèrent.
- **À l'examen** : une série est donnée, il faut dire si elle est **homogène ou hétérogène**.
- **À l'examen** : **expliquer pourquoi** on conclut à une symétrie ou une asymétrie.
- Forme du graphique : deux méthodes (Mo / Mé / x̄ ou coefficient d'asymétrie), **même conclusion**. Prendre celle qui demande le moins de calculs.
- **Question d'examen possible** : « **Par rapport à quoi peut-on évaluer la dispersion ?** » → par rapport à la médiane, par rapport à la moyenne.
- ⚠️ À demander : quel exemple a été jugé « homogène » en classe · D9 = 432,93 (Chapitre I) ou C90 = 432,49 (Chapitre II) dans le syllabus.
