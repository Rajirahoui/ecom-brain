---
type: cours
matiere: logiciel-d-edition
chapitre: 05
title: "V. Corona — le publipostage"
date_cours: ⚠️ non précisée (support déposé le 2026-11-23)
source: raw/cours/logiciel-d-edition/2026-11-23-word-notes-de-cours-ue13.pdf (p. 33-37)
support_prof: oui
bruit_ecarte: 0
updated: 2026-11-23
tags: [etudes, logiciel-d-edition]
---

# V. Corona — le publipostage

> Matière : [[06_ETUDES/logiciel-d-edition/_index]] · Hub : [[06_ETUDES/00_Cerveau ETUDES]]

## Le cours

### 1. Le publipostage

Le **publipostage** (ou *mailing*) consiste à envoyer un même document à plusieurs destinataires différents. De nombreuses actions publicitaires sont basées sur ce principe.

Un publipostage comporte :
- un **document principal** : texte fixe (par exemple une lettre) et des zones de **champs variables** ;
- un **fichier de données** : les coordonnées des destinataires (nom, prénom, adresse, code postal, ville, profession…). Lors de la fusion, ces coordonnées remplissent les champs.

#### 1.1 Démarrer le publipostage
- Onglet **Publipostage**.
- Ouvrir le fichier de départ (par exemple la lettre type).
- Liste **Démarrer la fusion et le publipostage** → **Lettres**. (Les autres choix : Messages électroniques, Enveloppes, Étiquettes, Répertoire, Document Word normal, Assistant Fusion et publipostage pas à pas.)

#### 1.2 Sélectionner les destinataires
Onglet Publipostage → **Sélection des destinataires**.
- **Entrer une nouvelle liste**, ou **Utiliser une liste existante** si la base de données existe déjà. Elle peut avoir été créée dans Word (**déconseillé**), dans Excel ou dans Access.

**Créer une nouvelle liste**
- La boîte **Créer une liste d'adresses** propose une structure de fichier d'adresses.
- Bouton **Personnaliser colonnes** : **Supprimer**, **Renommer** ou **Ajouter** des champs (colonnes). **Monter** / **Descendre** changent l'ordre des colonnes.
- Revenir dans Créer une liste d'adresses, **encoder les données** (Nouvelle entrée pour chaque destinataire), **OK**.
- **Enregistrer** la source de données. Remarque du syllabus : le fichier a l'extension **.mdb**, donc un fichier de base de données « Microsoft database » (Access).

⚠️ [doute : le texte dit « .mdb », mais la capture du syllabus montre « Corona coordonnées.accdb ». Les deux sont des fichiers Access ; l'extension dépend de la version de Word.]

La boîte **Fusion et publipostage : Destinataires** affiche la liste encodée. Elle permet de **trier** et de **filtrer** avant la fusion.

#### 1.3 Insérer les champs de fusion
Cliquer dans la lettre à l'endroit où doivent apparaître les champs. Flèche du bouton **Insérer un champ de fusion** (groupe **Champs d'écriture et d'insertion**, onglet Publipostage) → choisir les champs.

#### 1.4 Vérifier les lettres avant la fusion
Bouton **Aperçu des résultats** (une lettre à la fois), puis les **flèches** pour passer d'un destinataire à l'autre.

#### 1.5 Fusionner les enregistrements
Bouton **Terminer & fusionner** :
- **Imprimer les documents** : envoie directement les lettres à l'impression ;
- **Modifier les lettres individuelles** : génère un nouveau document nommé *Lettres1.doc*. **Chaque lettre y est dans une section.** On peut imprimer les lettres à partir de ce document.

#### 1.6 Modifier, trier ou filtrer la liste des destinataires
- Bouton **Modifier la liste de destinataires** (onglet Publipostage).
- Dans la zone **Source de données**, sélectionner la base de données.
- Bouton **Modifier**.
- Autres outils de la boîte : Trier, Filtrer, Rechercher les doublons, Rechercher un destinataire, Valider les adresses.

**Remarque** : pour modifier la **structure** de la base (ajouter ou renommer des colonnes), ouvrir le fichier source et le modifier **dans ce fichier**. L'enregistrer. Puis, dans la lettre Word : boîte Fusion et publipostage, sélectionner la source de données, **Actualiser**.

### 2. Texte conditionnel

Pour accorder un mot selon le destinataire (par exemple « Cher » selon la colonne « Titre », qui contient Monsieur ou Madame), il faut une **Règle**.
- Bouton **Règles** (groupe Champs d'écriture et d'insertion, onglet Publipostage).
- Option **Si…Alors…Sinon**.
- Compléter la boîte « Insérer le mot clé : Si » :
  - **Nom du champ** : Titre
  - **Élément de comparaison** : est égal à
  - **Comparer avec** : Monsieur
  - **Insérer le texte suivant** : Cher
  - **Sinon, celui-ci** : Chère

(Les autres règles de la liste : Demander, Remplir, N° enregistr. de fusion, N° séquence de fusion, Suivant, Suivant Si, Définir Signet, Sauter l'enregistrement si.)

### 3. Enveloppes et étiquettes

Même procédé que pour une lettre, mais il faut en plus préciser le **format** ou le **type** d'enveloppe ou d'étiquette. Toutes les opérations du publipostage s'y appliquent.

## Fiche

- Publipostage = un même document, plusieurs destinataires. Deux fichiers : document principal + fichier de données.
- Étapes : Démarrer la fusion (Lettres) → Sélection des destinataires → Insérer un champ de fusion → Aperçu des résultats → Terminer & fusionner.
- Nouvelle liste : Personnaliser colonnes (supprimer, renommer, ajouter), encoder, OK, enregistrer (fichier Access).
- Liste existante : Excel ou Access de préférence ; Word déconseillé.
- Changer la structure : dans le fichier source, puis Actualiser.
- Cher / Chère : Règles > Si…Alors…Sinon sur le champ Titre.
- Modifier les lettres individuelles = un document, une lettre par section.

## À retenir par cœur

- **Publipostage** : « consiste à envoyer un même document à plusieurs destinataires différents ».
- Ses deux composants : **document principal** (texte fixe + champs variables) et **fichier de données** (coordonnées).
- Ordre des boutons : Démarrer la fusion et le publipostage → Sélection des destinataires → Insérer un champ de fusion → Aperçu des résultats → Terminer & fusionner.
- Texte conditionnel : **Règles → Si…Alors…Sinon**.
- Modifier les lettres individuelles : chaque lettre dans **une section**.

## Questions du prof

Rien d'annoncé pour l'examen. Points soulignés : base de données créée dans Word **déconseillée** ; changer la structure dans le fichier source puis **Actualiser** (avertissement sur la capture).
