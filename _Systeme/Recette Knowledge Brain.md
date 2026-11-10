---
type: ressource
title: Recette Knowledge Brain — couche 2 (concepts, relations, provenance)
updated: 2026-08-08
tags: [ecom, intelligence, wiki, knowledge-graph, recette]
---

# 🧩 Recette Knowledge Brain — couche 2 du mode INTELLIGENCE

> Couche 1 ([[_Systeme/Recette transcription vidéo]]) : vidéo → transcript → page source avec claims. Couche 2 (ici) : claims → concepts/entités durables, résolus contre l'existant, reliés entre eux, tracés jusqu'à la source.
> Une nouvelle vidéo doit **enrichir le Brain existant**, pas juste ajouter une note de plus. C'est la règle directrice de toute cette recette.

> **Hub outillage** : [[_Systeme/00_Outillage]].

```
wiki/sources/<slug>.md  (## Claims, écrit par /ingest-video)
        ↓  /concept-extract <slug>
  filtre qualité (concept durable ? pas un détail jetable)
        ↓
  résolution anti-doublon (lexical → jugement Claude)
        ↓
  ┌─ NOUVEAU concept/entity ──┐  ┌─ ENRICHIT existant ──┐
  │ wiki/concepts|entities/   │  │ + alias, + source,   │
  │ depuis template           │  │ + chiffre, + contrad.│
  └────────────────────────────┴───────────────────────┘
        ↓
  relations proposées (liste fermée de types)
        ↓
  réconciliation (obligatoire, par cerveau visé) ← file vide = ingest terminé
        ↓
  index.md + log.md + git
```

Réconciliation : pour chaque concept qui change ce qu'un cerveau DÉCIDE, une ligne `confirme`/`précise`/`contredit`/`ajoute` dans sa fiche — `contredit` ne se tranche jamais à l'ingest, il remonte à Raji. Détail : `docs/superpowers/specs/2026-08-15-arc-retour-wiki-cerveaux-design.md` § 5a.

---

## Phasage (ne pas tout coder d'un coup)

| Phase | Contenu | État |
|---|---|---|
| **1 — maintenant** | extraction concepts, résolution anti-doublon (lexical + jugement Claude, **sans vector DB**), provenance, aliases, relations, dry-run | en cours |
| 2 — plus tard, une fois la phase 1 fiable sur plusieurs sources réelles | embeddings locaux (LanceDB + `mlx-community/multilingual-e5-large-mlx`, déjà validé), recherche hybride, `/brain-ask`, `brain reindex`, `brain status` | pas commencé |

Pourquoi pas d'embeddings dès la phase 1 : le vault démarre vide. La résolution lexicale (aliases/titres) + ma lecture directe de la liste des concepts existants (quelques dizaines de titres, largement dans ma fenêtre de contexte) couvrent le anti-doublon sans infra supplémentaire. Le vector store devient nécessaire quand le vault grossit (centaines de pages) et pour `/brain-ask` (interroger sans tout charger) — pas avant.

**Choix déjà validés pour la phase 2** (pour ne pas les re-décider plus tard) : LanceDB (fichier local, vecteurs+métadonnées ensemble, zéro serveur) + `mlx-community/multilingual-e5-large-mlx` (1024-dim, testé : similarité 0.90 entre synonymes FR/EN, cohérent avec la stack mlx déjà en place pour Whisper). Moteur de raisonnement (extraction, résolution, réponses) = Claude Code lui-même, jamais un LLM local séparé — le local ne sert qu'à l'embedding.

---

## Schéma

### Types de page (extension de `CLAUDE.md` § Conventions de page)

| `type` | Vit dans | Nouveau vs schéma existant |
|---|---|---|
| `source` | `wiki/sources/` | + section `## Claims` au format pinné (voir [[_Systeme/Recette transcription vidéo]]) |
| `concept` | `wiki/concepts/` | connaissance précise et durable (CAC, ROAS, Creative Testing) — template : `wiki/_gabarits/Concept (template)` |
| `entity` | `wiki/entities/` | société/marque/outil/plateforme/personne/régulateur (Meta Ads, Shopify) — template : `wiki/_gabarits/Entity (template)` |
| `topic` | `wiki/topics/` | **nouveau**, hub léger, grande catégorie stable (Ecommerce, Paid Ads, SEO) — template : `wiki/_gabarits/Topic (template)`. Rare : pas un topic par sujet. |
| `synthesis`, `query` | inchangé | inchangé |

**`claim` n'est PAS un type de page.** Une claim vit en ligne dans la section `## Claims` de sa page source, et se retrouve *citée* (jamais dupliquée en fichier) dans les sections `## Chiffres` / `## Contradictions` / `## Sources` des pages concept/entity qu'elle nourrit. Raison : une vidéo produit ~10-20 claims — un fichier par claim = sprawl et graph surconnecté, contraire à « qualité > quantité ». Le markdown reste la vérité canonique ; un futur index vectoriel (phase 2) n'est qu'un cache régénérable dessus (`brain reindex` ne retranscrit rien, ne re-télécharge rien — il rescane juste les `.md`).

### Frontmatter concept/entity

```yaml
type: concept | entity
title: <nom canonique>
aliases: [<synonyme 1>, <traduction>, <sigle ou forme longue>]
entity_kind: société | marque | outil | plateforme | personne | régulateur   # entity seulement
topics: [[[<Topic>]]]
knowledge_domain: ecommerce | technical | general
cerveaux: [MERE, INTENTION, CREATION, TECHNIQUE, NICHE, META]   # liste fermée, qui consomme — vide = général
relations:
  - {type: dépend_de | utilise | permet | contredit | complète, target: "[[<autre page>]]"}
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [ecom, concept]   # ou entity
```

### `brains` — mémoire propre par cerveau, sans silo physique

Chaque cerveau (`MERE`/`INTENTION`/`CREATION`/`TECHNIQUE`/`NICHE`/`META`) doit pouvoir consulter *son* expérience accumulée avant de produire — pas juste écrire au wiki en fin de pipeline (boucle aujourd'hui à sens unique pour `copy`/`design`/`marketing`, déjà bidirectionnelle pour `persona`/`offres`). Solution retenue : **un tag, pas un dossier séparé**. Une idée comme `ROAS` peut nourrir `offres` ET `marketing` à la fois — un silo physique (`wiki/copy/`, `wiki/design/`…) forcerait soit un doublon, soit un choix arbitraire, et casserait l'anti-doublon déjà en place. Le tag `cerveaux:` en frontmatter donne à chaque cerveau une vue filtrée du même wiki partagé, sans dupliquer le stockage.

Protocole (ajouté aux inputs de chaque un fichier de cerveau) : avant de produire, `grep -l 'cerveaux:.*<NOM_CERVEAU>' wiki/concepts/*.md wiki/entities/*.md`, trier par `updated` décroissant, lire les pertinents. `/concept-extract` renseigne ce champ à la création/enrichissement — déduit du `knowledge_domain` et du contenu de la claim (ex. une claim sur le pricing → `offres`, sur un hook publicitaire → `marketing`+`copy`).

`relations` = liste **fermée** de 5 types. Ne pas inventer de types au fil de l'eau (ça re-complexifie le graph). Si aucun des 5 ne convient, la relation n'est probablement pas assez fondée pour être encodée — la mentionner en prose dans « Concepts liés » plutôt.

### Topics vs Concepts (distinction stricte)

| | Topic | Concept |
|---|---|---|
| Exemple | Ecommerce, Paid Ads, Intelligence Artificielle | CAC, ROAS, Creative Testing, RAG |
| Contenu propre | aucun — juste des liens | définition, chiffres, sources, contradictions |
| Fréquence de création | rare (poignée dans tout le vault) | à chaque vraie connaissance nouvelle |
| Test | « est-ce que ça mérite une définition et des chiffres, ou juste une liste de liens ? » liste → topic, définition → concept |

---

## Anti-doublon sémantique — 3 passes (phase 1, sans vector DB)

1. **Lexical.** Grep les frontmatter `title` + `aliases` de `wiki/concepts/*.md` et `wiki/entities/*.md`. Match exact ou quasi-exact (casse, accents, singulier/pluriel ignorés) → c'est la même page, on enrichit, fin de la passe.
2. **Jugement Claude.** Pas de match lexical → lire la liste des titres + aliases existants (quelques dizaines d'entrées, tient dans le contexte) et raisonner : *ce candidat désigne-t-il la même idée qu'une page existante, sous un autre nom ?* Exemple : « coût d'acquisition client » vs `CAC` déjà en page → même concept, ajouter l'alias, enrichir. Décision explicite, jamais silencieuse — elle apparaît dans le rapport dry-run.
3. **Zone vraiment grise** (concept relié mais distinct — ex. CAC et ROAS parlent tous deux d'argent mais ne sont pas la même idée) → nouvelle page, mais proposer une **relation** vers la page proche (`dépend_de`, etc.) plutôt qu'une fusion. Ne jamais fusionner deux idées distinctes pour « faire simple ».

Phase 2 ajoutera une passe embeddings *avant* le jugement Claude (pour présélectionner les candidats sur un vault large), mais le jugement final reste toujours humain-ou-Claude, jamais un seuil numérique pur — un test a montré que deux concepts liés mais distincts (CAC/ROAS en FR) peuvent avoir une similarité cosinus proche de vrais synonymes (0.85 vs 0.90), un seuil automatique isolé n'est pas fiable.

---

## Provenance

Chaîne obligatoire, jamais rompue : **concept → claim → source → timestamp**.

Toute ligne ajoutée dans `## Chiffres`, `## Contradictions` ou `## Sources` d'une page concept/entity porte : `(source: [[slug-source]] @HH:MM:SS)` + le label `cited`/`asserted`/`speculation` recopié tel quel depuis la claim d'origine. **Le label ne s'améliore jamais automatiquement** : une claim `asserted` dans la source reste `asserted` sur la page concept — c'est le garde-fou (rien d'`asserted`/`speculation` ne devient publiable sans vérification humaine).

Quand une claim de la source utilise un synonyme du nom canonique (ex. la source dit `[[Coût d'Acquisition Client]]` mais la page canonique est `CAC.md`), corriger le lien dans la page source en lien pointé avec libellé préservé : `[[CAC|Coût d'Acquisition Client]]` — jamais un lien orphelin vers un synonyme qui a déjà une maison.

---

## Hook opérationnel contextuel

Ne pas forcer un hook e-commerce sur du contenu technique ou général.

| `knowledge_domain` | Ce qu'on ajoute (si ça vient naturellement — jamais forcé) |
|---|---|
| `ecommerce` | pointeur vers niche/BRIEF NICHE/offre/copy concernés — comme le hook opé de la couche 1 |
| `technical` | pointeur vers le projet/l'architecture concernés (ex. ce système Knowledge Brain lui-même) |
| `general` | rien d'ajouté par défaut — la connaissance reste autonome, pas d'action inventée |

---

## Contradictions au niveau concept

Format dans `## Contradictions / points de vue` d'une page concept/entity :

```markdown
- **[[slug-source-A]] @12:31** : <claim A, label>
- **[[slug-source-B]] @08:12** : <claim B, contredit A, label>
```

Jamais de suppression. Une 3e source qui tranche s'ajoute comme 3e ligne, ne remplace pas les deux premières.

---

## `/concept-extract <slug-source> [--dry-run]`

Sans `--dry-run` : affiche le plan **et attend l'OK avant d'écrire** (même gate que `/ingest-video`). Avec `--dry-run` : affiche le plan, ne demande rien, n'écrit jamais — pour inspecter sans risque.

Rapport affiché :

```
Source : wiki/sources/2026-08-08-nom-slug.md

Concepts/entités détectés (filtre qualité > quantité appliqué) :
  [NOUVEAU]   CAC          (concept) — aucune page existante proche
  [ENRICHIT]  ROAS         (concept) — page existante, +1 chiffre, +1 source
  [ENRICHIT]  Meta Ads     (entity)  — page existante, alias "Facebook Ads" déjà couvert
  [LIÉ]       Creative Testing (concept) — proche de "A/B Testing" mais distinct → relation dépend_de proposée
  [IGNORÉ]    "campagne de novembre" — détail jetable, pas une connaissance durable

Relations proposées :
  ROAS --dépend_de--> CAC
  Creative Testing --dépend_de--> A/B Testing

Contradictions détectées :
  ROAS : cette source dit "viser 4x" (asserted) vs page existante "3x minimum" (asserted, source précédente) → les deux gardées, liées

Réconciliation (cerveaux impactés) :
  NICHE   : 1 précise, 0 contredit, 1 ajoute
  MERE    : 0 précise, 1 contredit — en attente d'arbitrage Raji
  → fiche : docs/superpowers/reconciliation/2026-08-08-04-NICHE.md, 2026-08-08-00-MERE.md

Hook opérationnel (knowledge_domain: ecommerce) :
  Niche X, section offre — <si applicable>
```

Filtre qualité (ce qui N'EST PAS un concept) : détail spécifique à une seule vidéo sans réutilisabilité, nom propre d'une campagne/promo ponctuelle, chiffre isolé sans le concept qu'il illustre. Un candidat qui ne survivrait pas à « est-ce qu'une 2e source en parlerait aussi ? » est ignoré.

---

## Erreurs courantes

| Erreur | Conséquence | Parade |
|---|---|---|
| Créer un concept par terme rencontré | wiki noyé, graph illisible | filtre qualité avant toute création — voir ci-dessus |
| Fusionner deux idées distinctes pour simplifier | perte d'info, mauvaises réponses `/brain-ask` plus tard | zone grise → relation, pas fusion |
| Lien vers un synonyme au lieu du nom canonique | page orpheline dupliquée plus tard | toujours réécrire en `[[Canonique|Libellé original]]` |
| Remplacer une claim contredite | perte de traçabilité, contradiction invisible | ajouter + lier, jamais remplacer |
| Créer un topic par sujet | topics = doublons de concepts | topic seulement pour grandes catégories stables, rare |
| Améliorer silencieusement un label `asserted` → `cited` | fait passer pour vérifié un chiffre qui ne l'est pas | le label suit la claim d'origine, jamais réévalué automatiquement |
