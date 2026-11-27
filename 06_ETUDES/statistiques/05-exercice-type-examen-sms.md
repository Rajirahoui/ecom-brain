---
type: cours
matiere: statistiques
chapitre: 05
title: Exercice type examen — tous les paramètres sur une variable discrète (le nombre de SMS)
date_cours: 2026-11-13
source: raw/cours/statistiques/2026-11-13-cours-05-transcript.md
support_prof: non (la feuille d'exercice n'a pas été transmise ; repère : syllabus p. 32, tableau des enfants)
enseignante: la seconde enseignante (« elle »), comme aux chapitres 03 et 04
bruit_ecarte: 22
updated: 2026-11-13
tags: [etudes, statistiques]
---

# Exercice type examen : tous les paramètres sur une variable discrète

> Matière : [[06_ETUDES/statistiques/_index]]
> Reconstitué depuis le transcript audio seul. La séance est un **exercice fait par les étudiants**, présenté « comme un questionnaire d'examen » : l'enseignante donne l'énoncé, la classe calcule, puis elle corrige. Le transcript capte surtout les calculs de la classe et la fin de la correction. **La feuille d'exercice manque** : plusieurs lignes du tableau et deux résultats (mode, moyenne) ne sont pas dans le transcript. Ils sont marqués ⚠️.

## Le cours

### 1. Le principe de la séance

« Tous les paramètres qu'on a faits depuis le début de l'année, on va les faire comme un questionnaire d'examen. » Ce sont les étudiants qui travaillent. L'enseignante demande de **reprendre ses notes** : pour chaque paramètre, elle a donné d'abord la méthode en **variable discrète**, puis en **variable continue**. Il faut retrouver dans ses notes le bon cas et l'appliquer à l'exercice.

### 2. L'énoncé : le nombre de SMS

On a posé la question à **150 étudiants** : combien de SMS envoient-ils ? ⚠️ [doute : la période n'est pas claire dans le transcript (« une heure » apparaît au début). Vérifier l'énoncé exact sur la feuille.]

- Le **caractère étudié** est le nombre de SMS envoyés.
- Les **valeurs de la variable** (xᵢ) : le nombre de SMS. ⚠️ [doute : le transcript liste des réponses « 0, 9, 3, 7, 8, 9 ». Les valeurs vont probablement de 0 à 9 SMS. À vérifier sur la feuille.]
- Les **effectifs** (nᵢ) : le nombre d'étudiants qui ont donné chaque réponse. Exemple : nᵢ = 3 en face de 0 SMS veut dire que **3 personnes n'ont envoyé aucun SMS**.
- L'enseignante a « redistribué les 150 » en fonction des réponses données : on a pris toutes les personnes interrogées et on a compté combien sont tombées sur chaque valeur.

**L'effectif total se note n, simplement.** L'indice i sert à dire à quelle ligne du tableau on est. Le total n'est pas une ligne, donc il n'a pas d'indice.

**Ce qu'on reçoit à l'examen** : les colonnes grisées de la feuille, c'est-à-dire **xᵢ, nᵢ et le total**. On construit soi-même tout le reste du tableau.

### 3. Première chose à faire : identifier le cas

Avant tout calcul, se demander **dans quel cas on est**, parce que **ça a un impact sur les calculs** :

1. **Série brute ou série distribuée ?**
   - Série brute : on **énumère** les valeurs.
   - Série distribuée : on a **un tableau**.
   - Ici : un tableau, donc **série distribuée**. La formule de la médiane pour une série brute n'est donc pas la bonne.
2. **Variable discrète ou variable continue ?**
   - Discrète : un **nombre fini** de valeurs, facilement dénombrable.
   - Continue : un **nombre infini** de valeurs (on travaille alors avec des intervalles).
   - Ici : le nombre de SMS prend un nombre fini de valeurs, facilement dénombrable, et le tableau ne contient pas d'intervalles. C'est donc une **variable discrète**.

### 4. Construire le tableau

« Il faut faire un tableau comme celui de la page 32 » (le tableau des enfants du syllabus) et l'appliquer à l'exercice : on ajoute **Nᵢ** (effectifs cumulés), **fᵢ** (fréquences) et **Fᵢ** (fréquences cumulées).

- fᵢ = nᵢ / n, en %. Exemple de la classe : 3 / 150 = **2 %**.
- Fᵢ = on additionne les fᵢ ligne après ligne. Exemple : 2 % + 3,33 % = **5,33 %**.

Ce que le transcript donne du tableau :

| xᵢ (SMS) | nᵢ | Nᵢ | fᵢ | Fᵢ |
|---|---|---|---|---|
| 0 | 3 | 3 | 2,00 % | 2,00 % |
| 1 | 5 | 8 | 3,33 % | 5,33 % |
| 2 | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 3 | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| 4 | ⚠️ | 72 | ⚠️ | 48,00 % |
| 5 | 24 | 96 | 16,00 % | 64,00 % |
| 6 | ⚠️ | ⚠️ | ⚠️ | ≈ 81 % ⚠️ |
| 7 à 9 | ⚠️ | ⚠️ | ⚠️ | ⚠️ |
| **Total** | **150** | | **100 %** | |

⚠️ [doute : seules les lignes 0, 1, 4 et 5 sont sûres. nᵢ = 5 pour 1 SMS vient de fᵢ = 3,33 %. La ligne 5 SMS se déduit de Nᵢ = 72 et Nᵢ = 96. Un étudiant dit « 47 % » pour la moitié, alors que 72 / 150 = 48 %. Le « 81 % » de 6 SMS est arrondi (81 % de 150 ne tombe pas juste). Un étudiant cite aussi « 9,33 » sans dire de quelle colonne. Compléter avec la feuille.]

L'enseignante demande d'**écrire l'interprétation de chaque résultat au fur et à mesure** (« tant que vous y êtes, écrivez l'interprétation »).

### 5. Les questions, dans l'ordre

L'enseignante annonce : la **médiane**, un **décile**, un **seuil** (« déterminer combien de… »), le **mode**, et enfin la **moyenne**.

#### 5.1 La médiane

**La médiane, c'est la valeur.** La réponse est un nombre de SMS, pas un effectif ni un pourcentage. La question qu'elle pose : « je veux savoir combien de SMS envoie celui du milieu ».

On peut travailler avec **l'une ou l'autre des deux colonnes cumulées** : Nᵢ ou Fᵢ. Les deux donnent le même résultat.

- Avec Nᵢ : n / 2 = 150 / 2 = **75**. À 4 SMS, Nᵢ = 72 : on n'a pas encore atteint 75. À 5 SMS, Nᵢ = 96 : on a dépassé 75. Le 75ᵉ étudiant se trouve donc à 5 SMS.
- Avec Fᵢ : à 4 SMS, Fᵢ = 48 % (moins de 50 %). À 5 SMS, Fᵢ = 64 % (50 % atteint).

→ **Mé = 5 SMS.**

Explication de l'enseignante : « La médiane, c'est le seuil. C'est 50 % des gens. Les 50 % avant envoient 5 SMS ou moins, et les 50 % après envoient 5 SMS ou plus. »

**Interprétation** : la moitié des 150 étudiants interrogés envoient 5 SMS ou moins, l'autre moitié 5 SMS ou plus.

Erreur faite en classe : répondre 4 SMS parce que Nᵢ = 72 est le plus proche de 75. Ce n'est pas la valeur la plus proche qu'on prend : c'est la **première valeur où le cumul atteint la moitié**. Autre erreur : écrire un pourcentage ou un effectif à la place du nombre de SMS.

#### 5.2 Le décile D7

On prend le **septième décile** : **7 × 10 = 70 %**. On cherche à partir de quand les fréquences cumulées atteignent **70 %**, puis on lit **à quelle valeur ça correspond**.

- À 5 SMS, Fᵢ = 64 % : pas encore 70 %.
- À 6 SMS, Fᵢ ≈ 81 % : 70 % est atteint.

→ **D7 = 6 SMS.** ⚠️ [doute : c'est le calcul de la classe (« 81 %, donc c'est à 6 »). L'interprétation de l'enseignante est hachée dans le transcript (« 70 % des étudiants … 7 SMS »). Vérifier sur la correction si le résultat est 6 ou 7.]

**Interprétation** (gabarit de la médiane) : 70 % des étudiants envoient 6 SMS ou moins.

Règle retenue par la classe : pour un décile Dₖ, on cherche le pourcentage **k × 10 %** dans les Fᵢ.

#### 5.3 Le seuil des 60 % (« faites bien attention »)

L'enseignante prévient : « faites bien attention ». La question porte sur **les 60 % des étudiants qui envoient le plus de SMS**, et non sur ceux qui en envoient le moins.

Sa réponse : **4 SMS.** « Quatre SMS sont envoyés par les 60 % des étudiants qui en envoient le plus. »

⚠️ [doute : le transcript ne contient pas le calcul, seulement la réponse. Reconstitution logique : les fréquences cumulées comptent depuis ceux qui envoient le moins. Les 60 % qui en envoient le plus commencent donc après les 40 % qui en envoient le moins. On cherche Fᵢ ≥ 40 % : à 4 SMS, Fᵢ = 48 %, donc 4 SMS. Le piège : chercher directement 60 % dans les Fᵢ donnerait 5 SMS (Fᵢ = 64 %), c'est-à-dire le seuil des 60 % qui en envoient le **moins**. Vérifier avec l'enseignante.]

**Interprétation** : les 60 % des étudiants qui envoient le plus de SMS en envoient au moins 4.

#### 5.4 Le mode

Demandé dans l'énoncé. ⚠️ [doute : ni la correction ni le résultat ne sont dans le transcript. Un étudiant dit « il est à 19 % » sans préciser de quoi. Méthode du cours (chapitre 04, syllabus § 2) : en variable discrète, le mode est la valeur dont l'effectif nᵢ est le plus élevé.]

#### 5.5 La moyenne

Demandée en dernier. La classe dit l'avoir calculée. ⚠️ [doute : le résultat n'est pas dans le transcript. Des étudiants comparent « 144 » et « 164 » sans dire de quoi. Méthode du cours (chapitre 04) : x̄ = Σ nᵢxᵢ / n.]

## Fiche

- **Séance = exercice type examen.** À l'examen, on reçoit **xᵢ, nᵢ et le total n**. Tout le reste se construit.
- **Ordre de travail** :
  1. Série **brute** ou **distribuée** ? (énumération ou tableau)
  2. Variable **discrète** ou **continue** ? (nombre fini ou infini de valeurs) : ça change les calculs.
  3. Compléter le tableau comme p. 32 du syllabus : Nᵢ, fᵢ = nᵢ / n, Fᵢ.
  4. Calculer chaque paramètre et **écrire l'interprétation** tout de suite.
- **Médiane (discrète)** : n / 2 dans les Nᵢ, ou 50 % dans les Fᵢ. On prend la **première valeur** où le cumul atteint la moitié. La réponse est **une valeur de la variable** (ici 5 SMS).
- **Décile Dₖ** : chercher **k × 10 %** dans les Fᵢ (D7 → 70 %), puis lire la valeur.
- **Seuil « les X % qui en ont le plus »** : les Fᵢ comptent depuis le bas. Les 60 % du haut commencent après les 40 % du bas ⚠️ (calcul reconstruit).
- **Mode** : la valeur au plus grand nᵢ. **Moyenne** : x̄ = Σ nᵢxᵢ / n.

**Trucs de la révision du 2026-11-26** (énoncé 2 du syllabus, les éprouvettes, refait pas à pas) :
- **Brute ou distribuée** : une liste de nombres = brute ; un tableau avec une colonne nᵢ = distribuée.
- **Ordre des colonnes** (syllabus, énoncé 1, q. 5) : xᵢ → nᵢ → Nᵢ → fᵢ → Fᵢ. Petit fᵢ = nᵢ ÷ n × 100 (la ligne seule) ; grand Fᵢ = Nᵢ ÷ n × 100 (le cumul). **Grand = grandit** : les colonnes en majuscule ne font que monter. Ligne Total : n sous nᵢ, 100 % sous fᵢ, vide sous Nᵢ et Fᵢ.
- **La réponse se lit toujours dans la 1ʳᵉ colonne xᵢ.** Les autres colonnes servent à trouver la ligne. (Piège : répondre 16, le nᵢ, au lieu de 2 chocs.)
- **Discrète = je lis** dans Fᵢ ; **continue = je calcule** (interpolation, chapitre 03).
- **Lettres** : C = le nombre est le % (C30 = 30 %, C3 = 3 %) · D = × 10 (D7 = 70 %) · Q = × 25 (Q3 = 75 %). Médiane = C50 = D5 = Q2.
- **nᵢxᵢ** : lettres collées = fois. Additionner la colonne, puis diviser par n **une seule fois**.
- **Quel graphique** : « où tu lis, tu traces ». Médiane, C, D, Q → escalier des fréquences cumulées (Fᵢ). Mode → bâtonnets non collés (nᵢ). Moyenne → polygone des effectifs (nᵢ). Colonne cumulée (grand) = escalier ; pas cumulée (petit) = bâtonnets.
- **Axes** : x en bas, le combien en haut. xᵢ toujours sur l'axe horizontal.
- **Escalier** : chaque point pousse un palier plat vers la droite jusqu'à la valeur suivante. Lecture : horizontale depuis 50 % (ou 30 %…) jusqu'à la marche qui passe au-dessus, puis descendre et lire xᵢ. Modèle tracé : `06_ETUDES/statistiques/figures/eprouvettes-escalier-frequences-cumulees.pdf`.
- **Forme** : ranger Mo, Mé, x̄. La moyenne part du côté aplati (Mo < Mé < x̄ → aplati à droite).

## À retenir par cœur

- **L'effectif total se note n**, sans indice : l'indice i dit à quelle ligne on est.
- **fᵢ = nᵢ / n** (en %).
- **Médiane** = la valeur du milieu. « C'est le seuil, c'est 50 % des gens. » Interprétation : « la moitié des … ont … ou moins ».
- **Dₖ** ↔ **k × 10 %** des fréquences cumulées.
- **Variable discrète** = nombre fini de valeurs, dénombrable. **Variable continue** = nombre infini de valeurs (intervalles).
- Résultat de l'exercice : **Mé = 5 SMS** · **D7 = 6 SMS ⚠️** · **seuil des 60 % qui en envoient le plus = 4 SMS**.

## Questions du prof

- **« Première chose à faire »** : savoir si la variable est discrète ou continue, « pour les calculs, ça a un impact ». (Elle avait déjà insisté sur « brute ou distribuée » au chapitre 04.)
- **« Moi, ça, c'est ce que je vous donne à l'examen »** : les colonnes xᵢ et nᵢ et le total (en gris sur la feuille).
- **« C'est la valeur »** : la médiane et le décile se donnent en valeur de la variable (en SMS), pas en effectif ni en %.
- **« Faites bien attention »** sur la question du seuil des 60 % qui en envoient **le plus**.
- **Écrire l'interprétation** de chaque résultat, pas seulement le chiffre.
- **Reprendre ses notes** : pour chaque paramètre, la méthode discrète puis la méthode continue.
- ⚠️ [doute : tout à la fin du transcript, une voix dit « toutes les formules le jour de l'examen sont là ». Le passage vient sans doute d'un autre cours (il suit une discussion sur des pertes et une « analyse »). La règle connue pour les statistiques reste : **pas de formulaire à l'examen**. Ne pas changer de stratégie sans confirmation de l'enseignante.]
