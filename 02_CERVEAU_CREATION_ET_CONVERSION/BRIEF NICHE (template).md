---
type: template
title: BRIEF NICHE — template (artefact racine)
updated: 2026-07-07
tags: [ecom, template, brief]
---

# 🧠 BRIEF NICHE — `<niche>`

> Artefact racine du pipeline. § 0 produit par [[02_CERVEAU_CREATION_ET_CONVERSION/marque]], § 1-3 et 5-8 par [[02_CERVEAU_CREATION_ET_CONVERSION/persona]], § 4 par [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] (étapes 2-3 du PLAYBOOK). Consommé par design, copy, marketing.
> Critère de complétude : un inconnu pourrait écrire une pub crédible pour ce persona en lisant ce document seul.
> Copier dans `Niches/<niche>/BRIEF NICHE.md` et remplir. Chaque claim importée du wiki cite sa source `(wiki: [[slug]])`.

```yaml
niche: 
produit: 
marque: 
domaine: 
statut_brief: en cours | validé
date: 
```

---

## 0. Marque

> Une niche = une marque = un store. Méthode et tests : [[02_CERVEAU_CREATION_ET_CONVERSION/marque]].
> Ce qui n'est **pas** ici parce que c'est vrai de tous les stores — entité juridique, refus non négociables, planchers de service : `00_CERVEAU_MERE/01_Constantes_Operateur`.

**Nom & domaine** — domaine vérifié libre, aucune antériorité INPI/EUIPO, aucune promesse dans le nom :

**Mission** (une phrase : sujet + pour qui + résultat concret ; doit être *étroite*, propre à cette niche) :

**Valeurs** — 5 maximum, les 3 premières descendent du gate et se recopient telles quelles :

| Valeur | Ce qu'elle interdit concrètement | Où ça se voit sur le store |
|---|---|---|
| Vérité de l'information | avis / notes / témoignages inventés, specs embellies, superlatif non prouvé | fiches alignées sur les données fournisseur ; absence d'avis assumée sur un store neuf |
| Refus de la pression fabriquée | compte à rebours qui se réinitialise, « plus que X en stock » non vérifié, prix barré fictif | aucun compteur artificiel ; promotions à date de fin réelle |
| Transparence sur la transaction | masquer le dropshipping, annoncer un délai non tenable, dissimuler les frais | délai réel avant achat, mode de préparation expliqué en page livraison et FAQ |
| `<valeur 4>` | `<ce qu'elle fait refuser>` | `<où ça se voit>` |
| `<valeur 5>` | `<…>` | `<…>` |

**Positionnement** — doit échouer au test de substitution (remplacer le nom par celui d'un concurrent : si la phrase reste vraie, il n'y a pas de positionnement) :

| Pour qui | Catégorie revendiquée | Différence principale | Preuve de la différence | Anti-positionnement | Niveau de prix |
|---|---|---|---|---|---|
| `<…>` | `<…>` | `<…>` | `<fait vérifiable>` | `<ce qu'on n'est pas>` | `<entrée / milieu / premium>` |

**Voix** — registre, tutoiement/vouvoiement, personne, humour, emoji, mots signature (tirés du vocabulaire exact du persona), mots bannis. Reportée ensuite dans la [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Charte_Editoriale]] de la niche :

**Promesse** — sous les planchers opérateur (délai ≤ 30 j, rétractation 14 j, prix TTC) :

| Promesse principale | Délai annoncé (décomposé : traitement + acheminement) | Retour | Garantie | Ce qui rend chaque ligne tenable |
|---|---|---|---|---|
| `<une phrase>` | `<X-Y j>` + `<Z-W j>` = `<total>` ouvrés | `<…>` | `<…>` | `<commande test / contrainte fournisseur>` |

> [!danger] Le délai se **constate**, il ne se déclare pas
> Dropshipping : tant qu'une commande test n'a pas été passée et reçue, le délai est inconnu. Un délai non vérifié bloque la fiche produit et le flux Merchant Center — qui exige en plus qu'il soit **décomposé et identique** entre le site et le flux.

---

## 1. Persona

**Démographie** — âge, sexe, situation (famille, job, revenus), où il vit :

**Psychographie** — valeurs, aspirations, peurs, ce qui le fait se sentir intelligent :

**Journée type** — moments où le produit/problème apparaît dans sa vie :

**Douleurs** (classées par intensité — la n°1 porte l'angle) :
1. 
2. 
3. 

**Désirs** — l'état final rêvé (pas le produit : ce que le produit permet) :

**Objections** (chacune devra avoir sa réponse sur la page — SHIP GATE CRO) :
| Objection | Réponse prévue |
|---|---|
| | |

**Vocabulaire exact** — mots/expressions que LUI utilise (mining avis, Reddit, TikTok — jamais notre jargon) :

**Où il traîne** — plateformes, comptes suivis, communautés (= canaux de l'étape 9) :

**Prix psychologique** — ce qu'il paie déjà pour ce problème, seuil « trop cher », seuil « trop cheap pour être bon » :

## 2. Awareness & sophistication

**Niveau de conscience (Schwartz)** : unaware / problem-aware / solution-aware / product-aware / most-aware
→ implication directe sur le hero et l'angle (cf [[02_CERVEAU_CREATION_ET_CONVERSION/copy]]).

**Sophistication du marché** : combien de promesses similaires a-t-il déjà vues ? Qu'est-ce qui est « déjà cramé » dans cette niche ?

## 3. Angle (big idea)

**Le gros mécanisme** — l'idée unique qui porte tout (une phrase) :

**Pourquoi cet angle** — quelle douleur/désir il attaque, pourquoi les concurrents ne le tiennent pas :

**Angles secondaires** (pour A/B ads) :

## 4. Offre (rempli par [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] — étape 3)

```yaml
prix: 
prix_barre_justifie:      # uniquement si le prix barré est vrai
stack_valeur:             # produit + bonus + garantie, valeur perçue de chaque bloc
bundle: 
garantie: 
urgence_reelle:           # mécanisme RÉEL uniquement (date de fin vraie, stock vrai) — GATE HALAL
variantes_ab: 
```

## 5. Preuve

**Ce qui crée confiance DANS cette niche** (certificats, démo, garantie, transparence…) :

**Preuve disponible à J0** (store neuf = pas d'avis ; qu'a-t-on de VRAI ?) :

## 6. SEO

Mot-clé principal : `` (la tête de l'accueil, une seule ; lue par Cortex pour « À aller voir »)

| Mot-clé | Intention | Volume estimé | Page cible |
|---|---|---|---|
| | | | |

**Requêtes longue traîne / questions** (FAQ + contenu) :

## 7. Direction artistique

**Mood** (3 adjectifs) :

**Palette** — émotion recherchée, références couleur :

**Références visuelles** — 2-3 marques/stores dont le persona admire l'esthétique :

**Anti-références** — ce qui ferait fuir ce persona (« ça fait arnaque ») :

## 8. Concurrents

| Concurrent | Prix | Angle | Faiblesse exploitable | Teardown |
|---|---|---|---|---|
| | | | | [[wiki/entities/...]] |

## 9. Sources

- Claims du wiki citées : 
- Recherches faites pour ce brief (→ à ingérer dans le wiki après) : 
