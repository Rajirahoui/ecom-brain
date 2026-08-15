# Recherche produit cross-canal — Plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** Donner au cerveau qui ouvre les niches un verdict économique rendu **avant** la fiche de marge, à partir de données gratuites : prix médian relevé sur la SERP, CPC, et coût catalogue.

**Architecture :** Un fichier créé porte la formule et le verdict ; l'entonnoir gagne deux étages (3b.0 relevé, 3c épreuve) ; la grille Google gagne la méthode de relevé qui rendait son plancher de panier inapplicable ; l'instrument de découverte Meta est requalifié sur place. Tout le reste **pointe** au lieu de recopier — les neuf formules canoniques restent dans les fiches de marge.

**Tech Stack :** Markdown Obsidian, Python 3 sans dépendance externe pour les contrôles existants (`check_frontiere.py`, `graph_audit.py`), git.

**Spec :** `docs/superpowers/specs/2026-08-15-recherche-produit-cross-canal-design.md`

## Global Constraints

- **Meta ne reçoit aucun budget.** C'est une surface de recherche, pas un canal de lancement.
- **Le verdict se rend à deux bornes de conversion : 0,5 % et 2 %.**
- **Prix marché : médiane et écart interquartile**, jamais moyenne tronquée. Échantillon **10 à 15** offres ; **moins de 10 → relevé non concluant**, il ne se complète pas au jugé.
- **Coût d'achat à l'étage 3c : prix catalogue × coefficient de passage**, marqué **non arbitré**, à recalibrer sur la première commande réelle.
- **3c ne remplace ni l'étage 4 ni V5.** V5 reste le seul verdict économique.
- **Le pré-filtre CPC garde 1,5 %** (il trie des centaines de requêtes) ; **l'épreuve 3c utilise les bornes** (elle tranche une niche). 40 %, 1,5 % et les bornes 0,5-2 % sont des **valeurs de passage**, recalibrées ensemble.
- **La marge nette visée par unité n'est pas la marge brute minimale.** Sans elle, l'épreuve calcule et **s'arrête sur « en attente du seuil »** — elle ne suppose jamais une valeur.
- **Discipline de liens** : un fichier du lobe 04 lie librement les autres fichiers de son lobe et son hub `[[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]]`. Il ne lie **jamais** une page `wiki/` ni un fichier d'un autre cerveau — ces renvois se font en **chemin inline entre backticks**.
- **Toute décision datée porte une date `AAAA-MM-JJ` et un chemin `wiki/…` en code inline dans le même paragraphe.**
- **Aucun fichier de `wiki/` n'est modifié**, ni corps ni frontmatter.
- **Aucune formule de `Fiches_Calcul_Marges.md` n'est recopiée** — la version rapide pointe.

## File Structure

| Fichier | Responsabilité |
|---|---|
| `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` *(créé)* | La formule du CAC prévisionnel, les deux bornes, les trois issues, l'entrée bloquante. Un seul sujet. |
| `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` *(modifié)* | G8 gagne la méthode de relevé ; G7 pointe la formule ; la coexistence 1,5 % / bornes est écrite. |
| `04_.../00_Cerveau NICHE.md` *(modifié)* | L'entonnoir § 3 gagne 3b.0 et 3c. |
| `04_.../Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md` *(modifié)* | Requalifié en instrument de découverte, branché sur l'étage 0 et sur V6. |
| `04_.../Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md` *(modifié)* | Pointeur vers la version rapide, aucune formule dupliquée. |
| `01_.../Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe.md` *(modifié)* | Pointe la formule en chemin inline. |
| `📜 Journal sessions.md`, `🗂️ DASHBOARD.md` *(modifiés)* | Clôture. |

---

### Task 1 : L'épreuve économique amont

Le fichier que tout le reste pointera. Il vient en premier pour cette raison.

**Files:**
- Create: `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md`
- Lire sans modifier : `04_.../Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md` (§ 4, les neuf formules) · `04_.../Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion.md` (§ 3, les leviers) · `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` (§ 4, G7 et G8)

**Interfaces:**
- Consomme : rien.
- Produit : le fichier que les tâches 2, 3, 4 et 5 citeront. Son titre de section canonique pour les renvois est **`§ 2 La formule`** et **`§ 3 Le verdict aux deux bornes`** — les tâches suivantes pointent ces numéros, ne les change pas.

- [ ] **Step 1 : Écrire l'en-tête et le cadrage**

Frontmatter au format des autres fichiers du cerveau (`type: method`, `title`, `updated: 2026-08-15`, `tags`). Puis un callout d'ouverture qui pose les trois choses que ce fichier est, et les deux qu'il n'est pas :

> Ce fichier rend un verdict économique **avant** la fiche de marge, avec des données gratuites et approximatives. Il ne remplace ni l'étage 4 ni le veto V5 — il élimine tôt et pour pas cher ce que l'étage 4 tranche tard et pour de bon.

- [ ] **Step 2 : Écrire § 2 La formule**

Bloc exact à écrire, sans le modifier :

```
  prix marché MÉDIAN relevé sur la SERP          (relevé 3b.0)
− coût d'achat catalogue × coefficient de passage
− frais variables : port sortant, emballage, frais de paiement, provision retours
= CONTRIBUTION UNITAIRE PRÉVISIONNELLE

  CAC PRÉVISIONNEL = CPC ÷ taux de conversion

  VERDICT :  contribution prévisionnelle  >  CAC prévisionnel + marge nette visée  ?
```

Sous le bloc, écrire la phrase qui justifie l'existence de la formule — le vault écrivait jusqu'ici le **plafond** (`CPC maximum supportable = contribution × taux de conversion`, G7) et jamais la **prévision** ; c'est la même algèbre lue dans l'autre sens, et c'est la seule direction dans laquelle se pose la question « ce CPC me coûte combien par vente ». **Ne recopie aucune des neuf formules de `Fiches_Calcul_Marges.md` § 4** : renvoie-y en wikilink (même lobe, autorisé) pour la contribution réelle.

Écrire l'exemple témoin, vérifié : `0,30 € ÷ 1 % = 30 €` de CAC — sur un produit vendu 30 €, la contribution ne peut structurellement pas atteindre 30 €, donc échec.

- [ ] **Step 3 : Écrire § 3 Le verdict aux deux bornes**

Table exacte, quatre lignes, en distinguant les issues de l'étape :

| | Condition | Suite |
|---|---|---|
| **GO économique** *(issue)* | l'inégalité tient à **0,5 %** | continue à l'étage 4 |
| **Pari** *(issue)* | tient à 2 % mais pas à 0,5 % | continue, le mot « pari » est écrit dans la fiche de validation |
| *Leviers* *(étape, pas issue)* | échec aux deux bornes | tester les leviers, le calcul se rejoue sur le panier obtenu et peut rendre GO ou Pari |
| **Stop** *(issue)* | échec aux deux bornes **et** aucun levier ne suffit | ligne au registre des écartées, avec le calcul qui l'a tuée |

Écrire explicitement : **une donnée approximative n'a pas le droit de tuer seule**, c'est pourquoi l'échec simple ne suffit pas.

Pour les leviers, **wikilink** vers `[[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion]]` § 3 (même lobe). Ne recopie pas la table des leviers.

- [ ] **Step 4 : Écrire § 4 Le coefficient de passage, non arbitré**

Le coût d'achat vient du prix catalogue affiché sur les places déjà connues du vault (`wiki/entities/1688`, `wiki/entities/AliExpress`, `wiki/entities/Alibaba` — cités en **chemin inline**, jamais en wikilink). Le coefficient couvre port entrant, emballage et frais.

Marquage obligatoire, sur le modèle exact du marquage « valeur de passage » déjà utilisé dans `Criteres_Volumes_et_Intention.md` : nommer la valeur retenue, dire qu'elle **n'est arbitrée par personne**, dire ce qui la remplacera (la première commande réelle), et dire ce qu'elle coûte si elle est fausse.

- [ ] **Step 5 : Écrire § 5 L'entrée bloquante**

La **marge nette visée par unité** est une entrée obligatoire. Écrire noir sur blanc qu'elle **n'est pas** la « marge brute minimale » attendue dans `00_CERVEAU_MERE/03_Strategie_Generale` (chemin inline) : la brute se lit avant port sortant, emballage, frais de paiement et provision retours, la nette après ; elles ne sont ni égales ni dérivables l'une de l'autre.

Comportement à écrire : sans ce nombre, l'épreuve calcule la contribution et le CAC aux deux bornes puis **s'arrête sur « en attente du seuil »**. Elle ne suppose **jamais** de valeur.

- [ ] **Step 6 : Écrire § 6 Anti-patterns et § 7 Definition of done**

Anti-patterns, au minimum : rendre un verdict 3c sans avoir fait le relevé 3b.0 · traiter le résultat de 3c comme un fait plutôt qu'une estimation · tuer une niche sur l'échec d'une seule borne · supposer une marge nette visée · recopier ici une formule des fiches de marge.

Definition of done : relevé 3b.0 daté présent · CAC calculé aux deux bornes · verdict écrit parmi GO / Pari / Stop, ou « en attente du seuil » · si Stop, le calcul qui l'a tuée est inscrit au registre des écartées.

- [ ] **Step 7 : Vérifier**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10
```
Attendu : `frontiere respectee`, code 0 · **0 violation de la discipline de liens** · le nombre de fichiers passe de 358 à **359** et les arêtes montent (le fichier est relié à son lobe) — c'est normal, seul le compte de violations ne doit pas bouger.

Vérifier aussi qu'aucun orphelin n'apparaît : le fichier doit être lié depuis son lobe.

- [ ] **Step 8 : Commit**

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md"
git commit -m "Write the forecast the vault only ever wrote as a ceiling"
```

---

### Task 2 : Le relevé de prix, et la coexistence des taux

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md`

**Interfaces:**
- Consomme : `Epreuve_Economique_Amont.md` § 2 (tâche 1), cité en wikilink — même lobe.
- Produit : la méthode de relevé que la tâche 3 nommera « étage 3b.0 » dans l'entonnoir.

- [ ] **Step 1 : Ajouter la méthode de relevé au protocole de G8**

Le § 4 (protocole) porte pour G8 : « prix réellement pratiqués par les concurrents → panier réalisable ». Il ne dit pas comment les relever. Ajouter la méthode :

- **Source** : première page Google sur la requête transactionnelle principale, plus l'onglet Shopping. Marketplaces incluses au relevé — elles pratiquent un prix réel — mais **notées comme telles**, la grille les lisant à part.
- **Échantillon** : **10 à 15** offres du même type de produit. **Moins de 10 → relevé non concluant**, il se dit tel quel et ne se complète pas au jugé.
- **Sortie** : **médiane**, 1er et 3e quartile, **date**, et la **requête exacte** utilisée. Sans la requête, le relevé n'est pas rejouable, donc il est à refaire.
- **Lecture de l'écart interquartile** : resserré → marché homogène, se positionner au-dessus est un pari sur la marque seule ; large → marché éclaté, une position haute est tenable et la cible 100-300 € est atteignable.
- **Ce qu'on refuse** : mélanger des gammes différentes dans un même relevé · retenir le prix qu'on aimerait afficher plutôt que celui qui est pratiqué · conclure sous 10 offres.

Écrire pourquoi la médiane et non la moyenne tronquée : sur 10-15 relevés elle ignore les aberrantes **sans règle d'exclusion à définir**, et l'écart interquartile donne en prime la lecture homogène/éclaté.

- [ ] **Step 2 : Écrire la coexistence des deux taux de conversion**

Dans la décision G7 (celle qui porte `plafond 3b = panier cible × 0,6 %`), ajouter un paragraphe qui lève l'apparente contradiction :

Le pré-filtre repose sur **1,5 %** parce qu'il trie des centaines de requêtes et doit rendre **un seul nombre**. L'épreuve 3c calcule aux bornes **0,5 % et 2 %** parce qu'elle rend un verdict sur **une** niche. Les trois valeurs — 40 %, 1,5 %, et les bornes — sont des **valeurs de passage** et se **recalibrent ensemble** dès qu'une niche aura tourné. Sans cette phrase, deux hypothèses différentes dans le même fichier passent pour une contradiction.

- [ ] **Step 3 : Faire pointer G7 vers la formule du CAC prévisionnel**

Ajouter au protocole de G7 un renvoi en **wikilink** (même lobe) vers `[[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont]]` § 2, en disant ce que la formule apporte que G7 n'a pas : G7 donne le **plafond** de CPC, l'épreuve donne le **CAC prévu** pour un CPC constaté. Ne recopie pas la formule.

- [ ] **Step 4 : Mettre le frontmatter à jour**

`updated: 2026-08-15` (il l'est peut-être déjà — vérifier, ne pas régresser).

- [ ] **Step 5 : Vérifier**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10 && grep -c "1,5 %" "04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md"
```
Attendu : code 0 · 0 violation · la valeur 1,5 % apparaît, et son paragraphe de coexistence aussi.

- [ ] **Step 6 : Commit**

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md"
git commit -m "Give the basket floor the measurement it always assumed"
```

---

### Task 3 : L'entonnoir gagne deux étages

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md` (§ 3, la table de l'entonnoir, et le paragraphe « Étage 3b, précision »)

**Interfaces:**
- Consomme : la méthode de relevé (tâche 2) et `Epreuve_Economique_Amont.md` (tâche 1).
- Produit : l'ordre d'exécution que toute session suivra.

- [ ] **Step 1 : Insérer la ligne 3b.0 avant 3b**

Nouvelle ligne dans la table de l'entonnoir, colonnes identiques aux existantes (`Étage | Question tranchée | Fichier / outil | Coût typique | Sortie si échec`) :

- Étage : **3b.0**
- Question : « Que pratique réellement le marché ? »
- Fichier : wikilink vers la grille Google, § 4 (protocole G8)
- Coût : « ~10 min »
- Sortie : « médiane sous le plancher → **stop sans notation** »

- [ ] **Step 2 : Insérer la ligne 3c après 3b**

- Étage : **3c**
- Question : « L'économie tient-elle avec des données gratuites ? »
- Fichier : wikilink vers `[[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont]]`
- Coût : « ~30 min »
- Sortie : « échec aux deux bornes **et** après leviers → stop »

- [ ] **Step 3 : Écrire le paragraphe « Étage 3c, précision »**

Sur le modèle du paragraphe « Étage 3b, précision » déjà présent. Il doit dire : 3c tranche sur des **estimations** gratuites ; il **ne remplace ni l'étage 4 ni V5** ; **une donnée approximative n'a pas le droit de tuer seule**, d'où l'exigence d'échec aux deux bornes **et** après leviers. Renvoi au fichier pour les seuils — **le hub oriente, il ne redonne aucun chiffre** (c'est la formule déjà employée dans ce fichier, réutilise-la).

- [ ] **Step 4 : Corriger le paragraphe « Étage 3b, précision »**

Il dit aujourd'hui que le panier passe avant le score. Ajouter que le panier se **mesure** désormais au relevé 3b.0, et non plus au jugé.

- [ ] **Step 5 : Vérifier la cohérence du compte d'étages**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && grep -n "sept étages\|huit étages\|neuf étages" "04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md"
```
Le titre § 3 dit « sept étages ». 3b.0 et 3c sont des **sous-étages** de 3 et 4, pas de nouveaux étages numérotés — donc le compte de sept reste juste, exactement comme 3a et 3b n'en font pas deux. Si la formulation actuelle rend cela ambigu, la préciser sans changer le nombre.

- [ ] **Step 6 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10
```
Attendu : code 0 · 0 violation.

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md"
git commit -m "Put the cheapest measurement first in the funnel"
```

---

### Task 4 : Meta requalifié en instrument de découverte

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md`
- Lire sans modifier : `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 2 (le veto V6 et son test à trois traces)

**Interfaces:**
- Consomme : le veto V6 et son test à trois traces.
- Produit : la trace de parole que V6 exige, et un flux de candidats vers l'étage 0.

- [ ] **Step 1 : Requalifier le fichier en instrument**

Aujourd'hui il est écrit comme une étape de validation d'un lancement Meta. Ajouter en tête un callout qui pose sa double nature : c'est un **instrument de lecture**, utilisable **quel que soit le canal de lancement**, et il garde son usage de validation le jour où un lancement Meta aura lieu.

Écrire explicitement, parce que c'est la décision de Raji du 2026-08-15 : **Meta ne reçoit aucun budget dans cette utilisation** — on lit la bibliothèque publicitaire, on n'y achète rien.

- [ ] **Step 2 : Brancher sur l'étage 0**

Ajouter au § 4 (« Où ça s'branche dans l'entonnoir ») que l'instrument sert **aussi en amont de l'étage 0** : il produit des candidats. La bibliothèque publicitaire et les patterns de courbe repèrent des produits à charge émotionnelle avant qu'aucune niche ne soit ouverte — donc avant l'anti-doublon, qui reste le premier filtre.

- [ ] **Step 3 : Brancher sur le veto V6**

Ajouter une section qui dit ce que l'instrument fournit à V6 : la **trace de parole** (dix messages d'acheteurs, en français, de moins de douze mois, racontant ce que le produit change dans une vie, dont trois recopiés avec URL et date). La bibliothèque publicitaire et les commentaires sous les créas sont l'endroit où ces mots se lisent.

**Ne recopie pas le test complet de V6** — les trois traces et le seuil de deux sur trois vivent dans `Criteres_Volumes_et_Intention.md` § 2. Renvoie-y en wikilink (même lobe) et ne donne ici que ce que cet instrument-ci produit.

- [ ] **Step 4 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10
```
Attendu : code 0 · 0 violation.

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md"
git commit -m "Turn the ad-library read into an instrument that serves any channel"
```

---

### Task 5 : Les pointeurs anti-duplication, et la clôture

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md`
- Modify: `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe.md`
- Modify: `📜 Journal sessions.md`, `🗂️ DASHBOARD.md`

**Interfaces:**
- Consomme : tout ce qui précède.
- Produit : l'état vérifié et consigné.

- [ ] **Step 1 : Faire pointer les fiches de marge vers la version rapide**

Dans `Fiches_Calcul_Marges.md`, § 8 (« Ce qui se décide ICI — et nulle part ailleurs »), ajouter que la version **rapide et amont** de ce calcul vit dans `[[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont]]` (wikilink, même lobe), qu'elle tourne sur des estimations gratuites, et que **ce fichier-ci reste la seule source des neuf formules**. Aucune formule ne se recopie dans l'autre sens.

- [ ] **Step 2 : Faire pointer le cerveau 01 vers la formule**

Dans `Pilotage_Encheres_et_Coupe.md`, ajouter le renvoi en **chemin inline entre backticks** — jamais en wikilink, c'est un autre lobe :

> Le CAC prévu pour un CPC constaté se calcule à l'étage 3c du cerveau NICHE : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 2.

- [ ] **Step 3 : Écrire l'entrée de journal**

Entrée datée du 2026-08-15 dans `📜 Journal sessions.md`, en tête, au format des entrées existantes. Elle porte : les quatre manques identifiés · ce qui a été construit · les cinq décisions de cadrage de Raji (Meta sans budget, bornes 0,5-2 %, médiane et interquartile, coefficient de passage non arbitré, instrument gardé en 04) · l'incohérence de taux tranchée · **et l'entrée bloquante** : la marge nette visée n'est pas la marge brute minimale, et l'épreuve reste en attente du seuil sans elle.

- [ ] **Step 4 : Mettre à jour le DASHBOARD**

Ajouter à « Ce que Raji doit encore fournir » la **marge nette visée par unité**, en disant qu'elle est **distincte** de la marge brute minimale déjà listée, et que sans elle l'épreuve 3c ne rend pas de verdict. Ajouter une ligne datée au § Log usine, au format des lignes existantes.

**Discipline de liens** : ces deux fichiers sont à la racine, ils ne lient que des **hubs**. Tout le reste en chemin inline.

- [ ] **Step 5 : Vérification finale**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" \
  && python3 _Scripts/check_frontiere.py \
  && python3 _Scripts/test_check_frontiere.py | tail -2 \
  && python3 _Scripts/test_route.py | tail -2 \
  && python3 _Scripts/graph_audit.py | head -10 \
  && git diff --stat 66805bf HEAD -- wiki/
```
Attendu : frontière respectée code 0 · les deux suites de tests passent · **0 violation de la discipline de liens** · `git diff` sur `wiki/` rend une **sortie vide**.

- [ ] **Step 6 : Commit**

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md" "01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe.md" "📜 Journal sessions.md" "🗂️ DASHBOARD.md"
git commit -m "Point both brains at the single forecast and record the session"
```

---

## Ce que ce plan ne fait pas

- Le lancement effectif sur Meta et la grille impulsion : inchangés.
- La recalibration des valeurs de passage (40 %, 1,5 %, bornes 0,5-2 %, coefficient de passage) : elle attend une niche réelle.
- Les cerveaux 02 et 05 : les leviers de bundle restent où ils sont écrits.
- L'ingest des modules 09 et 13.
