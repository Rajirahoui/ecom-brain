# Recalibrage de la grille 04 et recherche de 5 niches — Plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** Réindexer la grille de validation sur les quatre arbitrages de Raji du 2026-08-15, puis qualifier cinq niches jusqu'au verdict de l'étage 3c.

**Architecture :** Quatre modifications de cerveau d'abord — elles changent les seuils contre lesquels la recherche va mesurer, donc elles passent avant. Le plancher de volume se déplace de la grappe vers la tête, ce qui oblige à rebâtir l'échelle de G1 et à réécrire V1. Puis la recherche : intake large au tableur, shortlist de cinq, et sur ces cinq les axes qui ne demandent aucune autorisation d'outil.

**Tech Stack :** Markdown Obsidian, Python 3 sans dépendance (`check_frontiere.py`, `graph_audit.py`), Playwright MCP pour les relevés navigateur, git.

**Spec :** `docs/superpowers/specs/2026-08-15-recalibrage-grille-et-recherche-5-niches-design.md`

## Global Constraints

- **Plancher de volume : 8 000/mois FR sur le mot-clé principal, mesuré sur Ubersuggest.** Jamais sur la grappe cumulée, jamais sur Semrush.
- **Marge nette visée : 100 € par unité**, lue **après** port sortant, emballage, frais de paiement et provision retours.
- **Profondeur catalogue : ≥ 15 références sourçables**, variantes comprises, chez un fournisseur tenant ≤ 30 jours.
- **Cinq niches cherchées, une seule construite.** Les quatre autres restent qualifiées au registre.
- **Le tableur est une couche d'intake**, il ne remplace ni les 7 vetos, ni le gate HALAL, et sa colonne « Note /10 » ne décide rien.
- **Aucun chiffre inventé.** Un nombre non relevé s'écrit « en attente », jamais estimé de tête.
- **Tout relevé porte son outil et sa date.** Un relevé sans les deux est à refaire.
- **Discipline de liens** : un fichier du lobe 04 lie librement son lobe et son hub ; jamais une page `wiki/`, jamais un autre cerveau — ces renvois se font en **chemin inline entre backticks**.
- **Toute décision datée porte une date `AAAA-MM-JJ` et un chemin `wiki/…` en code inline dans le même paragraphe.**
- **Aucun fichier de `wiki/` n'est modifié.**
- **Contrôle négatif de recopie obligatoire avant chaque commit** (protocole allégé du 2026-08-15) : grep des formulations saillantes des fichiers lus-sans-modifier, sur les seules lignes ajoutées du diff. Le contrôle teste un **compte**, jamais un code de sortie de pipe.

## File Structure

| Fichier | Responsabilité |
|---|---|
| `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` *(modifié)* | V1, l'échelle de G1, la décision de plancher, le protocole, la fiche de score, la definition of done — sept endroits portent le seuil. |
| `04_.../Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` *(modifié)* | § 5 : la marge nette visée cesse d'être vide. |
| `04_.../00_Cerveau NICHE.md` *(modifié)* | Étage 5 de l'entonnoir : le délai n'est plus la seule condition fournisseur. |
| `04_.../Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md` *(modifié)* | La méthode de comptage des 15 références. |
| `04_.../Template Recherche Produit (ECOM BOSS).xlsx` *(déplacé)* | Le tableur, rangé dans le cerveau qui s'en sert. |
| `04_.../Tableur de recherche produit.md` *(créé)* | La note d'articulation tableur ↔ grille. |
| `🗂️ DASHBOARD.md` *(modifié)* | Bloquants et prochaine action remis à jour. |
| `Niches/<niche>/_index.md` ×5 *(créés)* | Une record card par candidate qualifiée. |

---

### Task 1 : Le plancher de volume, et l'échelle de G1 rebâtie

Elle vient en premier : c'est le seuil contre lequel toute la recherche va mesurer.

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md`

**Interfaces:**
- Consomme : rien.
- Produit : le plancher `8 000/mois sur la tête` et les quatre bandes de G1, que les tâches 5 et 6 opposeront aux candidates.

- [ ] **Step 1 : Réécrire le veto V1**

Ligne 38, colonne « Veto ». Le texte actuel — « Aucun volume FR mesurable sur **toute** la grappe (tête + variantes + questions) » — décrivait une absence totale de demande ; la porte est désormais chiffrée. Remplacer la cellule de veto par :

`**Mot-clé principal sous 8 000 recherches/mois** en France (Ubersuggest, relevé daté) — ou aucun volume mesurable sur la grappe`

Garder les colonnes « Pourquoi » et « Alternative éventuelle » inchangées : le motif (pas de demande à capter) et le reroutage vers la grille impulsion valent toujours.

- [ ] **Step 2 : Rebâtir les quatre bandes de G1**

Ligne 60. L'échelle actuelle est indexée sur la grappe cumulée et devient incohérente avec une porte posée sur la tête. Bloc exact à écrire dans la colonne des bandes :

```
0 : tête < 8 000/mois → **V1** · 1 : tête 8 000 à 15 000, ou tête au-dessus mais grappe < 2 × la tête (requête isolée, pas une niche) · 2 : tête 15 000 à 40 000 **et** grappe ≥ 2 × la tête · 3 : tête > 40 000 **et** grappe ≥ 3 × la tête, marques retirées, **sans borne haute**
```

Le rapport grappe/tête est ce qui remplace l'ancien cumul : il mesure la même chose — l'existence d'une traîne — sans faire de la grappe la porte.

- [ ] **Step 3 : Réécrire la décision de plancher**

Lignes 79-80, le callout `[!check] Décision du 2026-08-15 — le plancher de volume, l'outil qui le mesure, et l'encadré qu'on lit`.

Ce qui **reste mot pour mot** dans ce callout, parce que rien ne l'a invalidé : le passage sur l'outil (3 600 contre 5 400, Ubersuggest retenu parce qu'il tombe sur la mesure de référence et qu'il est câblé en MCP), et le piège des deux encadrés « volume total » (6,1 K contre 26,5 K).

Ce qui **change** : le nombre et le périmètre. Écrire, en remplacement de la première phrase du callout, un texte qui dit les trois choses suivantes — le nouveau seuil, ce qu'il remplace, et pourquoi la baisse n'est pas un effondrement :

- G1 se note contre **8 000 recherches mensuelles France sur le mot-clé principal**, relevées sur Ubersuggest.
- Ce seuil **remplace** le plancher de 30 000/mois sur la grappe cumulée nette, arbitré le matin même. Écrire la date des deux décisions, pour qu'on sache laquelle est la dernière.
- L'équivalence, chiffrée : une grappe fait couramment 3 à 6 fois sa tête, donc 8 000 de tête correspond à 25 000-50 000 de grappe brute, soit 17 000-35 000 net de marques — l'ancien plancher tombe dans cette fourchette. Ajouter le motif de fond : **une grappe se gonfle en y versant des variantes, une tête ne se gonfle pas.**

Le callout garde son titre et sa ligne finale `Sources et divergences : wiki/concepts/Validation de niche, wiki/entities/Google Keyword Planner, wiki/concepts/Panier moyen` en code inline.

- [ ] **Step 4 : Mettre le protocole de G1 en accord**

Ligne 112, cellule « Protocole » de G1. Le texte dit aujourd'hui « Additionner la grappe entière, retirer les marques et les termes parasites, comparer le net au plancher de **30 000/mois** ». Le remplacer par un protocole en deux temps : relever d'abord le **mot-clé principal** et le comparer au plancher de 8 000 ; relever ensuite la grappe pour calculer le **rapport grappe/tête** qui fixe la bande. Conserver la mention « localisation France, langue française » et les trois appels d'outil (`keyword_overview`, `keyword_suggestions`, `google_suggestions`).

Ajouter au « Piège fréquent » de la même ligne : `comparer le plancher à la grappe au lieu de la tête — l'ancien seuil de 30 000 portait sur la grappe, le nouveau ne porte que sur la tête`.

- [ ] **Step 5 : Corriger le paragraphe « Sur G1 »**

Ligne 133. Il oppose l'ancien repère qualitatif au « plancher chiffré ci-dessus : **30 000/mois sur la grappe nette**, la tête seule ne décidant plus de rien ». Cette phrase dit maintenant l'inverse de la règle. La réécrire : c'est désormais **la tête qui décide de l'entrée**, et la grappe qui dit si la tête est isolée ou portée. Conserver intégralement la fin du paragraphe — « une requête à faible volume mais à intention d'achat très forte et à panier élevé peut valoir mieux qu'une requête à gros volume purement informationnelle — c'est G2 et G8 qui rattrapent ce cas, pas G1 » — elle reste vraie.

- [ ] **Step 6 : Mettre la fiche de score en accord**

Ligne 164 : `volume_grappe:    <n>/mois cumulés, marques retirées (ubersuggest, <date>)  # plancher 30 000`.

La fiche porte déjà `requete_tete:` à la ligne 162. Déplacer le plancher sur elle et transformer la ligne grappe en rapport. Bloc exact :

```yaml
requete_tete:     "<requête>" ~<n>/mois (ubersuggest, <date>)   # plancher 8 000 — V1 en dessous
volume_grappe:    <n>/mois cumulés, marques retirées (ubersuggest, <date>)
ratio_grappe:     <grappe ÷ tête> ×                             # < 2 → G1 plafonné à 1
```

- [ ] **Step 7 : Mettre la definition of done en accord**

Ligne 242. Remplacer « grappe cumulée **nette de marques** comparée au plancher de 30 000/mois » par le nouveau contrôle : mot-clé principal comparé au plancher de **8 000/mois**, **et** rapport grappe/tête calculé. Garder « avec outil et date pour chaque requête » et « encadré de lecture identifié ».

- [ ] **Step 8 : Vérifier qu'aucun 30 000 ne survit dans ce fichier**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && grep -n "30 000\|30000" "04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md"
```
Attendu : les seules occurrences restantes sont celles qui **racontent** l'ancien seuil dans la décision du Step 3. Toute occurrence qui *applique* encore 30 000 comme seuil courant est un défaut à corriger.

- [ ] **Step 9 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10
```
Attendu : code 0 · 0 violation · 359 fichiers, arêtes inchangées (aucun lien ajouté).

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md"
git commit -m "Move the volume floor from the cluster to the head keyword"
```

---

### Task 2 : La marge nette visée cesse d'être vide

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` (§ 5)
- Modify: `🗂️ DASHBOARD.md`

**Interfaces:**
- Consomme : rien.
- Produit : le seuil de 100 € nets que la tâche 6 opposera aux cinq candidates. Sans lui, l'épreuve 3c rend « en attente du seuil » et la tâche 6 ne peut conclure sur aucune.

- [ ] **Step 1 : Écrire la valeur dans le § 5**

`Epreuve_Economique_Amont.md` § 5 dit aujourd'hui que la marge nette visée est une décision de Raji, et décrit le comportement quand elle manque. Ajouter un callout `[!check] Décision du 2026-08-15` qui porte :

- La valeur : **100 € de marge nette par unité vendue**, après port sortant, emballage, frais de paiement et provision retours.
- D'où elle vient : le tableur de recherche produit de Raji, dont l'onglet Instructions pose 100 € comme le minimum pour absorber le coût d'acquisition Google Ads.
- **Le piège à ne pas reprendre** : la colonne du tableur calcule `P. VENTE − P. ACHAT`, donc une marge **brute**. Les 100 € retenus sont **nets** — arbitrage explicite de Raji, plus strict que ce que le tableur calcule. Son seuil de rejet sous 80 € est un seuil brut propre au tableur et ne remonte pas ici.
- Un chemin `wiki/` en code inline dans le même paragraphe, pour satisfaire la règle de frontière : `wiki/concepts/Panier moyen`.

**Ne pas supprimer** le comportement « en attente du seuil » décrit au § 5 : il reste la règle si le seuil venait à être retiré, et il couvre le cas d'une niche dont la fiche a été ouverte avant cette décision.

- [ ] **Step 2 : Retirer le bloquant du DASHBOARD**

Dans `🗂️ DASHBOARD.md`, bloc `[!question]- Ce que Raji doit encore fournir`, la ligne « **La marge nette visée par unité** … Bloquant pour l'étage 3c, ajouté le 2026-08-15 » n'a plus lieu d'être. La remplacer par une ligne qui **acte** la fourniture : la valeur est de 100 € nets, arbitrée le 2026-08-15, l'étage 3c n'est plus bloqué. Garder la distinction brute/nette dans la phrase — c'est elle qui empêchera de reprendre le mauvais nombre plus tard.

Laisser les autres bloquants intacts, en particulier les 4 chiffres de `00_CERVEAU_MERE/03_Strategie_Generale` et l'autorisation d'ubersuggest.

- [ ] **Step 3 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && grep -c "en attente du seuil" "04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md"
```
Attendu : code 0 (le nouveau callout porte sa date **et** son chemin wiki) · le comportement « en attente du seuil » est toujours présent, au moins 3 occurrences.

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md" "🗂️ DASHBOARD.md"
git commit -m "Give the forecast the net margin target it was waiting for"
```

---

### Task 3 : La profondeur de catalogue devient une condition de l'étage 5

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md` (table de l'entonnoir, étage 5)
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md`

**Interfaces:**
- Consomme : rien.
- Produit : le critère `≥ 15 références` que la tâche 6 vérifiera sur chaque candidate.

- [ ] **Step 1 : Étendre l'étage 5 de l'entonnoir**

Table du § 3 du hub, ligne `**5**`. Aujourd'hui la question tranchée est « Un fournisseur réel tient-il le délai ≤ 30 j ? » et la sortie « délai réel > 30 j → stop ». Le fournisseur doit maintenant répondre de deux choses. Nouvelle ligne, colonnes identiques :

- Question : `Un fournisseur réel tient-il le délai ≤ 30 j, et la niche porte-t-elle 15 références ?`
- Fichier : inchangé, le wikilink vers `[[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique|Contacts, agents & logistique]]`
- Coût : inchangé, `jours (échantillon)`
- Sortie : `délai réel > 30 j → stop · moins de 15 références sourçables → stop`

- [ ] **Step 2 : Écrire le paragraphe « Étage 5, précision » dans le hub**

Sur le modèle des paragraphes « Étage 3b, précision » et « Étage 3c, précision » déjà présents, et en respectant la convention du fichier : **le hub oriente, il ne redonne aucun chiffre** — sauf le 15, qui est la condition elle-même et non un seuil de méthode.

Il doit dire : le modèle est **une niche = une marque = un store**, et une boutique à trois références n'est pas un store ; Google Ads peut ne pousser qu'un produit héros, le catalogue derrière doit exister quand même ; les variantes comptent, ce qui est un assouplissement délibéré. Renvoi à la méthode de comptage en chemin inline : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md` § A2 bis.

- [ ] **Step 3 : Écrire la méthode de comptage, en § A2 bis**

Dans `Contacts_Agents_et_Logistique.md`, insérer une section `## A2 bis. Compter les références d'une niche` juste après `## A2. Qualifier un fournisseur avant de s'engager`. Elle porte :

- **Ce qui compte pour une référence** : une variante distincte réellement commandable — trois tailles d'un même sac font trois références. C'est l'assouplissement voulu par la décision.
- **Ce qui ne compte pas** : une référence qu'aucun fournisseur identifié ne tient · une référence chez un fournisseur au délai supérieur à 30 jours · une couleur ou une taille annoncée sur une fiche mais indisponible au palier qu'on commanderait.
- **Le seuil** : 15 références. En dessous, l'étage 5 s'arrête et la niche part au registre des écartées avec le compte relevé.
- **Ce que le compte doit porter** : le fournisseur, la date, et le palier de commande retenu — sans quoi le compte n'est pas rejouable.

Écrire aussi le motif de fond, en une phrase : un catalogue trop court fait un store qui ne tient ni un menu, ni un maillage interne, ni une seconde vente.

- [ ] **Step 4 : Ajouter le critère à la definition of done du fichier fournisseur**

Section `## Definition of done` de `Contacts_Agents_et_Logistique.md` : ajouter une case `- [ ] Nombre de références sourçables compté et daté, comparé au seuil de 15 — fournisseur et palier de commande inscrits.`

- [ ] **Step 5 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10 && grep -c "15 références\|15 refs" "04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md"
```
Attendu : code 0 · 0 violation · le seuil apparaît au moins deux fois dans le fichier fournisseur.

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md" "04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md"
git commit -m "Make catalogue depth a supplier-stage condition, not an afterthought"
```

---

### Task 4 : Le tableur rangé, et son articulation écrite

**Files:**
- Move: `Copie de Template-Recherche-Produit-ECOM-BOSS.xlsx` → `04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx`
- Create: `04_CERVEAU_NICHE_ET_SOURCING/Tableur de recherche produit.md`

**Interfaces:**
- Consomme : rien.
- Produit : le fichier de saisie que la tâche 5 remplira.

- [ ] **Step 1 : Déplacer le tableur avec git**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain"
git mv "Copie de Template-Recherche-Produit-ECOM-BOSS.xlsx" "04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx" 2>/dev/null || mv "Copie de Template-Recherche-Produit-ECOM-BOSS.xlsx" "04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx"
```

Le `||` couvre le cas où le fichier n'est pas suivi par git — il a été déposé à la racine et n'a jamais été committé.

- [ ] **Step 2 : Écrire la note d'articulation**

Créer `04_CERVEAU_NICHE_ET_SOURCING/Tableur de recherche produit.md`, frontmatter au format du cerveau (`type: methode`, `title`, `cerveau: NICHE`, `updated: 2026-08-15`, `tags`).

Contenu, dans cet ordre :

1. **Ce que le tableur est** : une couche d'**intake**, pour la phase où l'on brasse vingt à trente idées et où la grille coûterait trois heures par candidate. Quatre onglets : Instructions, Recherche Produit, Top 5 à lancer, Dashboard.
2. **Ce qu'il n'est pas** : un remplacement de la grille. Il n'a ni les sept vetos, ni le gate HALAL, et il ne rend aucun verdict daté.
3. **La table de correspondance** de ses critères vers ceux de la grille :

| Critère du tableur | Où il atterrit dans la grille |
|---|---|
| Volume Semrush ≥ 8 000 | G1, **mais relevé sur Ubersuggest** — le seuil est repris, l'outil non |
| Marge nette ≥ 100 € | l'entrée bloquante de l'épreuve 3c — **nette**, pas la colonne brute du tableur |
| Concurrence Ads faible/moyenne | G7 (économie du clic) et G3 (difficulté) |
| Saisonnalité | G6 et le veto V7 |
| Note /10 ≥ 7 | **rien** — voir ci-dessous |

4. **Les deux choses qu'on ne reprend pas**, avec leur motif : la colonne **« Note /10 »** est un jugement sans grille sous-jacente, et l'anti-pattern n° 1 du hub interdit une décision qui ne s'adosse pas à une grille — elle reste un tri de confort et ne décide rien. L'**exemple d'offre** du tableur (« -50 % + 1 acheté 1 offert ») ne passe pas le gate HALAL tel quel : un prix barré exige un prix de référence réellement pratiqué avant, ce qui se planifie dans la structure de prix et ne s'invente pas le jour de la promotion.
5. **Le lien vers le hub** : `[[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]]`, et vers la grille en wikilink (même lobe). Le fichier `.xlsx` se cite en **chemin inline**, un binaire ne se wikilinke pas.

- [ ] **Step 3 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10 && ls "04_CERVEAU_NICHE_ET_SOURCING/" | grep -i "xlsx\|Tableur"
```
Attendu : code 0 · 0 violation · **360 fichiers** (le `.md` créé ; le `.xlsx` n'est pas compté par l'audit) · les deux fichiers présents dans le cerveau 04.

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx" "04_CERVEAU_NICHE_ET_SOURCING/Tableur de recherche produit.md"
git add -u
git commit -m "File the product research spreadsheet in the brain that uses it"
```

---

### Task 5 : Intake — constituer le vivier et en tirer cinq candidates

Première tâche de recherche. Elle ne rend aucun verdict : elle produit une shortlist argumentée.

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx` (onglets « Recherche Produit » et « Top 5 à lancer »)

**Interfaces:**
- Consomme : les seuils des tâches 1, 2 et 3.
- Produit : cinq noms de niches, chacun avec son mot-clé principal pressenti — c'est l'entrée de la tâche 6.

- [ ] **Step 1 : Constituer un vivier de 20 à 30 niches candidates**

Sources, toutes gratuites et sans login, dans cet ordre de coût croissant :
1. L'instrument de découverte du cerveau : `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md` § 4, branchement « en amont de l'étage 0 ». Bibliothèque publicitaire Meta, lecture des courbes du § 2.
2. Google Trends France, pour écarter d'emblée ce qui décroît.
3. Le corpus déjà transcrit dans `raw/transcripts/`, module recherche de niche.

Le grain attendu est celui des exemples de Raji : **sac-cabine**, **porte-bébé** — une catégorie de produit, ni un produit unique, ni un univers entier.

Écarter à ce stade, sans les instruire, ce que le tableur nomme dans ses pièges : niches bébé/santé sans expertise, produits lourds ou volumineux, et les marchés FR notoirement saturés en dropshipping.

- [ ] **Step 2 : Passer chaque candidate à l'anti-doublon**

Pour chacune, vérifier qu'elle n'est ni active ni écartée : lire `🗂️ DASHBOARD.md` et lister `Niches/`. C'est l'étage 0, et il ne se contourne pas — y compris pour un candidat repéré dans la bibliothèque publicitaire.

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && ls Niches/ && grep -n "abandonnée\|raison_abandon" -r Niches/ 2>/dev/null | head
```

- [ ] **Step 3 : Passer chaque candidate au gate HALAL amont**

`00_CERVEAU_MERE/04_Conformité HALAL.md`, étage 1 de l'entonnoir. Sept conditions, et une seule qui manque tue l'idée avant toute recherche de volume. La condition qui écarte le plus vite en pratique : **le produit doit pouvoir être montré sans visage d'homme visible et sans aucune femme à l'image**. Une niche dont la démonstration visuelle exige un corps humain en gros plan meurt ici.

- [ ] **Step 4 : Remplir l'onglet « Recherche Produit » du tableur**

Une ligne par candidate survivante. Colonnes à remplir maintenant, celles qui ne demandent aucune autorisation d'outil : `NOM PRODUIT`, `NICHE`, `MOT-CLÉ ADS` (le mot-clé principal pressenti), `SAISONNALITÉ`, `COMMENTAIRE`.

Laisser vides et **ne pas estimer de tête** : `VOLUME SEMRUSH` (attend ubersuggest), `P. ACHAT`, `P. VENTE`, `CONCURRENCE ADS`. La contrainte globale « aucun chiffre inventé » s'applique en priorité ici, parce qu'un tableur invite à remplir ses cases.

Mettre `STATUT` à `À évaluer` sur toutes.

- [ ] **Step 5 : Choisir les cinq, et écrire pourquoi**

Retenir cinq candidates et remplir l'onglet « Top 5 à lancer », colonnes `RANG`, `NOM PRODUIT`, `POURQUOI CE PRODUIT ?`.

Le critère de sélection à ce stade n'est **pas** le volume, qui n'est pas mesurable : c'est la probabilité de tenir les deux seuils qu'on peut vérifier gratuitement — **marge nette 100 €** (donc un prix de vente qui supporte 100 € nets après tous les frais) et **15 références sourçables**. Une niche à panier de 40 € ne peut structurellement pas rendre 100 € nets : elle sort ici, sans relevé.

- [ ] **Step 6 : Remonter la shortlist à Raji avant d'aller plus loin**

Présenter les cinq avec, pour chacune, une ligne : la niche, le mot-clé principal pressenti, le panier attendu, et le motif de sélection. **Attendre son accord** avant la tâche 6 — instruire cinq niches coûte plusieurs heures et le choix des cinq lui appartient.

---

### Task 6 : Instruire les cinq — relevé, catalogue, épreuve

**Files:**
- Create: `Niches/<niche>/_index.md` ×5
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx`
- Modify: `🗂️ DASHBOARD.md`

**Interfaces:**
- Consomme : les cinq candidates validées par Raji (tâche 5), les seuils des tâches 1-3.
- Produit : cinq verdicts 3c, chacun parmi `GO économique` / `Pari` / `Stop` / `en attente du seuil`.

- [ ] **Step 1 : Relevé de prix 3b.0 sur chaque candidate**

Méthode : `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 4, bloc « Sur G8 ». Dix à quinze offres, médiane et quartiles, date et requête exacte. **Sous dix offres, le relevé se déclare non concluant** et ne se complète pas au jugé.

Outil : Playwright, page de résultats Google et onglet Shopping. Aucun login.

Opposer la médiane au plancher de panier de 100 €. Sous le plancher : stop sans notation, ligne au registre des écartées.

- [ ] **Step 2 : Compter les références chez le fournisseur**

Méthode : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md` § A2 bis (écrit à la tâche 3). Places de sourcing déjà documentées par le vault — `wiki/entities/1688`, `wiki/entities/AliExpress`, `wiki/entities/Alibaba`, cités en chemin inline.

Relever pour chaque candidate : le nombre de références, le fournisseur, le palier de commande, la date. Sous 15 références : stop.

- [ ] **Step 3 : Épreuve économique 3c sur les survivantes**

Méthode : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` § 2 à § 5.

Le coefficient de passage **reste non arbitré** : le poser à la main pour chaque candidate, avec ses postes détaillés, et **conserver le prix catalogue brut à côté du coût passé** — c'est la condition écrite au § 4 pour que les verdicts se rejouent le jour où Raji tranche.

Le CPC est manquant tant qu'ubersuggest n'est pas autorisé : calculer la contribution prévisionnelle, laisser le CAC en attente, et **ne pas inventer de CPC**. Une candidate dont seule la contribution est calculable reste au statut `volume en attente`.

- [ ] **Step 4 : Créer une record card par candidate**

Copier `04_CERVEAU_NICHE_ET_SOURCING/Niche — index (template).md` vers `Niches/<niche>/_index.md`, une par candidate — y compris les écartées, avec leur `raison_abandon`. C'est le frontmatter qui alimente `Niches/Niches.base` et donc le DASHBOARD ; il ne se recopie pas à la main dans une table markdown.

- [ ] **Step 5 : Reporter les verdicts dans le tableur**

Colonne `STATUT` de l'onglet « Recherche Produit » : `Validé` / `Rejeté` selon le verdict 3c. L'onglet Dashboard du tableur se recalcule seul.

- [ ] **Step 6 : Mettre à jour le DASHBOARD et remonter à Raji**

`🗂️ DASHBOARD.md` § Prochaine action : elle devient la construction de la niche retenue, ou — si les cinq échouent — la remontée décrite au § 6 de la spec. Ajouter une ligne datée au § Log usine.

Remonter à Raji : les cinq verdicts, celle qu'on construit d'abord, et ce qui manque encore (volume si ubersuggest n'a toujours pas été autorisé).

- [ ] **Step 7 : Vérifier et commit**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 _Scripts/check_frontiere.py && python3 _Scripts/graph_audit.py | head -10 && ls Niches/
```
Attendu : code 0 · 0 violation · cinq dossiers dans `Niches/`.

```bash
git add Niches/ "04_CERVEAU_NICHE_ET_SOURCING/Template Recherche Produit (ECOM BOSS).xlsx" "🗂️ DASHBOARD.md"
git commit -m "Qualify five niches through the funnel down to the forecast"
```

---

## Ce que ce plan ne fait pas

- La construction du store — marque, persona, offre, design, copy, build. Elle commence après, sur la seule niche retenue.
- La recalibration des autres valeurs de passage : 40 % de contribution, 1,5 % de conversion, les bornes 0,5-2 %, le coefficient de passage. Elles attendent une niche réelle.
- L'autorisation d'ubersuggest, qui n'appartient qu'à Raji.
- Les cerveaux 02, 03 et 05.
