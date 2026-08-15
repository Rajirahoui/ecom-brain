# Arc de retour wiki → cerveaux — design

**Date :** 2026-08-15 · **Mode :** ATELIER · **Statut :** validé par Raji, prêt pour le plan d'exécution
**S'exécute avant** `2026-08-15-wiki-topics-design.md`, et avant l'ingest du module 09.

## 1. Problème

Le flux de connaissance va `raw → wiki` et s'arrête. Aucun processus ne remonte vers les cerveaux ce qu'un ingest apprend. Le vault accumule d'un seul côté — c'est ce que Raji a vu dans la vue graphique le 2026-08-15, avant qu'on le mesure.

Ce n'est pas de l'ignorance côté cerveau, c'est pire : **deux corpus se sont constitués en parallèle sur le même sujet, et personne ne les a comparés.**

| | `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` (12/08) | `wiki/concepts/` (ingéré le 14/08) |
|---|---|---|
| Forme | 8 critères pondérés notés 0-3, 5 vetos, protocole de mesure | les nombres, avec provenance horodatée et labels de confiance |
| G1 « Volume FR réel » | « 3 : tête solide + traîne large » — à dire d'expert | 30 000-120 000 sur la niche · 1 000-10 000 sur le mot-clé principal · ≥ 15 000 selon l'autre source |
| G3 « Difficulté atteignable » | « 3 : terrain mou » | KD ≤ 30 % (35 % max) |
| G7 « Économie du clic » | « 3 : CPC couvert » | CPC < 0,50 € |
| G8 « Compatibilité panier » | « 2 : correct » | 40-120 €, plancher retenu 40 € |

Le cerveau est **qualitatif**, le wiki porte les **chiffres**, et rien ne les relie. Une session qui ouvre une niche note « G1 = 2 » au jugé alors que le vault possède les seuils.

Le wiki a même déjà fait le travail difficile, et il est invisible depuis le cerveau : les deux sources **divergent d'un facteur 2** sur le plancher de volume (15 000 contre 30 000), et **Semrush sous-estime d'environ un tiers** face à Google Keyword Planner (3 600 contre 5 400 sur le même mot-clé). Un seuil de 30 000 posé sur Semrush vaut ~45 000 en données Google.

**Mesures d'état :**

| Mesure | Valeur |
|---|---|
| Pages concept+entity | 58 |
| Rattachements `cerveaux:` (champ rempli à 100 %) | 121 — INTENTION 38 · NICHE 30 · TECHNIQUE 23 · META 13 · CREATION 12 · MERE 5 |
| Concepts portant une divergence de sources explicite | **15** |
| Affirmations portant un label de confiance | 225, **toutes `asserted`** |
| Affirmations `verified` | **0** |
| Fichiers dans `Niches/` (la production) | **0** (seul `Niches.base` existe) |

Zéro `verified` et zéro niche disent la même chose : rien dans ce wiki n'a été confronté au réel. La boucle de feedback (étape 10) est le seul mécanisme qui produit du `verified`, et elle ne peut pas tourner sans store.

## 2. La frontière : qui a le droit de dire quoi

C'est la pièce qui empêche l'arc de retour de dégénérer en duplication — la faute que la règle « un seul endroit par chose » de `CLAUDE.md` interdit.

- Le **wiki** dit ce qu'une source **affirme**. Avec provenance, horodatage, label de confiance, et les divergences entre sources quand il y en a. **Jamais une décision du vault.**
- Le **cerveau** dit ce que le vault **décide de faire**. Le seuil retenu, le veto, l'ordre des étapes. Une décision **datée**.

« La Meute annonce 30 000 » et « on rejette sous 30 000 » ne sont pas la même phrase : la première est un fait sur une source, la seconde un engagement du vault. Deux natures d'énoncé, deux endroits, aucune duplication. Elles peuvent d'ailleurs diverger — Raji a le droit de retenir un seuil qu'aucune source n'annonce.

**Corollaire opérationnel :** un chiffre appliqué par une session vient toujours du cerveau. Le wiki ne s'applique pas, il se cite.

## 3. Les quatre issues d'une réconciliation

Pour chaque concept ingéré, contre le cerveau que son champ `cerveaux:` désigne :

| Issue | Effet côté cerveau | Effet côté wiki |
|---|---|---|
| **confirme** | rien à écrire | le concept gagne en confiance |
| **précise** | un critère qualitatif reçoit son ancrage chiffré | inchangé |
| **contredit** | **arbitrage explicite de Raji** → décision datée | la divergence reste consignée telle quelle |
| **ajoute** | nouveau critère, nouvelle section | inchangé |

Le cas `contredit` ne se tranche jamais par l'agent. Le wiki le dit lui-même à propos des seuils du module 05 : « ce sont des repères de formateur, pas des mesures ».

## 4. La discipline de liens tient — la citation se fait en chemin, pas en wikilink

Un fichier de cerveau **ne peut pas** wikilinker une page wiki (règle 4 de `CLAUDE.md` : jamais de lien vers un fichier d'un autre lobe). Le faire recoudrait les deux lobes et referait la boule par un autre chemin — exactement ce que l'autre spec s'emploie à défaire.

**Forme imposée de la citation, côté cerveau :**

> Plancher retenu : 30 000 recherches/mois sur la niche entière, mesuré sur Google Keyword Planner.
> Décision du 2026-08-15. Sources et divergences : `wiki/concepts/Volume de recherche`, `wiki/concepts/Validation de niche`.

Chemin en code inline, jamais `[[…]]`. **Zéro arête inter-lobe créée** : le graph ne bouge pas d'un pixel, et `graph_audit.py` doit continuer à rendre 0 violation.

## 5. Où le mécanisme s'installe

**a. Au gate d'ingest — pour que ça ne se reproduise plus.**
`.claude/commands/concept-extract.md` et la recette d'ingest gagnent une question **obligatoire** par concept extrait : *« est-ce que ça change ce qu'un cerveau DÉCIDE ? »*. Si oui, le concept entre dans une file de réconciliation au lieu d'être simplement classé. Un ingest n'est pas terminé tant que sa file est vide.

**b. Rattrapage one-shot — pour la dette déjà contractée.**
Le module 05 est ingéré et jamais réconcilié. La file se calcule directement depuis `cerveaux:`, qui est rempli à 100 %.

**Périmètre du rattrapage, borné par la décision suivante de Raji (ouvrir la première niche) :**

- **Traités maintenant : `04_CERVEAU_NICHE_ET_SOURCING` (30 pages), `01_CERVEAU_INTENTION_ET_VEILLE` (38 pages) et `00_CERVEAU_MERE` (5 pages).** Les deux premiers sont ce qu'une ouverture de niche mobilise — étapes 0-1 puis 7a. Le troisième entre malgré sa petite taille parce qu'il porte le **gate HALAL**, qui est transverse et a valeur de veto : il s'applique dès l'étape 2, pas à une étape qu'on pourrait différer. Ses 5 pages sont `Délai de livraison annoncé`, `Fausse urgence`, `PBN`, `Preuve invérifiable`, `Rétractation 14 jours` — toutes portent une divergence de sources, et une divergence non tranchée sur un veto est le pire endroit où en laisser une.
- **Différés : TECHNIQUE (23), META (13), CREATION (12).** Ils se réconcilient quand le pipeline atteint leur étape. Réconcilier un cerveau qu'on n'utilisera pas avant trois semaines, c'est produire de la décision non testée — la même faute que l'ingest en masse.

## 6. Arbitrages à poser à Raji

Le plan les remonte groupés, pas au fil de l'eau. Connus à ce stade :

1. **Un plancher de volume et un outil de référence.** Les sources divergent d'un facteur 2, et les outils d'un tiers. Sans ces deux nombres la grille du cerveau 04 n'est pas applicable. C'est le blocage n° 1.
2. **Les 15 concepts portant une divergence explicite** : `Validation de niche`, `Volume de recherche`, `Panier moyen`, `Ratio backlinks-trafic`, `Mot-clé de collection`, `SERP`, `AI Overview`, `Demande existante vs interruption`, `Effet wow`, `Niche émotionnelle`, `PBN`, `Fausse urgence`, `Preuve invérifiable`, `Délai de livraison annoncé`, `Rétractation 14 jours`. Ceux relevant de MERE et de la conformité passent en priorité — ils touchent le gate HALAL, qui a valeur de veto.

## 7. Vérification

| Critère | Cible |
|---|---|
| Violations de discipline de liens | **0** (aucun wikilink cerveau → wiki créé) |
| Arêtes uniques du graph | inchangé à ± 0 sur les lobes cerveau/wiki |
| Critères de la grille 04 sans ancrage chiffré | 0 sur les critères que le wiki couvre |
| Décisions écrites sans date ni chemin de source | **0** |
| File de réconciliation 04 + 01 + 00 | vide en fin d'exécution |
| Arbitrages posés à Raji | groupés en une passe, jamais tranchés par l'agent |

Contrôle mécanique : un script qui relit les fichiers de cerveau modifiés et échoue s'il y trouve un `[[` pointant vers `wiki/`.

## 8. Hors périmètre

- Les 3 cerveaux différés (TECHNIQUE, META, CREATION).
- La promotion `asserted → verified` : elle ne s'obtient que par la boucle de feedback d'un store réel, pas par un arbitrage.
- L'ingest des modules 09 et 13.
- Le squelette de topics : spec séparée, exécutée après.

## 9. Risques

- **Le risque principal est la duplication silencieuse.** Si une décision de cerveau recopie la phrase du wiki au lieu de la trancher, on crée deux vérités qui divergeront au prochain ingest. Mitigation : la forme imposée au § 4 — une décision porte une date et un chemin de source ; sans les deux, elle n'est pas une décision.
- **Second risque : trancher à la place de Raji.** Un agent qui « harmonise » 15 divergences produit une grille fausse et confiante. Mitigation : le cas `contredit` sort du périmètre de l'agent par construction, et le § 7 le vérifie.
- Réversible par `git revert` : aucun contenu wiki n'est modifié, seuls des fichiers de cerveau gagnent des sections.
