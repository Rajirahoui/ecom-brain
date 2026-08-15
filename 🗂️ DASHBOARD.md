---
type: dashboard
title: DASHBOARD — Usine à stores
updated: 2026-08-15
tags: [ecom, dashboard]
---

# 🗂️ DASHBOARD — Usine à stores

> [!abstract] Comment ça marche
> Les tables ci-dessous sont **live** : elles lisent le frontmatter de chaque `Niches/<niche>/_index.md` via [[Niches/Niches.base|Niches.base]]. « Où en sommes-nous » se répond ICI.
> **On ne saisit pas l'état à la main** — on modifie le frontmatter de la niche (`statut`, `etape_suivante`, `updated`), la table se rafraîchit seule. Nouvelle niche → copier `04_CERVEAU_NICHE_ET_SOURCING/Niche — index (template)`.

> [!info] Statuts
> `brief → offre → design → copy → build → seo → gate → live → feedback` · ou `abandonnée` (+ `raison_abandon`). Détail des étapes : [[📖 PLAYBOOK]]. Qui pilote quoi : [[00_CERVEAU_MERE/00_Orchestrateur]].

## ⏭️ Prochaine action

> [!todo] Une seule ligne, toujours à jour — la première chose à faire en ouvrant une session
> **→ OUVRIR LA CAMPAGNE 3 sur des catégories que la distribution française n'importe PAS en conteneur** : sur-mesure, configurable, vendu à la dimension ou au cahier des charges, accessoire de niche à faible volume unitaire. Ce sont les seules où un entrant fixe son prix.
> **La campagne 2 est close : 5 candidates, 5 rejets** (traitement de l'air, rangement d'atelier, aquariophilie, bureau assis-debout, poulailler). Elle n'a pas échoué comme la campagne 1 — son correctif a marché : le test de marque est **passé** sur le traitement de l'air (22 % d'écart entre six revendeurs sur le Levoit Core 300S Pro, contre 0,3 % sur le Deeper). C'est un **second mur** qui l'a arrêtée.
> **Le mur, et il est réutilisable** : sur une catégorie déjà importée en conteneur par la distribution française, le prix AliExpress **à l'unité** est égal ou supérieur au plancher de détail français. Preuve la plus dure : le HUMILABS OL20-BD068CF à 133,90-147,21 € sur AliExpress, et à **79,99 € chez Darty**. Coefficients obtenus : ×1,78 sur le purificateur, ×1,23 sur le déshumidificateur, pour un plancher exigé à ×2,5.
> **Deux règles nouvelles, déjà écrites au cerveau** : le **test du plancher de détail** (`04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 5) et **l'intention avant le volume** — on n'instruit que des têtes `Commercial` ou `Transactional`, `Informational` sort quel que soit le volume (`04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention` § 4). Les deux se vérifient en minutes et tuent des heures.
> Détail chiffré, sept onglets, chaque prix daté : `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-08-15 — Catégories sans hiérarchie de marque/Recherche.xlsx`. Raisonnement : la `Synthèse.md` du même dossier.

> [!question]- Ce que Raji doit encore fournir
> - Les **4 chiffres de `00_CERVEAU_MERE/03_Strategie_Generale`** : trésorerie engageable, plafond de test par niche, heures/semaine, marge brute minimale. Bloquant pour l'étage 4 de la grille.
> - ~~La marge nette visée par unité~~ — **fournie le 2026-08-15, puis révisée le même jour : 45 à 65 % de marge NETTE** du prix de vente HT (remplace les 100 € nets par unité, qui forçaient un panier trop élevé). Panier tenu entre **100 et 300 €** TTC, prix de vente posé **5 % sous la médiane** relevée. Ce taux impose un **coefficient de ×2,5 à ×5,5** sur le prix d'achat, donc un **sourcing usine direct en marque propre** — la revente de marque (×1,1 à ×1,4) est arithmétiquement exclue. Attention en lisant le tableur : sa colonne MARGE % calcule du **brut**, la décision porte sur le **net**.
> - ~~Autoriser ubersuggest~~ — **fait, vérifié le 2026-08-15** : compte `raji.rahoui@icloud.com`, tier0. Les volumes de la campagne 2 sont les premiers chiffres de volume réels du vault. Le plancher en vigueur est de **15 000/mois sur le mot-clé principal**, et le champ `search_intent` rendu dans le même appel sert désormais de filtre d'intention. Réserve constatée : l'API rend des `504 Gateway Time-out` par intermittence — deux volumes n'ont pas pu être relevés en fin de session. Google Calendar et Meltwater attendent toujours, mais ne servent à rien ici.
> - Vérifié le 2026-08-15, **aucun login requis** : Google Trends (avec export CSV par widget — c'est ce qui rend le seuil de V7 mesurable), le Centre de transparence publicitaire Google, et la bibliothèque publicitaire Meta. Trends rate-limite en `429` si on l'enchaîne trop vite.
> - Connexion `https://qamar-ecom.mykajabi.com/login` (Qamar Ecom) sur la fenêtre Playwright. Si Kajabi sert du DRM, **on ne contourne pas**.
> - **Valeurs écrites mais marquées non arbitrées** — appliquées faute de mieux, en attente d'un arbitrage ou d'une première niche réelle : coefficient CPC de 0,6 % (40 % contribution × 1,5 % conversion → 0,60 € à 100 € de panier, 1,80 € à 300 €) · paliers d'autorité G4 15/40 · multiple du coût d'acquisition cible (C2) · nombre de concurrents comparables qui rend une SERP saine (C4) · plancher de budget de la fenêtre d'observation.
> - **Une déduction ouverte à confirmer ou lever** (`00_CERVEAU_MERE/01_Constantes_Operateur` § 2 bis) : « aucune boutique du réseau ne se présente comme comparateur, test ou avis indépendant sur les autres ». Position d'attente écrite — on ne monte pas ce montage, on ne l'interdit pas non plus au nom du gate.

> [!info]- Ingest La Meute — reste 09 et 13, ce n'est plus la priorité
> Corpus complet dans `raw/transcripts/` (202 leçons, 45 h, 633 033 mots) ; **module 05 ingéré** (17 pages source, 25 concepts, 9 entités). Reste **09 SEO ON-SITE** (12 leçons) et **13 Google Ads** (16 leçons) — module par module, avec le gate, jamais en masse. La réconciliation vers les cerveaux est désormais **dans le gate** (`.claude/commands/concept-extract.md` Étape 5bis) : un ingest n'est pas terminé tant que sa file est vide.
> **Pièges** : 200 leçons uniques, pas 202 — le méga-menu et « Recherche de Niche » sont des doublons à titre réécrit que la clé titre+durée rate, et le méga-menu est **déjà ingéré**. Détection qui marche, pas encore codée : `(durée, nombre de mots)`. **Tokens Mux** (`_tokens.json`) rafraîchis le 14/08 19:31, donc périmés le 15/08 vers 19:31 — les rejouer depuis le navigateur connecté avant tout nouveau run.
> Commandes : `_Scripts/skool_pipeline.py` — `list` · `run --group action|cours|lives` · `run --tout` · `redup` · `frames-dedupe --seuil 8`.

## 🏭 Niches en usine

![[Niches.base#🏭 En usine]]

## 🟢 Stores live

![[Niches.base#🟢 Live]]

## ⚫ Niches abandonnées (on n'y retourne pas sans nouvelle donnée)

![[Niches.base#⚫ Abandonnées]]

## 📜 Log usine (dernières opérations — historique complet : [[📜 Journal sessions]])

- **2026-08-15** — **Campagne 2 close : 5 candidates, 5 rejets**, vivier construit sur l'absence de hiérarchie de marque. Le correctif a marché (test de marque **passé** : 22 % d'écart entre six revendeurs sur le Levoit Core 300S Pro), un second mur l'a arrêtée — sur une catégorie importée en conteneur par la distribution FR, le prix AliExpress **à l'unité** dépasse le plancher de détail français (HUMILABS OL20-BD068CF : 135 € sur AliExpress, **79,99 € chez Darty**). Coefficients ×1,78 et ×1,23 pour un plancher à ×2,5. **Ubersuggest débloqué** — premiers volumes réels du vault, tous relevés au navigateur. Deux règles nouvelles au cerveau 04 : **test du plancher de détail** et **intention avant volume** (`Informational` sort quel que soit le volume — « aquarium » 135 000/mois écarté). Livrable : `Recherches/2026-08-15 — Catégories sans hiérarchie de marque/` (Recherche.xlsx à 7 onglets + Synthèse.md).
- **2026-08-15** — Recherche produit, 5 niches instruites par subagents (adoucisseur d'eau, sondeur pêche, télescope, détecteur de métaux, imprimante 3D) : **5 rejets sur 5**, cinq mécanismes distincts, une racine commune — le seuil de 100 € nets/unité force un panier élevé, et tout panier élevé FR est déjà tenu (contrat de marque, certification, vente directe fabricant, importateur unique). Preuve la plus dure : Deeper Chirp+ V2 à 329,00 / 329,00 / 329,99 € chez trois revendeurs indépendants, 0,3 % d'écart. Grille recalibrée avant la recherche : plancher volume 8 000/mois sur la tête (remplace 30 000 sur la grappe), marge nette visée 100 €, profondeur catalogue ≥ 15 réf. **Arbitrage de Raji attendu avant toute nouvelle recherche.**
- **2026-08-15** — Recherche produit cross-canal : **épreuve économique amont créée** (formule du CAC prévisionnel, verdict aux bornes 0,5 %/2 %, coefficient de passage non arbitré), l'entonnoir gagne **3b.0** (relevé de prix, ~10 min) et **3c** (épreuve, ~30 min), la grille Google gagne la **méthode de relevé** qui rendait son plancher de panier applicable, la lecture des signaux concurrents **requalifiée en instrument** branché en amont de l'étage 0 et sur V6. Graph 358→359 fichiers, 749→754 arêtes, Q +0,324→+0,332, **0 violation** · aucun contenu `wiki/` modifié. **Bloquant nouveau : la marge nette visée par unité.**
- **2026-08-15** — Arc de retour wiki → cerveaux : **39 décisions datées** écrites (7 MERE, 8 NICHE, 24 INTENTION) sur **13 arbitrages de Raji**, grille de validation de niche passée de 5 à **7 vetos**, frontière wiki/cerveau rendue vérifiable (`_Scripts/check_frontiere.py`) et réconciliation verrouillée dans le gate d'ingest. Graph 356→358 fichiers, 742→749 arêtes, Q +0,313→+0,324, **0 violation** · aucun contenu `wiki/` modifié. TECHNIQUE, META et CREATION différés à leur étape de pipeline.
- **2026-08-14** — Transcription La Meute **terminée** : 202/202 leçons, 45 h, 633 033 mots dans `raw/transcripts/`, plus ~4 200 images clés sur 133 leçons d'action. Le corpus est complet ; rien n'est encore ingéré au wiki.
- **2026-08-13** — Skool/La Meute énuméré : 34 cours, 380 leçons (116,9 h) → 258 retenues (91 h), 122 doublons écartés. Inventaire dans `raw/skool-la-meute/_inventaire.json`. Téléchargement bloqué sur une règle de permission à poser par Raji.
- **2026-07-09** — Hiérarchie orchestrateur + optimisation Obsidian : ajout [[00_CERVEAU_MERE/00_Orchestrateur]] (chef), DASHBOARD passé en Base live ([[Niches/Niches.base|Niches.base]]), carte skills complétée (skills partagés).
- **2026-07-07** — Création du système Ecom Brain (charpente + 5 cerveaux + ressources + wiki).
