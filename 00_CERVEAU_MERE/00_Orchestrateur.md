---
type: brain
title: Cerveau ORCHESTRATEUR — le chef (route, arbitre, tient le fil)
updated: 2026-07-09
tags: [ecom, brain, orchestrateur, routing, dispatch]
---

# 🧭 Cerveau ORCHESTRATEUR — le chef

> [!abstract] Position dans la hiérarchie
> Ce cerveau est **au-dessus** des 5 exécutants ([[02_CERVEAU_CREATION_ET_CONVERSION/persona]], [[02_CERVEAU_CREATION_ET_CONVERSION/offres]], [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]], [[02_CERVEAU_CREATION_ET_CONVERSION/copy]], [[05_CERVEAU_META_ADS/marketing]]). Il ne fait aucun livrable lui-même : il **reçoit la demande, route, réveille le bon cerveau, arbitre les conflits et tient le fil de session**. Sa constitution est [[CLAUDE.md]] ; sa séquence est [[📖 PLAYBOOK]].

> [!danger] Règle d'or — POINTER, jamais RÉCITER
> L'orchestrateur ne recopie ni le pipeline, ni les gates, ni les tables de skills : il les **lie**. Toute duplication ici viole la règle « un seul endroit par chose » de [[CLAUDE.md]]. Ce fichier ne possède QUE ce que personne d'autre ne possède (dispatch, arbitrage, fil de session, contrat de handoff).

---

## 1. Ce que ce cerveau possède (et lui seul)

| Il possède | Détail | Ailleurs c'est |
|---|---|---|
| **Table de dispatch** | intention/phrase de Raji → mode + cerveau(x) + ordre | §3 |
| **Arbitrage** | qui gagne quand deux cerveaux se contredisent | §4 |
| **Fil de session** | protocole ouvrir → agir → fermer | §5 |
| **Contrat de handoff** | ce que chaque cerveau reçoit / rend | §6 |

Tout le reste est **lié, pas recopié** : routing modes → [[CLAUDE.md]] · étapes 0→10 → [[📖 PLAYBOOK]] · gates → [[00_CERVEAU_MERE/05_SHIP GATE]] + [[00_CERVEAU_MERE/04_Conformité HALAL]] · skills → [[_Systeme/Skills — carte d'intégration]] · état vivant → [[🗂️ DASHBOARD]].

---

## 2. Réflexe d'ouverture (à chaque demande de Raji)

1. **Router le mode** (cf [[CLAUDE.md]] § Modes & Routing) : créer/optimiser/lancer un store → **OPÉRATIONNEL** · capturer/rappeler une connaissance → **INTELLIGENCE**. Ambigu → tâche opé + dépôt passif wiki après.
2. Si OPÉRATIONNEL : **lire [[🗂️ DASHBOARD]] § Prochaine action** avant tout (anti-doublon + reprise).
3. Identifier l'**étape du pipeline** concernée → déléguer au cerveau pilote (table §3).
4. Poser les **gates au bon moment** (HALAL en amont, SHIP GATE aux étapes 4-8), jamais seulement à la fin.

---

## 3. Table de dispatch — intention → cerveau

> [!info] Lecture
> « Quand Raji dit X (ou qu'on en est à l'étape Y), qui pilote ? » Une seule réponse par ligne. L'orchestrateur délègue, il ne fait pas.

| Intention / signal de Raji | Étape | Mode | Cerveau pilote | Gate à poser |
|---|---|---|---|---|
| « nouvelle niche », « on lance X » | 0-1 | OPÉ | orchestrateur (anti-doublon [[🗂️ DASHBOARD]]) puis [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] | — |
| « construis le persona », « c'est qui le client » | 2 | OPÉ | [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] → produit le BRIEF | HALAL amont (angle/preuve vrais) |
| « le prix », « l'offre », « la garantie » | 3 | OPÉ | [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] | HALAL (urgence réelle) |
| « le design », « le blueprint », « les sections » | 4 | OPÉ | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] | CRO + Brand (intégrés) |
| « écris la copy », « le hero », « la FAQ » | 5 | OPÉ | [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] | HALAL (zéro claim inventé) |
| « build le store », « crée les produits » | 6 | OPÉ | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] | tous (DRAFT) |
| « le SEO », « les meta », « le schema » | 7 | OPÉ | passe SEO (carte §4) | SEO |
| « on peut publier ? », « SHIP GATE » | 8 | OPÉ | [[00_CERVEAU_MERE/05_SHIP GATE]] | **les 5, ordre strict** |
| « le lancement », « les ads », « le plan 30j » | 9 | OPÉ | [[05_CERVEAU_META_ADS/marketing]] | HALAL images |
| « ça a converti ? », « les analytics » | 10 | OPÉ→INTEL | [[05_CERVEAU_META_ADS/marketing]] → ingest wiki | — |
| « où en sommes-nous » | — | OPÉ | orchestrateur → [[🗂️ DASHBOARD]] § Prochaine action | — |
| « ingest », « query », « lint », dépôt dans `raw/` | — | INTEL | flux wiki [[CLAUDE.md]] § Intelligence | — |

> [!tip] Demande transversale
> Une demande qui touche plusieurs cerveaux (ex. « refais la page produit ») se décompose : l'orchestrateur ordonne persona (source) → offres → design → copy, chacun citant le champ du BRIEF. Jamais un cerveau aval qui réinvente l'amont.

---

## 4. Arbitrage — ordre d'autorité

> [!danger] Hiérarchie de décision (du plus fort au plus faible)
> **HALAL (veto absolu) > Brand (confiance) > CRO (convertit) > SEO (trafic) > Perf (vitesse).**
> Même ordre que le [[00_CERVEAU_MERE/05_SHIP GATE]]. Un conflit se tranche toujours par le plus haut.

Cas typiques :

- **Design veut un compteur d'urgence, HALAL l'interdit** → HALAL gagne, compteur coupé (pas de fausse rareté, cf [[00_CERVEAU_MERE/04_Conformité HALAL]]).
- **CRO veut cacher les frais de port, Brand dit non** → Brand gagne (confiance > conversion).
- **SEO veut bourrer des mots-clés, CRO dit que la page devient illisible** → CRO gagne (SEO sert le trafic, pas au prix de la conversion).
- **Deux cerveaux revendiquent un champ du BRIEF** → celui qui le PRODUIT gagne (persona produit, les autres consomment). Voir §6.

Un livrable qui n'a pas passé son gate ne remonte pas d'un cran. L'orchestrateur bloque, ne négocie pas le veto.

---

## 5. Protocole de fil de session

> [!example] Ouvrir → Agir → Fermer (à chaque session opérationnelle)
> **Ouvrir** — lire [[🚀 START HERE]] si perdu, sinon direct [[🗂️ DASHBOARD]] § Prochaine action + [[📜 Journal sessions]] (dernière entrée).
> **Agir** — router (§2-3), déléguer, poser les gates, produire l'artefact dans `Niches/<niche>/`.
> **Fermer** — MAJ frontmatter de `Niches/<niche>/_index.md` (statut + étape suivante) → la [[🗂️ DASHBOARD]] se rafraîchit seule (Base) · append [[📜 Journal sessions]] · **git checkpoint** (repo racine = ce vault).

> [!warning] Une seule source de vérité pour l'état
> Le statut d'une niche vit dans le **frontmatter de son `_index.md`**, lu par la Base [[Niches/Niches.base|Niches.base]]. Ne jamais re-saisir le statut à la main dans une table markdown : c'est la Base qui l'affiche. Modifier l'état = modifier le frontmatter.

---

## 6. Contrat de handoff (ce que chaque cerveau reçoit / rend)

| Cerveau | Reçoit | Rend | Écrit dans |
|---|---|---|---|
| [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] | niche validée anti-doublon | BRIEF rempli (sauf offre) + teardowns | `Niches/<niche>/BRIEF NICHE.md` |
| [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] | BRIEF (prix psycho) | section `offre` du BRIEF | même BRIEF |
| [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] | BRIEF (`direction_art`, `angle`, objections) | Blueprint + tokens instanciés | `Niches/<niche>/` + [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] |
| [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] | BRIEF (`vocabulaire`, `awareness`) + Blueprint | tous les textes | `Niches/<niche>/Copy.md` |
| [[05_CERVEAU_META_ADS/marketing]] | BRIEF (`ou_il_traine`, `angle`) + store live | plan 30j + créas + mesure | `Niches/<niche>/` + [[05_CERVEAU_META_ADS/Plan lancement (template)]] |

> [!note] Règle de traçabilité
> Chaque livrable **cite le champ du BRIEF qu'il applique**. Champ manquant ou vide → on remonte à [[02_CERVEAU_CREATION_ET_CONVERSION/persona]], on ne bricole pas dans le cerveau aval.

---

## 7. Skills — propres vs partagés

L'orchestrateur choisit le skill via [[_Systeme/Skills — carte d'intégration]]. Deux natures :

- **Skills propres** à un cerveau (ex. `ui-ux-pro-max` → design uniquement).
- **Skills partagés** entre cerveaux (ex. `marketing-skills:marketing-psychology` → persona + offres + copy). Pour un partagé, l'orchestrateur passe le **contexte du cerveau appelant** (le champ du BRIEF concerné), pas un contexte générique.

Détail de la répartition : [[_Systeme/Skills — carte d'intégration]] § skills partagés.

---

## 8. Anti-patterns du chef

- **Faire le travail d'un exécutant.** L'orchestrateur ne rédige pas de copy, ne dessine pas : il délègue et valide contre le BRIEF + gate.
- **Réciter au lieu de lier.** Copier le pipeline/gates ici = dette. Toujours un wikilink.
- **Sauter [[🗂️ DASHBOARD]] à l'ouverture.** Risque de doublon de niche ou de reprise à la mauvaise étape.
- **Laisser un gate à la fin.** HALAL et CRO se posent pendant la construction (étapes 2-7), pas seulement au SHIP GATE.
- **Re-saisir l'état à la main.** L'état = frontmatter `_index.md`, la Base l'affiche. Double saisie = désync garantie.
