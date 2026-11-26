---
type: cours
matiere: statistiques
chapitre: 07
title: Moyenne en continu (n = 518) · relation mode, médiane, moyenne · moyennes géométrique, pondérée, quadratique · étendue et étendue réduite
date_cours: ⚠️ non donnée (probablement 2026-11-26, déposé le jour même)
source: raw/cours/statistiques/2026-11-26-cours-07-notes.md + raw/cours/statistiques/2026-11-26-cours-07-transcript.md
support_prof: raw/cours/statistiques/2026-09-17-syllabus-Q1.pdf (Chapitre I § 3.3.2, § 4, § 5, § 6 · Chapitre II § 1, § 2)
enseignante: la seconde enseignante (« Madame »), comme aux chapitres 03 à 06
bruit_ecarte: ~30
updated: 2026-11-26
tags: [etudes, statistiques]
---

# Moyenne en continu, relation Mo / Mé / x̄, les autres moyennes, l'étendue

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué en croisant les notes de Raji, le transcript audio (deux parties) et le syllabus. La séance termine l'exercice n = 518 du chapitre 06 (la **moyenne arithmétique**), puis finit le **Chapitre I** (relation entre les trois paramètres, moyennes géométrique, pondérée et quadratique) et ouvre le **Chapitre II, les paramètres de la dispersion** (étendue, étendue réduite). Le transcript est très haché : les chiffres viennent surtout du syllabus, les explications et les insistances viennent de l'enseignante.

## Le cours

### 1. Fin de l'exercice n = 518 : la moyenne arithmétique d'une variable continue

**Le caractère est confirmé** : c'est le **taux d'alcoolémie**, en grammes (« de 0 à 0,3 g »). 518 personnes ont été testées.

**Le principe**, avec l'exemple de l'enseignante : quand on fait la moyenne de cinq températures, on additionne les cinq températures et on divise par cinq. Ici, c'est le même procédé : on devrait additionner les 518 taux d'alcoolémie et diviser par 518 pour avoir la **moyenne par personne**.

**Le souci** : dans la première classe [0 ; 0,3[, il y a 156 personnes. Il faudrait additionner leurs 156 taux, mais on ne les a pas : l'information a été **synthétisée dans des intervalles**.

**Ce qu'on fait** : on fait **comme si** les 156 personnes avaient été testées **au centre de la classe**. Le centre se calcule en additionnant les deux bornes et en divisant par deux : (0 + 0,3) / 2 = **0,15**. On multiplie le centre par le nombre de personnes (nᵢ × xᵢ), et on fait pareil pour chaque classe.

Notes de Raji : « pour calculer la moyenne arithmétique, tu dois trouver **xᵢ** et **nᵢxᵢ**, tout est dans la formule ».

**Le résultat** :
- Σnᵢxᵢ = **251,75** : c'est l'addition, pour les 518 personnes, de leur taux d'alcoolémie.
- On divise par le nombre de personnes : x̄ = 251,75 / 518 = **0,486 g**.

⚠️ [doute : le transcript dit « 0,44 48 60 », haché. 251,75 / 518 donne 0,4860, retenu ici. Vérifier sur ta feuille.]

**Interprétation** (notes de Raji : la justification de la moyenne, c'est « **en moyenne par personne** ») : **en moyenne, par personne, le taux d'alcoolémie est de 0,486 g.**

### 2. La relation entre le mode, la médiane et la moyenne arithmétique

L'enseignante : « Ce qu'on fait maintenant, c'est voir les **relations qui existent entre ces trois paramètres**, et ce que ça donne sur le **graphique**. »

**Les données** (syllabus § 3.3.2, page 53 d'après les notes) : les cotes sur 10 d'une interrogation de statistique, dans **trois classes de 45 étudiants**. C'est comme si on avait trois séries avec **les mêmes valeurs** (de 0 à 10), mais **la répartition des nᵢ est différente** dans chaque classe. L'enseignante donne les résultats, on ne les recalcule pas :

| | Classe n°1 | Classe n°2 | Classe n°3 |
|---|---|---|---|
| Moyenne x̄ | 3,56 | 6,44 | 5 |
| Médiane Mé | 3 | 7 | 5 |
| Mode Mo | 2 | 8 | 5 |

**La méthode de l'enseignante**, « à main levée », sur le graphique des effectifs (valeurs en abscisse, effectifs en ordonnée) :

1. **D'abord, où se situe le mode.** Le mode est la valeur la plus fréquente : c'est **forcément le sommet** du graphique.
2. **Ensuite, où sont la médiane et la moyenne** par rapport au mode.

**Classe n°1** : le mode (2) est **proche des petites valeurs**, donc le sommet est à gauche. La médiane (3) et la moyenne (3,56) sont plus grandes. → Le graphique des effectifs est **aplati à droite** : **Mo < Mé < x̄**.

**Classe n°3** : la moyenne arithmétique est **égale** au mode, qui est égal à la médiane (5). On est alors **certain** que le sommet se trouve au niveau du mode : la courbe est **parfaitement symétrique**, en cloche. « Même si c'était 4 et pas 5 : si le mode, la médiane et la moyenne ont **la même valeur, quelle que soit cette valeur**, le graphique est symétrique. »

**Classe n°2** (le dernier cas, notes de Raji) : le plus souvent, les étudiants ont la **valeur la plus élevée** par rapport à la médiane et à la moyenne (mode 8, Mé 7, x̄ 6,44). Le **sommet est très à droite**. → Le graphique est **aplati à gauche** : **x̄ < Mé < Mo**.

**À l'examen** (l'enseignante, confirmé par les notes de Raji) : elle demande de calculer le **mode**, la **moyenne arithmétique** et la **médiane**, puis, **en fonction de leurs valeurs**, de faire une **hypothèse sur la forme du graphique**.

### 3. La moyenne géométrique

**Pourquoi l'enseignante la montre** : « il y a un truc qui vous impacte, c'est le crédit ». À HELMo, les moyennes d'une UE ne sont **pas** des moyennes arithmétiques : ce sont des **moyennes géométriques**. La formule est **page 56** du syllabus.

**La formule** (syllabus § 4.1, série brute) : G = ⁿ√(x₁ · x₂ · … · xₙ). On fait le **produit des valeurs observées**, puis on prend la **racine n-ième**.

**L'exemple de l'enseignante** : trois cours dans une UE.
- Moyenne arithmétique des trois cotes : **10,77** → l'UE serait réussie.
- Moyenne géométrique : ⚠️ environ **9,2 / 20** → l'UE est ratée.

⚠️ [doute : le transcript dit « 58 19 3 » pour les cotes et « 9 et deux points sur 20 » pour le résultat. Les cotes **5, 8 et 19,3** donnent bien 10,77 en arithmétique et 9,17 en géométrique : c'est la lecture retenue. Vérifier les vraies cotes.]

**Pourquoi la géométrique pour les UE** : on ne veut **pas de compensation entre les cours**. On veut que l'étudiant ait **acquis tous les cours**. Sinon il serait très mal à l'aise dans un domaine. Exemple de l'enseignante : un médecin performant en chirurgie cardiovasculaire, mais à zéro en système neurologique : « ce n'est pas possible ».

**À quoi elle sert** (notes de Raji) : on l'utilise quand il y a **énormément de différence entre les valeurs** et qu'on ne veut **pas qu'il y ait de compensation**.

**Sa propriété** : c'est **la plus petite** des trois moyennes. Elle fait le **produit** des valeurs observées, donc elle **absorbe beaucoup plus fortement les très petites valeurs**. Une cote de 5 tire très fort la moyenne géométrique **vers le bas**. En moyenne arithmétique, au contraire, le 5 est **compensé** par les autres cotes (exemple entendu : « le 6, le 5, vous êtes compensé par 8 »).

**Hors examen** (l'enseignante et les notes de Raji) :
- les **logarithmes** (log G = Σ log xᵢ / n) ;
- la moyenne géométrique en **série distribuée** (syllabus § 4.2).
- En marketing, on ne va **pas** l'utiliser.

### 4. La moyenne pondérée

On l'utilise quand **toutes les valeurs n'ont pas la même importance** : on donne **un poids à chaque valeur**.

**Le calcul** : on multiplie **chaque valeur obtenue par son poids**, on additionne, puis on **divise par la somme des poids**.

$$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$

**Exemple** (syllabus § 5) : interrogation pondérée 20, cote 12 ; examen de juin pondéré 80, cote 10. → (20 × 12 + 80 × 10) / (20 + 80) = **10,4 / 20**.

⚠️ [doute : le transcript entend « 30 % d'importance » et « 80 % ». Le syllabus dit 20 et 80, ce qui fait bien 100 : retenu ici.]

### 5. La moyenne quadratique

**À quoi elle sert** (l'enseignante et les notes de Raji) : quand on ne veut **pas que les écarts négatifs compensent les écarts positifs**. Elle prend en compte **l'intensité des écarts**.

**Le raisonnement de l'enseignante** :
- Dans une moyenne arithmétique, les valeurs négatives **compensent** les valeurs positives (exemple : des températures).
- En **élevant au carré**, il n'y a plus de valeur négative, donc plus de compensation.
- Mais des températures au carré, « ça n'a pas de sens, ça n'existe pas ». Donc on **reprend la racine à la fin**, pour **retomber sur les mêmes unités** que les données.

**Série brute** (syllabus § 6.1) : MQ = √( Σxᵢ² / n ). Exemple des températures : **MQ = 16,34°**.

**Série distribuée, variable discrète** (syllabus § 6.2 A) : MQ = √( Σnᵢxᵢ² / Σnᵢ ).

**Attention, insistance de l'enseignante** : **nᵢ n'est jamais au carré.** On met au carré **la valeur observée xᵢ seulement**, pas le nombre de fois qu'elle apparaît. Le **dénominateur** (n) n'est pas au carré non plus.

**L'ordre du calcul** :
1. Mettre xᵢ au carré.
2. Multiplier par nᵢ.
3. Additionner la colonne (Σnᵢxᵢ²).
4. Diviser par n.
5. Prendre la **racine de tout le résultat**.

Question d'un étudiant : « si nᵢ n'est jamais au carré, pourquoi ne pas mettre la racine directement sur xᵢ² ? » Réponse de l'enseignante : **non**, mettre la racine directement sur xᵢ² « revient à ne rien faire ». La racine se prend **à la fin, sur le tout**.

**Exemple nombre d'enfants** (syllabus) : Σnᵢxᵢ² = 3236, n = 120 → MQ = √(3236 / 120) = √26,97 ≈ **5,19 enfants**.

⚠️ [doute : le résultat n'est pas dans le transcript, calcul refait à partir du syllabus. L'enseignante dit aussi que, dans ce cas, ça ne change pas grand-chose par rapport à la moyenne arithmétique (4,85) **parce qu'il n'y a pas de valeur négative**, donc pas de compensation. La phrase d'interprétation (« le nombre moyen d'enfants par famille… ») est coupée dans le transcript.]

**Variable continue** (syllabus § 6.2 B) : exactement la même chose, avec xᵢ = **le centre de la classe**. Exemple Shopping : entre 50 et 100 €, on fait comme si les 12 personnes avaient dépensé **75 €**.

**Pour l'examen** (l'enseignante) : d'abord **mettre le centre au carré**, puis **multiplier par nᵢ**.

| Prix | nᵢ | xᵢ (centre) | nᵢxᵢ² |
|---|---|---|---|
| [50 ; 100[ | 12 | 75 | 12 × 75² = **67 500** |
| [100 ; 150[ | 28 | 125 | 28 × 125² = 437 500 |
| [150 ; 250[ | 62 | 200 | 2 480 000 |
| [250 ; 350[ | 38 | 300 | 3 420 000 |
| [350 ; 500[ | 40 | 425 | 7 225 000 |
| **Total** | **180** | | **13 630 000** |

→ MQ = √(13 630 000 / 180) = √75 722,22 ≈ **275,18 €**.

⚠️ [doute : le transcript donne 67 500 (première ligne) et « 4 × 125 au carré » (le syllabus dit 28 personnes dans cette classe). Le total vient du syllabus, le résultat est un calcul refait.]

### 6. Comparer les trois moyennes

**Propriété (syllabus § 6.3) : MG ≤ MA ≤ MQ.**

| Moyenne | Place | Pourquoi (l'enseignante et les notes de Raji) |
|---|---|---|
| Géométrique | **la plus petite** | elle absorbe beaucoup plus fortement les très petites valeurs, elle les tire vers le bas, **pas de compensation** |
| Arithmétique | au milieu | il peut y avoir des **compensations** entre les petites et les grandes valeurs |
| Quadratique | **la plus grande** | elle ne prend pas en compte les compensations, mais elle prend en compte **l'intensité des écarts** |

« Retenez que la moyenne géométrique, la moyenne arithmétique et la moyenne quadratique ont **chacune son utilité**. »

⚠️ [doute : l'enseignante donne ensuite un exemple de **prix sur deux semaines** (« la première semaine plus cher… je fais la somme des valeurs… 36… en moyenne le prix »). Le transcript est trop haché pour le reconstituer. Vérifier dans tes notes ou le syllabus.]

### 7. Paramètres de position et paramètres de dispersion

**Les paramètres de position** : le mode, la médiane et les moyennes. Ils disent **si les valeurs sont petites ou grandes**. Exemple de l'enseignante, avec les classes du § 2 : une classe où la cote la plus fréquente était **8 / 10** (une classe qui a bien réussi) ; une classe où le mode était **2**, avec une moyenne vers 3 ou 4.

**Les paramètres de dispersion** (Chapitre II) : ils disent si les données sont **homogènes** ou **hétérogènes**.
- **Homogènes** : les valeurs sont **ressemblantes, ramassées**.
- **Hétérogènes** : les valeurs sont **très diversifiées, très différentes**.

**Pourquoi c'est important pour un marketeur** (exemple de l'enseignante) : une enquête de satisfaction sur une échelle de 1 à 5 donne une **moyenne de 3,5**. C'est plus que le milieu de l'échelle : globalement, les gens sont satisfaits. Mais deux situations sont très différentes pour la **même moyenne** :
- Tous les répondants ont répondu **entre 3 et 5** : ils sont globalement satisfaits **et d'accord entre eux** (réponses homogènes).
- Il y a des gens **pas du tout contents**, qui vont faire des avis très négatifs, et des gens **hyper contents** : les gens **ne sont pas d'accord entre eux** (réponses hétérogènes). Les clients très insatisfaits peuvent faire un tort très négatif à l'image.

**Conséquence** : dans chaque enquête, on calcule la **moyenne arithmétique** et le **mode** (ce que les gens pensent le plus souvent). La **médiane** est moyennement utilisée. Le **troisième paramètre incontournable**, c'est **la dispersion**.

### 8. L'étendue des données

C'est la différence entre **la plus grande** et **la plus petite** valeur observée.

- **Série brute** (exemple de températures) : une différence de **4 degrés** entre la plus petite et la plus grande valeur → la série **n'est pas très dispersée**, les valeurs sont **très concentrées**. ⚠️ [doute : les températures citées sont hachées (« 15… 1 et 30… 1 et 9 »). Seul l'écart de 4 degrés est clair.]
- **Série distribuée, variable discrète** (nombre d'enfants, 120 personnes) : plus petite valeur 0, plus grande 9 → **étendue = 9 enfants**.
- **Variable continue** (notes de Raji) : on prend **la plus grande valeur moins la plus petite**, c'est-à-dire les bornes extrêmes des classes. Shopping : 500 − 50 = **450 €**.

### 9. L'étendue réduite des données

**L'idée** (exemple de l'enseignante) : à un examen de stat, parmi ceux qui ont étudié et présenté l'examen, il y a peu de 0 ou de 1, et peu de 20 / 20. On choisit d'**éliminer 10 % des plus grandes données et 10 % des plus petites**, parce qu'elles **ne sont pas très représentatives**, elles sont **atypiques**. Quelqu'un qui a 20 / 20 aurait pu être dispensé ; celui qui a zéro alors qu'il a étudié, « ce n'est pas son truc ».

**Comment** : on cherche le **seuil sous lequel il y a 10 % des gens** (le centile C10) et le seuil des **90 %** (C90), comme pour les déciles (chapitres 05 et 06).

**Formule** : étendue réduite à 80 % au centre = **C90 − C10**.

**Exemple nombre d'enfants** : C10 = 2 et C90 = 7. Quand on élimine les 10 % de valeurs atypiques en bas et en haut, c'est comme si les gens avaient répondu **de 2 à 7 enfants**. → Au lieu d'une différence de **9 enfants**, on a une différence de **5 enfants**.

**Interprétation** (syllabus) : l'étendue réduite à 80 % au centre s'étend de 2 à 7 enfants, soit un écart de 5 enfants.

**Variable continue** (syllabus seulement, pas entendu en classe) : Shopping, C90 = 432,49 € et C10 = 110,71 € → **321,79 €**.

## Fiche

- **Moyenne d'une variable continue** : xᵢ = centre de classe, on fait comme si tout le monde avait la valeur du centre. x̄ = Σnᵢxᵢ / n. Exercice n = 518 : 251,75 / 518 = **0,486 g** par personne.
- **Forme du graphique à partir de Mo, Mé, x̄** : le mode = le sommet.
  - Mo = Mé = x̄ → **symétrique** (en cloche).
  - Mo < Mé < x̄ → sommet à gauche, **aplati à droite**.
  - x̄ < Mé < Mo → sommet à droite, **aplati à gauche**.
- **Géométrique** : ⁿ√(produit des valeurs). Pas de compensation, tirée vers le bas par les petites valeurs. Sert aux notes d'UE à HELMo. Hors examen : logarithmes et séries distribuées.
- **Pondérée** : Σwᵢxᵢ / Σwᵢ, quand les valeurs n'ont pas la même importance.
- **Quadratique** : √(Σnᵢxᵢ² / n). Pas de compensation entre écarts négatifs et positifs, prend l'intensité des écarts. **nᵢ jamais au carré.** Racine à la fin, sur le tout.
- **MG ≤ MA ≤ MQ.**
- **Position** (mode, médiane, moyennes) = petites ou grandes valeurs. **Dispersion** = homogène ou hétérogène.
- **Étendue** = plus grande − plus petite valeur. **Étendue réduite à 80 %** = C90 − C10.

## À retenir par cœur

- **Relation** : symétrique → Mo = Mé = x̄ · aplatie à droite → **Mo < Mé < x̄** · aplatie à gauche → **x̄ < Mé < Mo**.
- **Moyenne géométrique** : G = ⁿ√(x₁ · x₂ · … · xₙ)
- **Moyenne pondérée** : x̄_w = Σwᵢxᵢ / Σwᵢ
- **Moyenne quadratique** : série brute MQ = √(Σxᵢ² / n) · série distribuée MQ = √(Σnᵢxᵢ² / Σnᵢ) (continue : xᵢ = centre)
- **MG ≤ MA ≤ MQ**
- **Étendue** = xₙ − x₁ (plus grande − plus petite valeur)
- **Étendue réduite à 80 % au centre** = **C90 − C10**
- **Interprétation de la moyenne** : « En moyenne, par personne, [le caractère] est de [x̄ + unité]. »
- **Interprétation de l'étendue réduite** : « L'étendue réduite à 80 % au centre s'étend de [C10] à [C90], soit un écart de [C90 − C10]. »

## Questions du prof

- **À l'examen** : calculer le mode, la moyenne arithmétique et la médiane, puis faire **une hypothèse sur la forme du graphique** à partir de leurs valeurs.
- **nᵢ n'est jamais au carré** dans la moyenne quadratique (insistance « attention »).
- **Pas à l'examen** : les logarithmes de la moyenne géométrique, et la moyenne géométrique en série distribuée.
- La moyenne géométrique vous concerne : **les notes d'UE sont calculées en moyenne géométrique**, pas de compensation entre les cours.
- En marketing, on calcule toujours la **moyenne** et le **mode**, et la **dispersion** est le troisième paramètre incontournable.
- ⚠️ À faire : « **exercice âge, page 53** » (notes de Raji). ⚠️ [doute : la page 53 est aussi celle des trois classes (§ 2). Vérifier quel exercice sur l'âge est demandé.]
- ⚠️ À demander : les trois cotes de l'exemple géométrique, l'exemple des prix sur deux semaines, l'arrondi de la moyenne 0,486.
