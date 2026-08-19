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
> **→ ARBITRER LE TOP 5 DE LA CAMPAGNE 6** (`Recherches/2026-08-18 — Campagne 6 (grand balayage plancher détail)/`, **86 lignes instruites**, volumes figés au relevé Ubersuggest du 19/08) :
> 1. **Harnais anti-traction chien** (campagne 4, note 9) — 27 100 Transactional, SD 19, achat 6,59 € → 49,90 € = **×7,6**, creux Trends 55, 0,3 kg, aucune réserve. La ligne la plus propre du système.
> 2. **WC japonais — entrer par « abattant wc »** (note 8,5) — la tête n'est PAS « wc japonais » (12 100, sous plancher) mais **abattant wc 27 100 (SD 26)** + douchette wc 18 100 (SD 19), grappe 58 600. Achat 16,39 € → 89 € = **×5,4**, panier natif > 100 € par le pack, émotion 3/3. BOKU : 149 k visites/mois, n°1 organique, ~400 ads Google, récurrence filtres + garantie vendue.
> 3. **Housses de protection meubles** (note 8) — housse de canapé 27 100 (SD 20) + housse de chaise 22 200 (**SD 17**, le plus bas de la campagne) ; marge sur la housse de fauteuil relax : 21,19 € → 89,90 € = **×4,2**.
> 4. **Luminaire design — tête applique murale** (note 8,5) — **74 000 (SD 31)** + lampadaire 49 500 + abat-jour 49 500 + plafonnier 40 500 = **grappe 271 400, la seule en bande 3 de G1**. Creux Trends 67,8. Achat 18,89 € → 69 € = ×3,65. Réserves : plancher enseigne 6,99 € (design obligatoire), marquage CE, émotion 1/3.
> 5. **Tire-lait** (note 8, **réserve levée par Raji le 19/08 — sourçabilité vérifiée**) — meilleure courbe du système (creux 72,8, expansion 55,5 → 84), 27 100 Transactional, SD 24. Sourcing profond : 21-29 € sur AliExpress avec plusieurs références à **10 000 ventes**, **7,07-21,21 € en usine** (NCVI 11,35-12,66 €, un fournisseur annonce « CE Certified »), et **stock France en 2-5 j** à 38-52 €. **NCVI est déjà vendu sur Amazon.fr** : la gamme circule en UE. Prix marché du segment mains libres : plancher no-name 36,90 €, médiane ≈ 119 €, Philips/Perifit double 175-190 € → vente à 89 € = **×3,0**. À faire (tâches, pas vetos) : réclamer la déclaration UE de conformité au vendeur, choisir le modèle sur les avis, notice FR + garantie 2 ans.
>
> **Veilles sérieuses, à trancher sur un point précis** : **boîte aux lettres murale** (90 500, SD 27, format léger 2-4 kg, achat 20,79 € contre Renz 69,94 € = ×3,3) — bloquée par la **norme française de dimensions** du courrier, à vérifier chez le fournisseur ; **valise cabine** (60 500, SD 27, le profil de référence GO du vault enfin mesuré) — bloquée par l'économie, Decathlon à 30-60 € contre un achat au même prix.
> **Écartées au relevé de volume** : pressothérapie (22 200 mais **Informational** → Meta) · peinture par numéros (27 100 **Informational** → la campagne 5 n'a plus de candidate) · étagère murale (90 500, SD 25, mais SERP d'enseignes) · genouillère (**Informational**, à arbitrer : la SERP montrait deux nichés marchands).
> **Le compte de 30 n'est pas atteint** : 5 candidates au Top 5 + 3 en réserve (arbre à chat, mocassin homme, oreiller ergonomique). Taux de survie mesuré ≈ 6 %. Leviers proposés dans la synthèse.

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

- **2026-08-18 (nuit)** — **Campagne 6 : 70 lignes instruites, 3 candidates, et le plancher de détail FR nommé comme motif de rejet n°1.** Vivier TrendTrack de 543 boutiques FR (API, best-sellers inclus). Onze niches sur quinze meurent au prix du rayon français (IKEA 1,79 € le tapis de bain, Lidl 11,99 € le sac de couchage, Leroy 12,90 € le casque anti-bruit, Severin 25,99 € l'extracteur…), pas au volume ni à la saison. Trois survivantes, toutes de la même forme — **prix français fixé par des nichés Shopify, pas par une enseigne** : WC japonais (kit non électrique, ×4,2, Trends en expansion 39→65), housses de protection meubles (SD 20, creux 60), tire-lait (creux 72,8, réserve dispositif médical). Rasoir de sûreté rerouté sur Meta (286 k visites mais Trends à zéro). Deux outils nouveaux : **screening Trends comparatif** (4 mots-clés contre une référence de volume connu, gratuit, ~40 mots-clés en 10 min) et **SERP + bloc Shopping en un seul appel** depuis google.fr. Limite découverte : **Ubersuggest plafonne à 100 rapports par jour**.
- **2026-08-15** — **Campagne 3 ouverte, protocole enfin dans l'ordre de la formation : TrendTrack d'abord.** Paramètre pays visiteur découvert (`market=FR%3Dmain`), vivier de 30 boutiques FR à best-seller 100-300 €. Tête de vivier : **oreiller ergonomique cervical** — instruction complète au navigateur (SERP, transparence Google, Trends 5 ans + 12 mois, AliExpress avec liens) : passe volume/intention/poids/plancher/3c, réserve Trends remontée à Raji. Veille ads : CerviCalme = entreprise individuelle à 15 ads qui tient la SERP · SOYA 544 ads Meta · Derila 366K visites en SEO pur. Trois consignes de Raji intégrées : rendu au **format ECOM BOSS exact** (aspect intact, colonnes ajoutées R-V), **40 produits** en boucle avec les presque-validés marqués, Trends ≥ 50 **assoupli si expansion**. Batch 1 : 14 lignes. Volumes comblés a posteriori : bureau assis-debout 27 100 transactionnel (mort au poids quand même), poulailler 74 000 **informationnel** (doublement mort).
- **2026-08-15** — **Campagne 2 close : 5 candidates, 5 rejets**, vivier construit sur l'absence de hiérarchie de marque. Le correctif a marché (test de marque **passé** : 22 % d'écart entre six revendeurs sur le Levoit Core 300S Pro), un second mur l'a arrêtée — sur une catégorie importée en conteneur par la distribution FR, le prix AliExpress **à l'unité** dépasse le plancher de détail français (HUMILABS OL20-BD068CF : 135 € sur AliExpress, **79,99 € chez Darty**). Coefficients ×1,78 et ×1,23 pour un plancher à ×2,5. **Ubersuggest débloqué** — premiers volumes réels du vault, tous relevés au navigateur. Deux règles nouvelles au cerveau 04 : **test du plancher de détail** et **intention avant volume** (`Informational` sort quel que soit le volume — « aquarium » 135 000/mois écarté). Livrable : `Recherches/2026-08-15 — Catégories sans hiérarchie de marque/` (Recherche.xlsx à 7 onglets + Synthèse.md).
- **2026-08-15** — Recherche produit, 5 niches instruites par subagents (adoucisseur d'eau, sondeur pêche, télescope, détecteur de métaux, imprimante 3D) : **5 rejets sur 5**, cinq mécanismes distincts, une racine commune — le seuil de 100 € nets/unité force un panier élevé, et tout panier élevé FR est déjà tenu (contrat de marque, certification, vente directe fabricant, importateur unique). Preuve la plus dure : Deeper Chirp+ V2 à 329,00 / 329,00 / 329,99 € chez trois revendeurs indépendants, 0,3 % d'écart. Grille recalibrée avant la recherche : plancher volume 8 000/mois sur la tête (remplace 30 000 sur la grappe), marge nette visée 100 €, profondeur catalogue ≥ 15 réf. **Arbitrage de Raji attendu avant toute nouvelle recherche.**
- **2026-08-15** — Recherche produit cross-canal : **épreuve économique amont créée** (formule du CAC prévisionnel, verdict aux bornes 0,5 %/2 %, coefficient de passage non arbitré), l'entonnoir gagne **3b.0** (relevé de prix, ~10 min) et **3c** (épreuve, ~30 min), la grille Google gagne la **méthode de relevé** qui rendait son plancher de panier applicable, la lecture des signaux concurrents **requalifiée en instrument** branché en amont de l'étage 0 et sur V6. Graph 358→359 fichiers, 749→754 arêtes, Q +0,324→+0,332, **0 violation** · aucun contenu `wiki/` modifié. **Bloquant nouveau : la marge nette visée par unité.**
- **2026-08-15** — Arc de retour wiki → cerveaux : **39 décisions datées** écrites (7 MERE, 8 NICHE, 24 INTENTION) sur **13 arbitrages de Raji**, grille de validation de niche passée de 5 à **7 vetos**, frontière wiki/cerveau rendue vérifiable (`_Scripts/check_frontiere.py`) et réconciliation verrouillée dans le gate d'ingest. Graph 356→358 fichiers, 742→749 arêtes, Q +0,313→+0,324, **0 violation** · aucun contenu `wiki/` modifié. TECHNIQUE, META et CREATION différés à leur étape de pipeline.
- **2026-08-14** — Transcription La Meute **terminée** : 202/202 leçons, 45 h, 633 033 mots dans `raw/transcripts/`, plus ~4 200 images clés sur 133 leçons d'action. Le corpus est complet ; rien n'est encore ingéré au wiki.
- **2026-08-13** — Skool/La Meute énuméré : 34 cours, 380 leçons (116,9 h) → 258 retenues (91 h), 122 doublons écartés. Inventaire dans `raw/skool-la-meute/_inventaire.json`. Téléchargement bloqué sur une règle de permission à poser par Raji.
- **2026-07-09** — Hiérarchie orchestrateur + optimisation Obsidian : ajout [[00_CERVEAU_MERE/00_Orchestrateur]] (chef), DASHBOARD passé en Base live ([[Niches/Niches.base|Niches.base]]), carte skills complétée (skills partagés).
- **2026-07-07** — Création du système Ecom Brain (charpente + 5 cerveaux + ressources + wiki).
