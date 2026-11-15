# CLAUDE.md — Ecom Brain : usine à stores Shopify

> Constitution du vault, lue au début de chaque session. **On route d'abord, on agit ensuite.**
> Une niche entre, un store optimisé sort — full-auto via **Shopify MCP** (API officielle, zéro risque ToS). Marché **France/EU** par défaut.
> Ce fichier tient le routage, la hiérarchie, les gates et la discipline de liens. Tout le reste vit derrière un pointeur : le mode wiki dans [[wiki/_SCHEMA]], la manœuvre Shopify dans le cerveau TECHNIQUE, la carte des skills dans `_Systeme/Skills — carte d'intégration`.

---

## 🔀 Modes & Routing (lire en premier)

Deux gestes, dans cet ordre, avant toute action : **réfléchir** (pré-vol), puis **router** (mode → ligne de route).

### 1. Pré-vol — un skill de méthode passe avant l'étape

| La demande est… | Skill invoqué D'ABORD |
|---|---|
| construire/refondre ce qui n'existe pas (niche, offre, design, script, structure du vault) | `superpowers:brainstorming` — classification + design validé par Raji **avant** d'écrire |
| « ça marche pas », résultat inattendu, échec | `superpowers:systematic-debugging` |
| design approuvé, exécution en ≥ 3 étapes | `superpowers:writing-plans` → `superpowers:executing-plans` |
| avant d'annoncer « c'est fait » | `superpowers:verification-before-completion` |
| écrire du code dans `_Scripts/` | `superpowers:test-driven-development` |

Détail et cas limites : `00_CERVEAU_MERE/00_Orchestrateur` § 2. **Un gate ne rattrape jamais un pré-vol sauté.**

### 2. Mode — trois, jamais plus

| Mode | Quand | Piloté par | Touche |
|---|---|---|---|
| **OPÉRATIONNEL** (défaut) | un store avance : "nouvelle niche", brief, offre, design, copy, build, SEO, ship, lancement, "où en sommes-nous" | `00_CERVEAU_MERE/00_Orchestrateur.md` § 3A → `📖 PLAYBOOK.md` + le cerveau de l'étape | Niches/, DASHBOARD, Shopify (MCP) |
| **INTELLIGENCE** (wiki) | une connaissance entre ou sort : ingest · query · lint · transcribe · concept-extract · une URL ou un fichier déposé · "qu'est-ce qu'on sait sur X" | § 3B → **[[wiki/_SCHEMA]]** (couches, conventions, opérations, règles) + `wiki/index.md` | wiki/, raw/ |
| **ATELIER** (outillage) | ni l'un ni l'autre : un script, le graph, une permission, le routage lui-même, la mémoire, un commit | § 3C → `_Systeme/00_Outillage` + `_Scripts/` | `_Scripts/`, `_Systeme/`, `.claude/`, racine |

**Règle de routing :** *crée / optimise / lance un store* → OPÉRATIONNEL · *capture / synthétise / rappelle une connaissance* → INTELLIGENCE · *répare ou améliore la machine qui fait les deux* → ATELIER. Si ambigu entre les deux premiers : faire la tâche opé, puis **déposer passivement** une note dans le wiki.

### 3. Ligne de route — l'unique table de dispatch

Signal → étape → pilote → **skills exacts** → gate : `00_CERVEAU_MERE/00_Orchestrateur` § 3 (trois tables, une par mode). Elle est aussi lue par `_Scripts/route.py`, qui injecte la ligne qui matche au début de chaque prompt. Aucune route ne s'écrit ailleurs.

> [!note] Lire [[wiki/_SCHEMA]] dès qu'on entre en mode INTELLIGENCE
> Tout le mode y vit — layout, frontmatter, les 7 opérations, labels de confiance, formats. Il est hors de ce fichier exprès : une session opérationnelle ne le charge jamais.

## 🧭 Hiérarchie de contrôle (un chef, cinq cerveaux)

Les cerveaux ne sont **pas des pairs à plat**. Un cerveau mère au-dessus, cinq cerveaux spécialisés dessous, une racine d'artefact.

```
                    CLAUDE.md  ← constitution (ce fichier)
                        │
              00_CERVEAU_MERE  ← contexte global + gates (HALAL, SHIP GATE)
       [[00_CERVEAU_MERE/00_Orchestrateur]]  ← CHEF : route, arbitre, tient le fil
                        │  délègue selon l'étape (PLAYBOOK)
   ┌──────────┬─────────┼─────────┬──────────┐
  01          02        03        04         05
INTENTION  CRÉATION  TECHNIQUE  NICHE     META ADS
 (Google)  (persona   (Shopify  (filtre   (interruption)
           = RACINE    design)   amont)
           d'artefact : produit le BRIEF, que les autres CONSOMMENT)
```

- **[[00_CERVEAU_MERE/00_Orchestrateur]]** = le chef opérationnel. Il ne produit aucun livrable : il route la demande (mode + étape + cerveau), pose les gates au bon moment, arbitre les conflits (ordre d'autorité **HALAL > Brand > CRO > SEO > Perf**) et tient le fil de session. Il **pointe**, il ne récite pas.
- **Le Cerveau Mère porte ce qui ne change pas d'une niche à l'autre** : identité de marque, catalogue consolidé, stratégie, et les deux gates. Un cerveau spécialisé qui contredit le Cerveau Mère a tort par définition.
- **persona** (dans `02`) reste la **racine d'artefact** (produit le BRIEF) — distinct du contrôle : la racine dit *quoi*, le chef dit *qui agit quand*.
- **Contexte confiné** : chaque cerveau travaille avec ses propres fichiers. Une donnée ultra-spécifique reste dans son cerveau, elle ne remonte pas alourdir le Cerveau Mère. C'est ce qui évite qu'une session doive tout charger pour agir.
- **Skills propres vs partagés** : un skill peut appartenir à un seul cerveau (`ui-ux-pro-max` → `03`) ou être partagé (`marketing-skills:marketing-psychology` → `02` + `04`). Répartition dans `_Systeme/Skills — carte d'intégration` ; pour un partagé, on passe le contexte du cerveau appelant.
- **Discipline de liens** : voir § Architecture ci-dessous. Elle est contraignante, pas indicative.

## 🗺️ Source de vérité (un seul endroit par chose — jamais dupliquer)

| Type de connaissance | Vit dans | PAS dans |
|---|---|---|
| La route d'une demande (signal → étape → pilote → skills → gate) | `00_CERVEAU_MERE/00_Orchestrateur` § 3 | ici, la carte skills, le PLAYBOOK |
| La méthode (le pipeline usine, l'ordre des étapes) | `📖 PLAYBOOK.md` | wiki |
| L'expertise ET les recettes d'un cerveau (construire un persona, une offre, un design, une campagne…) | le dossier du **cerveau concerné** | PLAYBOOK/wiki |
| Ce qui est vrai sur toutes les niches (entité juridique, refus, planchers, catalogue, stratégie, gates) | `00_CERVEAU_MERE/` | les cerveaux spécialisés |
| L'identité d'**une** marque (nom, mission, valeurs, positionnement, voix, promesse) | `BRIEF NICHE` § 0, méthode dans `02_CERVEAU_CREATION_ET_CONVERSION/marque.md` | 00_CERVEAU_MERE |
| Outillage qui ne sert aucun cerveau en particulier (carte skills, recettes wiki/vidéo) | `_Systeme/` | cerveaux |
| Intelligence cumulative (personas construits, teardowns concurrents, offres gagnantes, swipe copy, fournisseurs, patterns CRO) | `wiki/` | les cerveaux |
| Transcript brut d'une vidéo (mot à mot, horodaté) | `raw/transcripts/` — immuable | wiki (n'y va que la synthèse citée) |
| État d'une niche (statut, étape, store, métriques, taches) | frontmatter de `Niches/<niche>/_index.md` (rendu live par `Niches/Niches.base` et par le Cockpit) ; une session qui fait avancer une niche met à jour `taches` en plus de `etape_suivante` | table markdown recopiée |
| Tracker vivant (vue d'ensemble + Prochaine action + log) | `🗂️ DASHBOARD.md` (embarque la Base) | wiki/log |
| Artefacts par niche (BRIEF NICHE rempli, blueprint, copy finale) | `Niches/<niche>/` | les cerveaux |
| Routeur cross-session (pointeurs) | mémoire `~/.claude/.../memory/` | — |

Test : *"quand est-ce que je fais ça ?"* → PLAYBOOK. *"comment je fais ça ?"* → le cerveau qui l'exécute. *"vrai sur toutes les niches ?"* → 00_CERVEAU_MERE. *"connaissance qui grandit à mesure qu'on apprend"* → wiki. *"produit d'une niche précise"* → Niches/.

---

## 🧠 LE BRIEF NICHE — artefact racine (la colonne vertébrale)

**Règle n°1 du système :** le BRIEF n'est pas un livrable parmi d'autres, c'est la racine. Il est produit dans le cerveau CRÉATION — `marque.md` écrit le §0, `persona.md` les §1-3 et §5-8, `offres.md` le §4 — et tous les autres cerveaux le **consomment**. Aucun cerveau ne réinvente la marque ou le persona dans son coin. Le BRIEF est le **seul** artefact liable d'un cerveau à l'autre.

> [!important] Une niche = une marque = un store
> Modèle acté le 2026-08-11. L'identité de marque (nom, mission, valeurs, positionnement, voix, promesse) se construit **par niche** et vit dans le BRIEF §0. Le Cerveau Mère ne garde que la couche opérateur : entité juridique, refus non négociables, planchers de service. Un élément qui ne serait pas vrai sur *tous* les stores n'a rien à y faire.

Schéma (template complet : [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]]) :

```yaml
niche / produit
marque:         nom + domaine, mission (étroite), valeurs (5 max, 3 viennent du gate),
                positionnement + anti-positionnement, voix, promesse (délai DÉCOMPOSÉ)
persona:        démo, psycho, journée type, douleurs, désirs, objections, vocabulaire exact, où il traîne
awareness:      niveau de conscience (Schwartz) + sophistication du marché
angle:          le gros mécanisme (big idea marketing)
offre:          prix psychologique, bundle, garantie, urgence (RÉELLE uniquement)
preuve:         ce qui crée confiance DANS cette niche
seo:            mots-clés cibles + intention
direction_art:  mood, couleurs, références visuelles
```

Le BRIEF rempli vit dans `Niches/<niche>/BRIEF NICHE.md`. Tout livrable (design, copy, offre, ads) cite le champ du BRIEF qu'il applique.

## 🏭 Pipeline usine (résumé — détail : [[📖 PLAYBOOK]])

```
0 anti-doublon → 1 intake niche → 2 persona → BRIEF NICHE → 3 offre → 4 blueprint design
→ 5 copy → 6 build Shopify (MCP) → 7 passe SEO → 8 SHIP GATE → 9 lancement → 10 feedback loop (analytics → wiki)
```

Une niche = une passe complète du pipeline. Reprise de session : "où en sommes-nous" → lire [[🗂️ DASHBOARD]], reprendre à l'étape marquée.

## 🚦 SHIP GATE (transverse, obligatoire)

> [!warning] Aucun store ne passe live sans la checklist `00_CERVEAU_MERE/05_SHIP GATE`, dans cet ordre
> **HALAL (veto) → Brand (confiance) → CRO (convertit) → SEO (trafic) → Perf (vitesse).**
> Un critère rate → on ne publie pas. Le gate est **intégré au build** (étapes 4-7), pas seulement vérifié à la fin. C'est aussi l'ordre d'arbitrage du chef ([[00_CERVEAU_MERE/00_Orchestrateur]] §4).

## ☪️ GATE HALAL — Bai Salam (transverse, veto absolu)

> [!danger] Veto absolu — une condition manque, on ne publie pas
> Tout store/produit passe `00_CERVEAU_MERE/04_Conformité HALAL` :
> - produit licite · pas de contrefaçon · description vraie (état, matière, origine)
> - **zéro chiffre/avis/témoignage inventé**
> - **zéro fausse urgence ni fausse rareté** (compteurs bidons, stocks mensongers = mensonge = interdit)
> - **zéro visage d'homme visible** + **aucune femme** sur les images
> - délai annoncé ≤ 30 j + respecté · transparence dropshipping/sur-commande · paiement intégral · fournisseur fiable

## 🔁 ANTI-DOUBLON (transverse)

Avant d'ouvrir une niche : vérifier qu'elle n'est PAS déjà en usine (active ou abandonnée avec raison). Inventaire courant → [[🗂️ DASHBOARD]]. Niche abandonnée = garder la ligne + la raison (on n'y retourne pas sans nouvelle donnée).

---

## Architecture

Architecture **5 Cerveaux + Cerveau Mère**. Un dossier = un cerveau = un lobe du graph. Chaque cerveau porte sa méthode, ses gabarits et ses fichiers de travail — on ne cherche plus « la ressource » ailleurs que dans le cerveau qui s'en sert.

```
Ecom Brain/
├── CLAUDE.md                ← constitution (ici)
├── 🚀 START HERE.md         ← index d'entrée
├── 📖 PLAYBOOK.md           ← pipeline usine (étapes 0→10) — le FIL, transverse aux cerveaux
├── 🗂️ DASHBOARD.md         ← tracker niches/stores + prochaine action
├── 📜 Journal sessions.md   ← historique daté
│
├── 00_CERVEAU_MERE/         ← CONTEXTE GLOBAL : ce qui est vrai sur TOUTES les niches
│   ├── 00_Orchestrateur.md      ← CHEF — route, arbitre, tient le fil (ne produit rien)
│   ├── 01_Constantes_Operateur.md ← entité juridique, refus, planchers — ce qui ne change JAMAIS
│   ├── 02_Catalogue_Produits.md ← catalogue consolidé toutes niches
│   ├── 03_Strategie_Generale.md ← objectifs, marchés, critères d'arrêt d'une niche
│   ├── 04_Conformité HALAL.md   ← VETO ABSOLU (transverse)
│   └── 05_SHIP GATE.md          ← aucun store live sans 5/5 (transverse)
│
├── 01_CERVEAU_INTENTION_ET_VEILLE/   ← capte la demande QUI EXISTE (SEO · GEO · Google Ads)
├── 02_CERVEAU_CREATION_ET_CONVERSION/← persona (RACINE : produit le BRIEF) · offres · copy
├── 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/← design · build Shopify MCP · tokens · perf
├── 04_CERVEAU_NICHE_ET_SOURCING/     ← FILTRE AMONT : valide par canal · sourcing · marges
├── 05_CERVEAU_META_ADS/              ← crée la demande par INTERRUPTION (Meta/TikTok)
│
├── _Systeme/                ← ne sert aucun cerveau en particulier (carte skills, recettes wiki/vidéo)
├── _Scripts/                ← automatisation versionnée (transcribe.sh, srt2md.py, relink.py)
├── Niches/                  ← un dossier par niche + Niches.base (tracker live)
│   └── <niche>/_index.md    ← record card (frontmatter = source de l'état, lu par la Base)
├── raw/                     ← sources immuables (intelligence) · `raw/transcripts/` = vidéos transcrites
└── wiki/                    ← base de connaissance générée (intelligence) + `wiki/_gabarits/`
```

**Deux axes, pas un seul.** Les dossiers disent **QUI** agit (le cerveau) ; le `📖 PLAYBOOK.md` dit **QUAND** (l'étape). Les deux se croisent :

| Étape du pipeline | Cerveau qui l'exécute |
|---|---|
| 0 anti-doublon · 1 intake niche | `04_CERVEAU_NICHE_ET_SOURCING` |
| 2a marque · 2b persona → BRIEF NICHE · 3 offre · 5 copy | `02_CERVEAU_CREATION_ET_CONVERSION` |
| 4 blueprint design · 6 build Shopify | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE` |
| 7a passe SEO · 7b Merchant Center | `01_CERVEAU_INTENTION_ET_VEILLE` |
| 8 SHIP GATE | `00_CERVEAU_MERE` (gate, pas production) |
| 9 lancement · ads | `05_CERVEAU_META_ADS` (payant) + `01` (organique/Google) |
| 10 feedback loop | `wiki/` (mode INTELLIGENCE) |

> [!note] Pourquoi il n'y a pas de cerveau RÉTENTION — décision du 2026-08-12
> La relation client après l'achat (email, SMS, réachat) n'appartient formellement à aucun des cinq. Elle est logée dans `05_CERVEAU_META_ADS` **par adjacence** : la base qu'elle monétise est celle que la publicité a payée. Le rattachement est imparfait et assumé.
> On ne crée pas le lobe tant qu'aucun store n'est live — un cerveau, c'est un hub, une place dans l'anneau, une entrée au PLAYBOOK et au routage. La condition de graduation est écrite dans `05_CERVEAU_META_ADS/Retention_Email_et_SMS`. La question n'est pas close, elle est datée.

**Google ≠ Meta, volontairement.** `01` capte une intention déjà formulée (l'internaute cherche) ; `05` crée la demande par interruption (l'internaute ne cherchait rien). Deux états d'esprit, deux méthodes, deux grilles de validation produit (`04`) — on ne lance pas sur Meta un produit qui ne marche que sur Google.

### 🔗 Discipline de liens (contraignante — elle fait le graph)

> [!important] Un fichier lie son cerveau, pas le vault entier
> 1. Un fichier lie **les autres fichiers de son propre cerveau** — librement.
> 2. Il lie **le hub de son cerveau** (`00_Cerveau <NOM>.md`).
> 3. Le hub d'un cerveau est **le seul** autorisé à franchir son lobe. Il lie `[[00_CERVEAU_MERE/00_Orchestrateur]]` (le rayon) **et les hubs voisins dans le pipeline** (l'anneau de relais) : `04 → 02 → 03 → 01 → 05 → wiki/index → 04`. Ce cycle est réel — la boucle de feedback referme le wiki sur la niche suivante. Rayons + anneau = une roue, pas une étoile : sans l'anneau, chaque lobe pend au bout d'un seul ressort et part à la dérive dans le graph.
> 4. **Jamais** de wikilink vers `📖 PLAYBOOK`, `🗂️ DASHBOARD`, `CLAUDE.md`, `🚀 START HERE`, ni vers un fichier d'un autre cerveau. On les cite en **texte simple**, chemin complet en code inline : « voir `📖 PLAYBOOK` étape 7 », pas `[[📖 PLAYBOOK]]`.
> 5. Exception unique : le **BRIEF NICHE**, artefact partagé, reste liable depuis n'importe quel cerveau.
> 6. **La règle vaut dans les deux sens.** Le graph d'Obsidian n'est pas orienté : un index qui pointe 15 fichiers de cerveaux recoud 15 lobes, exactement comme 15 liens entrants. Les fichiers racine et `_Systeme/` ne lient donc **que des hubs** — les 6 cerveaux, `wiki/index`, `wiki/_SCHEMA` — plus les autres fichiers racine. Le reste se cite en chemin.
>
> Les hubs portent des `aliases` (`CREATION`, `Cerveau 02`, `Wiki`…) : `[[CREATION]]` suffit, et un alias ne crée aucune arête.
>
> Mesure : `python3 _Scripts/graph_audit.py` · Application : `python3 _Scripts/delink.py --dry-run` puis sans le flag. Un lien navigationnel de plus = un lobe de moins.

---

## 🛒 Invariants Shopify

Ces quatre-là valent sur **tous** les stores, à toutes les étapes. Le reste de la manœuvre MCP (outils dédiés puis GraphQL, création du store, thème, analytics) vit dans `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)` et se lit au moment du build.

- **Une niche = un store.** `switch-shop` puis `get-shop-info` **avant toute écriture** — le mapping niche ↔ store vit dans `🗂️ DASHBOARD.md`, nulle part ailleurs.
- **Mode brouillon par défaut.** Produits en `DRAFT`, store sous mot de passe. Le passage en `ACTIVE` se fait à l'étape 8, après SHIP GATE 5/5 et GO de Raji.
- **Marché FR/EU.** Français, prix TTC, mentions légales, CGV, rétractation 14 j, RGPD.
- **Tout retour d'expérience remonte au wiki.** `run-analytics-query` après lancement → `raw/` → ingest. Le store N+1 part plus intelligent que le N.

## 🧰 Skills & MCP

Chaque cerveau **orchestre des skills existants** au lieu de réinventer. Deux familles, et elles ne se mélangent pas :

- **Skills de méthode** (`superpowers:*`) — ils décident *comment* on travaille, et passent **avant** l'étape. Table de pré-vol ci-dessus, détail dans `00_CERVEAU_MERE/00_Orchestrateur` § 2.
- **Skills d'exécution** (marketing, seo, shopify, ui-ux, obsidian…) — ils font le travail spécialisé *dans* une étape. Quel skill à quelle étape : les tables `00_Orchestrateur` § 3 · pourquoi et comment l'appeler : `_Systeme/Skills — carte d'intégration`.

Constante quel que soit le skill : **carrousels produit** via `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)` (réf concurrent + produit réel, 1 chat par produit) ; **autres visuels** (bannières, sections, créas ads) via `mcp nanobanana`. Dans les deux cas **règles halal appliquées** (zéro visage d'homme visible, aucune femme). Tout output d'un skill passe le gate HALAL avant d'entrer dans un livrable — les skills marketing génériques proposent volontiers fausse urgence et faux avis.
