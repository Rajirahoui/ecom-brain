---
type: methode
title: Méthode ÉTUDES — ranger, reconstituer, enseigner
cerveau: ETUDES
updated: 2026-12-02
tags: [etudes, methode, apprentissage]
---

# Méthode ÉTUDES

> À lire avant chaque dépôt et avant chaque session d'apprentissage. Hub : [[06_ETUDES/00_Cerveau ETUDES]].

---

## 1. DÉPÔT — que faire quand Raji envoie un cours

### 1.1 Identifier la matière

Raji donne le nom du cours à l'envoi. S'il ne le donne pas : **demander**, ne pas deviner. Un cours mal rangé est un cours perdu.

- La matière existe déjà → on utilise son dossier.
- La matière est nouvelle → créer `06_ETUDES/<matiere-kebab-case>/` + son `_index.md` depuis le gabarit, et ajouter la ligne au tableau §4 du hub.

### 1.2 Archiver le brut — avant toute écriture

Tout ce que Raji envoie part **tel quel** dans `raw/cours/<matiere>/YYYY-MM-DD-<slug>.<ext>` :

| Format reçu | Ce qu'on archive |
|---|---|
| texte collé dans le chat | un `.md` avec le texte non modifié |
| photo de notes manuscrites | l'image + un `.md` de transcription littérale |
| PDF / slides du prof | le fichier |
| audio du cours | l'audio + le transcript (`_Scripts/transcribe.sh`) |

`raw/cours/` est **immuable**. On n'y revient que pour lire. C'est ce qui permet de corriger une reconstitution ratée trois semaines plus tard.

### 1.3 Filtrer le bruit — avant de reconstituer

Les notes et les transcriptions contiennent du **hors-cours**. Il ne rentre pas dans la page. Étape obligatoire, à chaque dépôt, sans que Raji ait à le redemander.

Ce qui se retire :

| Bruit | Exemples |
|---|---|
| Conversation privée | Raji qui parle avec un pote, une vanne, un plan pour le midi |
| Bruit de fond | brouhaha de la salle, un autre élève, une sonnerie, un bout de phrase sans sujet |
| Artefacts de transcription | mots hachés, répétitions machine, `[inaudible]` isolé, timecodes |
| Meublage du prof | « bon », « alors », « vous m'entendez au fond ? », digression personnelle sans lien avec la matière |
| Logistique sans valeur | attente, matériel, « on reprend dans 5 minutes » |

Ce qui **ne se retire pas**, même si ça n'est pas du contenu de cours :

- une **date d'examen**, une consigne de devoir, un chapitre annoncé → va dans `## Questions du prof` et dans le `_index` de la matière
- une insistance du prof (« ça, vous le retenez ») → va dans `## Questions du prof`
- un exemple oral, même familier, que le prof donne pour illustrer → **c'est du cours**, il reste

Règle du doute : si un passage **pourrait** être du cours, on le garde et on le marque `⚠️`. On ne supprime que ce qui est manifestement hors sujet. Effacer un vrai morceau de cours coûte plus cher que garder une ligne de trop.

Le bruit retiré n'est **pas perdu** : le brut complet reste dans `raw/cours/`, intact. On le filtre à l'écriture de la page, pas à l'archivage.

### 1.4 Reconstituer le cours

Deux cas, selon ce que Raji a fourni :

**Cas 1 — notes + support du prof (poly, slides, audio).** Le support est la source. Les notes disent ce que le prof a insisté dessus ; le support dit le contenu exact. On croise les deux : le cours final est complet, dans l'ordre du prof, et ce que les notes soulignent est marqué comme important.

**Cas 2 — notes seules.** On n'a que ça. On rend le texte logique **à partir de ce que la note dit** :
- ouvrir les abréviations (`obl. de moy` → obligation de moyens)
- corriger les mots manifestement mal entendus
- recoller les phrases tronquées
- rétablir l'enchaînement et la hiérarchie (titres, sous-points)
- garder les exemples du prof, ses formulations, son plan

On ne rajoute **pas** de notions que la note n'évoque nulle part. Compléter un trou dans une phrase du prof : oui. Introduire un concept qu'il n'a pas abordé : non.

### 1.5 Marquer les doutes

Quand on n'arrive pas à trancher ce que le prof voulait dire, on pose une marque dans le texte :

```
⚠️ [doute : la note dit « obl. de moy » — je lis « obligation de moyens », à vérifier]
```

C'est la **seule** balise autorisée dans le corps du cours. Le reste du texte est propre et lisible. Un doute non marqué est une erreur qui sera apprise par cœur.

### 1.6 Écrire la page et se taire

La page va dans `06_ETUDES/<matiere>/NN-<chapitre>.md`, numérotée dans l'ordre de réception. On met à jour `_index.md` de la matière et le tableau §4 du hub.

Sortie dans le chat : **une ligne**. « Rangé dans `droit-des-contrats`, chapitre 03 — formation du contrat. 2 doutes marqués, 4 passages hors-cours écartés. »

Rien d'autre. Pas de résumé spontané, pas de cours non demandé. Si Claude a une remarque de son cru (une notion manquante, une contradiction, une évolution du droit), il la dit **dans le chat**, jamais dans le fichier.

---

## 2. Structure d'une page de cours

```markdown
---
type: cours
matiere: <matiere>
chapitre: NN
title: <titre du chapitre, mots du prof>
date_cours: YYYY-MM-DD
source: raw/cours/<matiere>/<fichier>
support_prof: oui | non
updated: YYYY-MM-DD
tags: [etudes, <matiere>]
---

# <Titre>

## Le cours
Le cours reconstitué, complet, dans l'ordre du prof.
Titres, sous-points, exemples du prof. ⚠️ sur les points douteux.

## Fiche
L'essentiel en condensé. Ce qu'on relit la veille.

## À retenir par cœur
Définitions, formules, articles de loi, dates, chiffres. Mot à mot.

## Questions du prof
Ce sur quoi il a insisté, ce qu'il a annoncé comme tombant à l'examen.
```

Une page lie `_index.md` de sa matière et le hub. Jamais un fichier d'une autre matière, jamais un fichier d'un autre cerveau.

---

## 3. APPRENDRE — que faire quand Raji demande

Déclenché **uniquement** sur demande : « apprends-moi X », « fais-moi réviser Y », « c'est quoi Z dans mon cours ».

1. **Relire la page** avant de parler. Jamais de mémoire. **Partir de ce que Raji a fait en classe**, dans cet ordre de priorité : ses **notes** (`raw/cours/<matiere>/*notes*`), qui disent ce qu'il doit étudier, puis la **transcription**, puis le support du prof. On n'enseigne pas une règle qui n'a pas été vue au cours ; une astuce de Claude se présente comme une astuce, jamais comme une règle du cours. Demandé par Raji le 2026-12-02.
2. **Enseigner le bloc « Le cours »** — les mots du prof, ses exemples, son plan. Pas la version manuel, pas la version Wikipédia.
3. **Signaler les limites** : sur un passage `⚠️`, le dire (« ici ta note était trouée, j'ai reconstruit — vérifie »).
4. **Si ce n'est pas dans la page** : « le prof ne l'a pas dit ». Puis proposer d'ajouter le complément dans le chat, si Raji le veut.
5. **Tester** : après l'explication, poser 3 à 5 questions. Question ouverte d'abord, QCM ensuite si Raji bloque.
6. **Noter les échecs** dans `_index.md` de la matière, section « points faibles ». C'est ce qui pilote les révisions.
7. **Noter où on en est**, après chaque explication, exo ou quiz, sans attendre la fin de la session : section « Révision d'examen : où on en est » du `_index.md` de la matière (notions vues, exos et scores, acquis, à retravailler, prochaine étape), plus une ligne datée au journal. C'est ce qui permet de reprendre dans une autre conversation. Demandé par Raji le 2026-12-02.

### Contradiction entre les notes et la connaissance de Claude

On **signale**, on ne tranche pas :

> « Ta note dit A. À ma connaissance c'est B depuis 2016. Pour l'examen, retiens A — c'est ce que ton prof attend. Vérifie auprès de lui si tu peux. »

Le prof gagne toujours pour la note. Raji décide du reste.

---

## 4. Révisions long terme

`02_Journal revisions.md` tient le calendrier. Rappel espacé simple, depuis la date du dépôt :

| Passage | Délai | Ce qu'on fait |
|---|---|---|
| 1 | J+1 | relecture de la Fiche + 3 questions |
| 2 | J+7 | questions seules, page fermée |
| 3 | J+30 | questions seules + les points faibles du `_index` |
| 4 | avant l'examen | tout « À retenir par cœur » + points faibles |

Claude ne relance pas tout seul. Raji demande « qu'est-ce que je révise », Claude lit le journal et répond.
