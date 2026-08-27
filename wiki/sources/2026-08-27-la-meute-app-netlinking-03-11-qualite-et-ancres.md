---
type: source
title: "La Meute (app) — Netlinking 3-11 : ancres, dofollow, acceptabilité et qualité d'un backlink"
created: 2026-08-27
updated: 2026-08-27
tags: [netlinking, la-meute, backlink, ancres, dofollow, penalites]
sources: "[[raw/transcripts/2026-08-26-la-meute-app-19-netlinking-11-verifier-la-qualite-dun-bl]]"
auteur: "intervenant La Meute (module Netlinking)"
publie: 2026-08
duree: 01:00:00
conflit_interet: "formateur vendant l'accès à sa communauté ; consultant SEO qui achète des liens pour ses clients"
---

# La Meute (app) — Netlinking 3-11 : ancres, acceptabilité et qualité

## Résumé

Reprise des six leçons inédites du module. Le vault a **déjà refusé** les deux pratiques centrales de ce module — l'achat de backlinks et les PBN — mais la partie **analytique** reste entièrement valable : savoir ce qui fait qu'un lien transmet quelque chose, et comment juger un profil.

C'est utile même sans jamais acheter un lien : c'est exactement ce qu'on lit chez un concurrent pour savoir s'il est battable.

Autres sources : `raw/transcripts/2026-08-26-la-meute-app-19-netlinking-*` (6 leçons)

## Claims

### Ce qui fait qu'un lien compte — trois conditions cumulatives

- **[L8 00:00:20]** `asserted` — ⭐⭐ **Trois critères d'acceptabilité, cumulatifs.** Un lien ne compte comme backlink que si : (1) il est en **dofollow** — donc transmet de la puissance ; (2) la **page qui le porte est indexée** ; (3) il **transmet effectivement** vers une page utile du site. Les trois se vérifient, aucun ne se suppose. → concepts: [[Backlink]]
- **[L8 00:01:06]** `asserted` — ⭐ **Le contrôle se fait dans le code** : clic droit, inspecter, chercher l'attribut `rel`. Un lien sans `nofollow` est dofollow par défaut. → concepts: [[Backlink]]
- **[L8 00:02:05]** `asserted` — ⭐ **`noopener` et `noreferrer` ne dégradent pas un lien** — ce sont des attributs de sécurité, pas de SEO. Le lien reste considéré comme transmettant de la puissance. Confusion fréquente et coûteuse quand on juge un profil. → concepts: [[Backlink]]
- **[L11 00:00:39]** `asserted` — **Rappel du même triptyque** au moment de juger la qualité — la page doit être **indexée**, « peu importe sa position ». Un lien sur une page absente de l'index ne vaut rien. → concepts: [[Backlink]], [[Budget de crawl]]

### La qualité ne se lit pas dans un outil

- **[L11 00:01:39]** `asserted` — ⭐⭐ **« Les métriques des outils ne sont pas des indicateurs. »** Aucun outil ne mesure la puissance réelle d'un lien — chacun calcule la sienne. Un score élevé n'est pas une preuve de qualité, et il **fait monter le prix** sur le marché des liens. → concepts: [[Authority Score]], [[Preuve invérifiable]]
- **[L11 00:02:25]** `asserted` — ⭐⭐ **« La qualité d'un backlink, c'est un tout, ce n'est pas un chiffre qu'on trouverait dans un outil. »** Huit critères sont énumérés par l'auteur, aucun ne suffisant seul. → concepts: [[Authority Score]], [[Ratio backlinks-trafic]]

### Ancres

- **[L3 00:00:00]** `asserted` — **L'ancre indique à Google ce que contient la page ciblée.** C'est le principe fondateur du lien hypertexte, et il n'a pas changé. → concepts: [[Maillage interne]], [[Backlink]]
- **[L3 00:01:30]** `asserted` — ⭐ **Une ancre doit être descriptive, courte et cohérente avec la destination.** Ni un mot vague, ni une phrase de deux lignes. → concepts: [[Maillage interne]]
- **[L3]** `asserted` — **Trois familles d'ancres à répartir** : optimisées (le mot-clé exact), semi-optimisées (le mot-clé dans une formulation naturelle), génériques. Une répartition trop uniforme est un signal. → concepts: [[Backlink]], [[Empreinte SEO]]

### Pénalités et rythme

- **[L10 00:00:30]** `asserted` — ⚠️ **Google pénalise l'achat de liens** — l'auteur le reconnaît, puis relativise : selon lui, Google « fait de la propagande par la peur » parce qu'il régule mal ce marché. Voir la contradiction ci-dessous. → concepts: [[Backlink]], [[PBN]]
- **[L10 00:01:44]** `asserted` — **Deux formes de sanction** : la pénalité déclarée, et la **perte de visibilité sur des mots-clés** — la seconde étant plus insidieuse parce qu'elle ne s'annonce pas. → concepts: [[Backlink]]
- **[L10 00:03:13]** `asserted` — ⭐ **Le rythme d'acquisition est ce qui distingue un profil naturel d'un profil suspect** — le nombre de liens compte moins que la vitesse à laquelle ils apparaissent. Donné comme du vécu. → concepts: [[Empreinte SEO]], [[Backlink]]

## Contradictions repérées

- ⛔ **Le module repose sur une pratique que le vault refuse**, et le refus ne bouge pas. `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite` a déjà tranché sur l'achat de liens et les PBN. Ce qui est ingéré ici est **exclusivement la partie analytique** — ce qui fait qu'un lien transmet, et comment juger un profil. **Aucune claim de ce module n'autorise ni n'organise un achat.**
- ⚠️ **La minimisation de la pénalité est une claim d'auteur intéressé** (`L10 @00:00:59`) : « Google fait de la propagande par la peur ». L'auteur est consultant et achète des liens pour ses clients — il a un intérêt direct à minimiser le risque. La claim est conservée telle quelle, **non promue**, et le refus du vault n'en dépend pas : il repose sur la règle, pas sur la probabilité d'être pris.
- ⭐⭐ **Deux claims valent indépendamment de tout achat, et elles corrigent une lecture répandue** : `noopener` et `noreferrer` **ne dégradent pas un lien** (confusion fréquente qui fait sous-évaluer un profil concurrent), et **les métriques d'outils ne mesurent rien de réel** — ce qui recoupe exactement ce que `wiki/concepts/Authority Score` porte déjà : chaque outil calcule son propre score, aucun n'est transportable.
- ✅ **Convergence avec la lecture de concurrent du vault** : les trois conditions d'acceptabilité (dofollow, page indexée, transmission réelle) sont ce qu'il faut vérifier avant de conclure qu'un concurrent a « beaucoup de backlinks ». Un profil gonflé de liens nofollow ou de pages désindexées est plus faible qu'il n'en a l'air — utile au verdict de battabilité.
- 📌 **Le rythme d'acquisition n'est pas dans le vault.** `Empreinte SEO` traite des traces communes entre sites ; la **vitesse d'apparition des liens** comme signal n'est écrite nulle part, alors qu'elle se lit chez un concurrent aussi bien que chez soi.

## Dettes de collecte

- **Deux leçons non capturées** : « Où et comment acheter des BL » (23 min) et « Astuces pour avoir des BL pas cher » (3 min) — non transcrites, et **sans regret** : elles portent précisément la pratique que le vault refuse.
- **Les huit critères de qualité de la leçon 11** sont énumérés à l'écran ; le transcript n'en verbalise clairement que les trois premiers. Une passe frames les récupérerait.
