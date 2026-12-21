---
type: cerveau
title: Cerveau ÉTUDES — apprendre ce que le prof dit
cerveau: ETUDES
updated: 2026-12-05
tags: [etudes, cours, apprentissage, revisions]
aliases:
  - ETUDES
  - Cerveau 06
  - Études
---

# 🎓 Cerveau ÉTUDES — apprendre ce que le prof dit

> [!abstract] Mission
> Transformer des notes de cours brutes et incomplètes en **un cours propre, complet et révisable**, puis faire apprendre ce cours à Raji.
> **Entrée** : des notes (texte, photo, PDF, slides, audio) + le nom du cours. **Sortie** : une page de cours rangée dans sa matière, prête à être révisée.
> Position : **hors du pipeline usine**. Ce cerveau ne touche ni les niches, ni le wiki, ni Shopify. Il n'a pas de voisin dans l'anneau — c'est une île, par décision du 2026-09-17.

> [!danger] Le principe qui gouverne ce cerveau
> **Le prof a raison.** Ce qui tombe à l'examen, c'est ce que le prof a dit — pas ce que Claude sait. Une contradiction entre les notes et la connaissance générale se signale à Raji, elle ne se tranche pas en silence.
> Chef de rattachement : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 1. Ce que ce cerveau possède (et lui seul)

| Il possède | Détail | Où |
|---|---|---|
| **La méthode d'apprentissage** | comment on range, on reconstitue, on enseigne, on révise | [[06_ETUDES/01_Methode]] |
| **Les matières** | un dossier par matière, créé au premier cours reçu | §3 |
| **Le calendrier de révision** | quoi réviser, quand, et les points faibles | [[06_ETUDES/02_Journal revisions]] |
| **Le planning d'examens** | les phases jusqu'à la session de janvier 2027, matière par jour | [[06_ETUDES/03_Planning janvier]] |

Ce qu'il ne possède pas : rien du business. Un cours de marketing reste un cours — il ne devient pas une décision de store.

---

## 2. Les deux opérations (il n'y en a pas d'autres)

| Opération | Déclenchée par | Ce que fait Claude | Ce qu'il rend |
|---|---|---|---|
| **DÉPÔT** | Raji envoie des notes / un cours | archive le brut, **filtre le bruit hors-cours**, reconstitue le cours, écrit la page — **sans commenter** | une ligne : « rangé dans `<matiere>`, chapitre `<NN>` » |
| **APPRENDRE** | Raji demande (« apprends-moi X », « fais-moi réviser Y ») | enseigne **à partir de la page seulement** | explication + questions posées à Raji |

Règle de l'opération APPRENDRE : si l'information n'est pas dans la page, la réponse est « le prof ne l'a pas dit ». Jamais d'invention, jamais de remplissage par connaissance générale sans le dire.

---

## 3. Layout

```
06_ETUDES/
├── 00_Cerveau ETUDES.md        ce fichier — le hub
├── 01_Methode.md               la méthode, lue avant chaque dépôt
├── 02_Journal revisions.md     quoi réviser, quand · points faibles
├── 03_Planning janvier.md      planning jusqu'aux examens de janvier 2027
├── _gabarits/                  modèles de page
└── <matiere>/                  créé à la volée, kebab-case
    ├── _index.md               état de la matière : chapitres, examen, points faibles
    └── NN-<chapitre>.md        une page par cours, numérotée dans l'ordre reçu

raw/cours/<matiere>/            dépôts bruts — IMMUABLE, jamais édité
    YYYY-MM-DD-<slug>.<ext>
```

Une matière n'est **jamais** liée à une autre. Pas de wikilink croisé entre matières : chaque cours s'apprend seul.

---

## 4. Matières ouvertes

<!-- MATIERES:START -->
| Matière | Dossier | Chapitres | Examen | Dernier dépôt |
|---|---|---|---|---|
| Distribution et e-commerce | `distribution-et-e-commerce/` | 8 | session de janvier | 2026-12-05 |
| Statistiques pour marketeurs | `statistiques/` | 8 | janvier (Q1) · forme du graphique à déduire de Mo / Mé / x̄ ou du coefficient d'asymétrie · comparer des séries : d'abord la médiane | 2026-12-05 |
| Introduction au droit | `droit/` | 6 | ⚠️ non daté | 2026-12-05 |
| Anglais | `anglais/` | 12 | janvier 2027 · écrit 70 % + oral 30 % (à deux + individuel sur une entreprise) · examen plus pratique (plusieurs notions en situation) · vidéo jeu de rôle à deux à rendre ⚠️ le 11/11 · test blanc de grammaire possible · 2e final task en classe (1 h) annoncée ⚠️ · séance de questions-réponses avant l'examen ⚠️ · oral individuel = type *final task* Spotify, 5 min de préparation ⚠️ · pas d'IA pour les exercices | 2026-12-05 |
| Marketing | `marketing/` | 11 | ⚠️ non daté · écrit = QCM (extrait → niveau, macro, micro) + question(s) ouverte(s) sur un cas marketing publié 2 jours avant · défense orale après la Toussaint · « le plus gros chapitre de l'examen » = les indicateurs · poster Marketing Lab (dépôt Learn 7 déc. 9 h, présenté au dernier TP) | 2026-12-02 |
| Techniques de communication en français | `francais/` | 2 | janvier — QCM sur PC + parcours guidé (30 %) · test 1 natures de mots | 2026-10-09 |
| Néerlandais (Basis Nederlands) | `neerlandais/` | 13 | janvier (écrit, 1 h 30, **modèle reçu le 02-12** : 6 parties, 35 réponses, sans écoute ⚠️ à confirmer) + oral au Q2 · ⚠️ modaux et futur (p. 130-139) dans le modèle mais pas déposés · phrase pays/langues et phrase *aan het* annoncées · une question avec « est-ce que » · *geen* (« pas de ») · phrases avec complément de temps en tête (inversion, sans virgule) · consignes en néerlandais, phrases type *Wat zeg je in de volgende situatie?* · vocabulaire = les 10 pages de la plateforme + mots signalés en classe · questions à poser en classe, aucun mail pendant le blocus · ⚠️ négation « pas d'examen » ? (phrase coupée, à demander) | 2026-12-05 |
| Expérience client | `experience-client/` | 4 | vidéo de groupe + défense orale du 8 au 17 déc. 2026 · QCM écrit annoncé (⚠️ date non donnée) · interview obligatoire à déposer le [2 nov.] | 2026-10-23 |
| Actualité économique | `actualite-economique/` | 5 | écrit en janvier (⚠️ jour non donné) · rattrapage juin et août · dossier dette publique à rendre le mar. 03/11/2026 23:59 · calcul d'évolution d'une population sur base d'un article « très probable » · examen blanc reçu le 2026-12-21 : 2 h, /40 = QCM /15 (−0,25 par erreur) + 3 questions ouvertes /15 (circuit mixte fermé, graphique de la transition, macro-environnement) + analyse de texte /10 (dette publique) | 2026-12-21 |
| Mathématiques pour marketeurs | `mathematiques/` | 1 | écrit par partie (Q1, Q2) — ⚠️ dates non données | 2026-10-01 |
| Recherche d'information (Technique d'apprentissage, Senterre) | `recherche-d-information/` | 2 | travail déposé sur la plateforme · bibliographie APA 7 parfaite = prérequis (sinon 1/20) · ⚠️ date non donnée | 2026-11-08 |
| Logiciel d'édition (UE 13, Word — Dejace, Vanderheyden) | `logiciel-d-edition/` | 7 | ⚠️ non daté · « exactement » un exercice type BELNATURA **sans graphique**, 1 h (prof, 07-12 ; consignes : 2 h ⚠️), même examen pour tous les groupes · PC de l'école, session temporaire, 4 locaux · police et couleur sans importance, les fonctions demandées comptent · CTRL+J d'abord (3 points) · examen blanc semaine du 14-12 | 2026-12-07 |
| Dynamique de groupe (UE Outils collaboratifs, Senterre) | `dynamique-de-groupe/` | 6 (slides archivées) | rapport réflexif « Moi dans le groupe » (Semaine digitale) à déposer le lun. 21/12/2026 minuit · −1,5 pt par absence | 2026-11-28 |
| Portfolio | `portfolio/` | 1 | ⚠️ non daté · site web perso (journal de bord professionnel) présenté en fin d'année · rien avant janvier · 2e séance de travail en février 2027 · petite liste d'activités à préparer ⚠️ | 2026-11-30 |
<!-- MATIERES:END -->

---

## 5. Anti-patterns

- **Écrire dans la page ce que le prof n'a pas dit** — ça se dit dans le chat, pas dans le fichier.
- **Toucher à `raw/cours/`** — c'est le filet de sécurité. Lecture seule, toujours.
- **Recopier le bruit dans la page** — conversation avec un pote, brouhaha, meublage du prof : ça reste dans le brut, jamais dans le cours ([[06_ETUDES/01_Methode]] §1.3).
- **Couper un passage "parce qu'il a l'air hors sujet"** — dans le doute on garde et on marque ⚠️. Perdre du cours coûte plus cher qu'une ligne de trop.
- **Enseigner sans avoir relu la page** — de mémoire, on dérive vers le savoir général et on trahit le cours.
- **Ranger un cours sans connaître sa matière** — on demande à Raji, on ne devine pas.
- **Faire entrer un cours dans le wiki ou une niche** — mauvais mode, mauvaise mémoire.
