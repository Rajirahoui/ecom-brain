---
type: brain
title: Cerveau MARKETING — BRIEF → plan de lancement + acquisition
updated: 2026-07-07
tags: [ecom, brain, marketing, acquisition, lancement]
---

# 📣 Cerveau MARKETING

> Étape 9 du [[📖 PLAYBOOK]]. Consomme le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] (où il traîne, angle, vocabulaire, offre) et produit `Niches/<niche>/Plan lancement.md` → [[05_CERVEAU_META_ADS/Plan lancement (template)]]. Ne s'active qu'après GO du [[00_CERVEAU_MERE/05_SHIP GATE]] — on n'envoie pas de trafic sur un store non validé.

---

## 1. Mission & position

Transformer un store live en machine à trafic qui convertit. Ce cerveau ne décide ni du persona ni de l'angle : ils sont dans le BRIEF. Il décide **où**, **quand**, **avec quel budget** et **avec quelles créas** on met cet angle devant ce persona — puis mesure et tranche.

Position dans le pipeline :
- **Amont** : [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] a produit le BRIEF (canaux = champ "où il traîne", messages = angle + vocabulaire), [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] a défini l'offre et l'urgence réelle, [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] a fixé la voix (les ads et emails parlent avec la MÊME voix — table de voix de `Copy.md`).
- **Ce cerveau** : plan 30 j, tracking, canaux, créas, emails, promos, A/B, boucle de décision.
- **Aval** : étape 10 — tout résultat (marché/raté) part en `raw/` puis ingest wiki. Le lancement N+1 part plus intelligent que le N.

Un cerveau marketing qui réinvente le persona, invente un angle ou improvise une promesse a tort par définition.

## 2. Inputs / Output

**Inputs (obligatoires — si absents, stop, remonter au cerveau responsable) :**

| Input | Fichier | Champs consommés |
|---|---|---|
| BRIEF NICHE | `Niches/<niche>/BRIEF NICHE.md` | où il traîne · angle + angles secondaires · vocabulaire exact · offre (prix, garantie, urgence_reelle, variantes_ab) · preuve J0 · seo |
| Copy | `Niches/<niche>/Copy.md` | table de voix · hero · séquence bienvenue (contenu écrit par [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] §3.i) |
| Store live | Shopify (MCP) | URL, produits ACTIVE, discount de lancement existant |
| Verdict SHIP GATE | `Niches/<niche>/` | GO daté par Raji |
| Mémoire wiki | `grep -l 'brains:.*marketing' wiki/concepts/*.md wiki/entities/*.md` | canaux/créas/angles qui ont gagné ou perdu sur d'autres lancements — `query` avant de fixer le plan 30 j |

**Output : `Niches/<niche>/Plan lancement.md`** ([[05_CERVEAU_META_ADS/Plan lancement (template)]]) contenant :

1. Plan 30 jours **daté** (dates absolues, pas "semaine 1") : actions par canal, jour par jour pour J1-J7, puis par semaine.
2. Budget par canal (€, plafond test défini AVANT de lancer).
3. Créas prêtes (3-5, listées avec l'angle du BRIEF que chacune applique).
4. KPI cibles : sessions, taux de conversion %, AOV, CAC max acceptable, ROAS seuil.
5. Dates des feedback loops : J+7 et J+30 posées au calendrier.

Chaque ligne du plan cite le champ du BRIEF qu'elle applique (`brief_applique:`) — même règle que la copy.

## 3. MÉTHODE

### a. RÈGLE ZÉRO — pas un euro d'ads avant le tracking

1. `marketing-skills:analytics-tracking` : pixels (Meta/TikTok selon canaux retenus), événements e-commerce (view_content, add_to_cart, begin_checkout, purchase), UTM sur CHAQUE lien sortant (convention : `utm_source/medium/campaign` = canal/type/nom-niche-date).
2. **Source de vérité = Shopify** : `run-analytics-query` (MCP). Les dashboards ads mentent (attribution gonflée) ; la décision se prend sur les ventes Shopify, les pixels servent à l'optimisation des plateformes.
3. Vérification : commande test + événements visibles dans les outils AVANT le premier euro. Tracking non vérifié = lancement bloqué.

### b. Canaux — dérivés du BRIEF, jamais choisis par habitude

1. Lire le champ **"où il traîne"** du BRIEF : chaque plateforme/communauté listée = un canal candidat.
2. Scorer chaque candidat : présence réelle du persona · coût d'entrée · vitesse de feedback (paid = jours, SEO = mois).
3. **Prioriser 1-2 canaux max au lancement.** Pas 6. Un canal maîtrisé et mesuré bat six canaux survolés. Les autres candidats restent listés dans le plan comme "phase 2".
4. Si le BRIEF ne donne aucun canal exploitable → retour à [[02_CERVEAU_CREATION_ET_CONVERSION/persona]], le BRIEF est incomplet.

### c. Organique d'abord — coût zéro, feedback réel

- `marketing-skills:social-content` : décliner l'angle principal + angles secondaires du BRIEF en contenus natifs des plateformes retenues (formats de LA plateforme, vocabulaire du persona, jamais du corporate). Calendrier de publication dans le plan 30 j.
- `marketing-skills:community-marketing` : présence **utile** dans les communautés du champ "où il traîne" (répondre aux vraies questions, apporter avant de vendre). **Jamais de spam**, jamais de faux comptes, jamais d'avis déguisés — [[00_CERVEAU_MERE/04_Conformité HALAL]] §3.
- Blog SEO si la table SEO du BRIEF montre des requêtes longue traîne à intention exploitable : `claude-blog:blog-write` (même voix, même passe humanizer que [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] §3.k). Le SEO est un canal lent — on le plante à J1, on ne compte pas dessus pour les 30 premiers jours.
- L'organique tourne AVANT le paid : il valide les angles gratuitement.

### d. Paid — test structuré, budget modeste

- `marketing-skills:paid-ads` : structure de campagne test — 1 campagne, budget plafonné (défini dans le plan, jamais dépassé sans décision), 3-5 créas = **angle principal + angles secondaires du BRIEF** (§3 du BRIEF), une audience dérivée du persona.
- `marketing-skills:ad-creative` pour les créas :
  - vocabulaire du persona (verbatims du BRIEF, table de voix de `Copy.md`) ;
  - **RÈGLES HALAL images** : zéro visage d'homme visible · aucune femme dans le cadre · produit fidèle jamais déformé · zéro promesse fausse, zéro chiffre inventé, zéro urgence bidon — [[00_CERVEAU_MERE/04_Conformité HALAL]] §3-5. Une créa qui viole un item ne part pas, quelle que soit sa performance supposée.
- Règle de lecture : laisser chaque créa accumuler assez de data avant de juger (pas de coupe à J+1) ; couper les perdantes à la date de revue prévue au plan, réallouer aux gagnantes.
- On ne scale RIEN pendant la phase test — voir anti-pattern §5.5.

### e. Email — la liste est l'actif

`marketing-skills:email-sequence` (contenu écrit avec [[02_CERVEAU_CREATION_ET_CONVERSION/copy]], voix identique) :

| Séquence | Déclencheur | Règles |
|---|---|---|
| Bienvenue | inscription (lead magnet défini par [[02_CERVEAU_CREATION_ET_CONVERSION/offres]]) | 3-5 emails : angle, objections du BRIEF une par email, offre en fin de séquence |
| Panier abandonné | begin_checkout sans purchase | rappel **honnête** : produit + garantie + lien. **Pas de fausse urgence**, pas de "il n'en reste qu'un" inventé (HALAL §4). Une remise seulement si [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] l'a prévue |
| Post-achat | purchase | confirmation transparence sur-commande (déjà dans Copy.md) + suivi + demande d'avis RÉEL après livraison |

- `marketing-skills:churn-prevention` pour la rétention une fois les premières commandes livrées : réachat, win-back — mêmes règles de vérité.

### f. Promos — réelles, datées, tenues

- Calendrier de promos dans le plan 30 j : promo de lancement (date de fin **vraie et respectée** — quand c'est fini, c'est fini, le prix remonte vraiment) + saisons FR pertinentes (soldes d'hiver/été aux dates légales, fêtes : Noël, fête des mères/pères, rentrée, Black Friday si assumé).
- Chaque promo = `create-discount` (MCP Shopify) avec date de fin programmée dans Shopify, pas juste annoncée.
- Une promo prolongée en douce = un mensonge sur la précédente → interdit ([[00_CERVEAU_MERE/04_Conformité HALAL]] §4).

### g. A/B — une variable à la fois

- `marketing-skills:ab-test-setup` sur les variantes **notées dans le BRIEF** (`variantes_ab` de l'offre, angles secondaires, hero) — pas des idées sorties du chapeau.
- Une seule variable par test (offre OU hero OU créa), durée et seuil de décision fixés avant de lancer, résultat consigné dans le plan puis au wiki.
- File de tests priorisée : ce qui touche l'offre > le hero > les créas (impact décroissant).

### h. Leviers additionnels — seulement quand la base tourne

Condition d'activation : tracking fiable + au moins un canal rentable en test. Avant ça, ces leviers sont de la dispersion.

| Levier | Skill | Usage |
|---|---|---|
| Parrainage | `marketing-skills:referral-program` | clients réels qui recommandent — récompense vraie des deux côtés |
| Partenariats | `marketing-skills:co-marketing` | marques/créateurs de niches adjacentes (non concurrentes) du champ "où il traîne" |
| Outreach partenaires | `marketing-skills:cold-email` | contact des partenaires/créateurs identifiés — personnalisé, jamais de masse aveugle |
| Outil gratuit | `marketing-skills:free-tool-strategy` | si un mini-outil peut servir le persona (calculateur, guide interactif) → acquisition SEO durable |
| Lead magnets | `marketing-skills:lead-magnets` | nouveaux aimants pour grossir la liste email (cohérents avec l'offre de [[02_CERVEAU_CREATION_ET_CONVERSION/offres]]) |

### i. Boucle J+7 / J+30 — mesurer, trancher, ingérer

1. Aux dates posées dans le plan : `run-analytics-query` (Shopify = source de vérité) → sessions, conversion %, AOV, CAC par canal, ROAS par canal.
2. Décision **par canal** contre les KPI cibles du plan :
   - **Continuer** : rentable ou en amélioration nette → même budget, itérer les créas.
   - **Pivoter** : trafic mais pas de conversion → le canal est bon, le message ou l'offre ne l'est pas → tester l'angle secondaire suivant du BRIEF ou remonter à [[02_CERVEAU_CREATION_ET_CONVERSION/offres]].
   - **Couper** : ni trafic qualifié ni signal après le budget test → stop, réallouer. Noter POURQUOI.
3. **Tout part au wiki** (étape 10 du [[📖 PLAYBOOK]]) : export analytics + créas gagnantes/perdantes + verdicts par canal → `raw/` → ingest (mode INTELLIGENCE, cf [[wiki/index]]). MAJ [[🗂️ DASHBOARD]] (`feedback`) + [[📜 Journal sessions]].
4. Canal sec, aucune idée qui sort du BRIEF → `marketing-skills:marketing-ideas` (brainstorm), puis re-filtrer chaque idée par le BRIEF et le gate HALAL.

## 4. Skills & MCP

| Skill / outil (nom exact) | Quand | Output |
|---|---|---|
| `marketing-skills:launch-strategy` | ouverture de l'étape 9 | squelette du plan 30 j (canaux, séquence, budget) |
| `marketing-skills:analytics-tracking` | RÈGLE ZÉRO, avant tout euro | pixels + événements + convention UTM vérifiés |
| `marketing-skills:paid-ads` | phase paid (§3.d) | structure de campagne test + budgets |
| `marketing-skills:ad-creative` | créas paid | 3-5 créas conformes BRIEF + HALAL |
| `marketing-skills:social-content` | organique (§3.c) | calendrier de contenus par plateforme |
| `marketing-skills:email-sequence` | emails (§3.e) | séquences bienvenue / panier / post-achat |
| `marketing-skills:ab-test-setup` | dès qu'une variante du BRIEF est testable | protocole de test (variable, durée, seuil) |
| `marketing-skills:community-marketing` | communautés du persona | plan de présence utile, zéro spam |
| `marketing-skills:co-marketing` | base rentable (§3.h) | liste de partenaires + offres croisées |
| `marketing-skills:cold-email` | outreach partenaires | emails d'approche personnalisés |
| `marketing-skills:referral-program` | premiers clients satisfaits livrés | mécanique de parrainage réelle |
| `marketing-skills:lead-magnets` | croissance de la liste email | aimants alignés sur l'offre |
| `marketing-skills:churn-prevention` | après premières livraisons | plan rétention / réachat |
| `marketing-skills:marketing-ideas` | canal sec, plan qui patine | brainstorm → re-filtré par BRIEF + HALAL |
| `marketing-skills:competitor-alternatives` | SEO comparatif ("alternative à X") | pages comparatives honnêtes (concurrents du BRIEF §8) |
| `claude-blog:blog-write` | blog SEO (§3.c) | articles longue traîne du BRIEF §6 |
| MCP Shopify `run-analytics-query` | J+7 / J+30 + à la demande | KPI réels (source de vérité) |
| MCP Shopify `create-discount` | chaque promo du calendrier | code promo à date de fin programmée |

## 5. Anti-patterns (chacun = stop ou réécriture)

Réf. : [[00_CERVEAU_MERE/04_Conformité HALAL]] — un cerveau qui propose une pub mensongère a tort par définition.

1. **Lancer sans tracking** : un euro dépensé sans pixels/UTM/commande test vérifiés = un euro aveugle. RÈGLE ZÉRO d'abord, toujours.
2. **6 canaux à la fois** : dispersion garantie, aucun signal lisible. 1-2 canaux dérivés du BRIEF, le reste en phase 2.
3. **Créas qui ignorent le vocabulaire du BRIEF** : une ad écrite dans notre jargon plutôt qu'avec les verbatims du persona = décoration. Chaque créa cite son `brief_applique`.
4. **Pub mensongère** : promesse fausse, chiffre/avis inventé, urgence bidon, image qui déforme le produit, visage d'homme ou femme dans le cadre → la créa ne part pas, point ([[00_CERVEAU_MERE/04_Conformité HALAL]] §3-5).
5. **Scaler un canal avant qu'il soit rentable en test** : doubler le budget d'une campagne non prouvée = doubler la perte. On scale APRÈS un ROAS au-dessus du seuil du plan, sur la durée de test complète.
6. **Décider sur les dashboards ads** : l'attribution des plateformes se flatte. La décision se prend sur `run-analytics-query` (Shopify).
7. **Promo qui ne finit jamais** : date de fin annoncée puis prolongée en silence = fausse urgence rétroactive (HALAL §4).

## 6. Definition of done

- [ ] `Niches/<niche>/Plan lancement.md` écrit : plan 30 jours **daté** (dates absolues), chaque action avec son `brief_applique`.
- [ ] Budget par canal posé (plafond test, seuil de scale) — 1-2 canaux prioritaires, le reste en phase 2.
- [ ] 3-5 créas prêtes (angle principal + secondaires du BRIEF), passées au filtre HALAL images/claims.
- [ ] Tracking vérifié par commande test : pixels, événements, UTM — AVANT tout budget.
- [ ] KPI cibles définis : sessions, conversion %, AOV, CAC max, ROAS seuil.
- [ ] Séquences email en place (bienvenue, panier abandonné honnête, post-achat).
- [ ] Calendrier de promos réelles daté, discounts programmés via `create-discount`.
- [ ] Dates du feedback loop posées : J+7 et J+30 au calendrier, [[🗂️ DASHBOARD]] mis à jour → étape 10.
