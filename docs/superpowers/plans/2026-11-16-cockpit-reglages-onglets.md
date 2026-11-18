# Cockpit V3 : Réglages en onglets, Mon compte, Équipe. Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Réglages en trois onglets marque-page (API, MCP, Skills) et deux nouvelles pages (Mon compte, Équipe) reliées au menu compte, sur le canvas V3.

**Architecture:** Artboards `.dc.html` du canvas Claude Design. Onglets en état interne de `Reglages.dc.html`. Deux artboards neufs déclarés dans `project/canvas.json`. Une seule publication à la fin.

**Tech Stack:** format `.dc.html` (`<x-dc>`, `<sc-if>`, `<sc-for>`, `class Component extends DCLogic`), CSS inline + `<helmet><style>`, polices Geist / Instrument Sans.

**Spec:** `docs/superpowers/specs/2026-11-16-cockpit-reglages-onglets-design.md`

## Global Constraints

- Dossier de travail : `scratchpad/artifact-files/1cd0c881-cf50-4902-9492-00aa798c8030/project/`.
- Style de la maquette : vert `#9cfd00 → #00f537` texte noir pour le principal, neutres `#fbfbfb #f6f6f6 #edeff3 #0f0f10`, étiquettes `.tag t-ok / t-n / t-w / t-r` déjà définies dans Réglages.
- Onglets : fond inactif `#f6f6f6`, bordures `#edeff3` en haut et sur les côtés, coins hauts 10 px, écart 2 px, ligne de base 1 px ; actif fond `#ffffff`, `z-index` au-dessus de la ligne.
- Zéro tiret cadratin, zéro faux membre, zéro e-mail ou secret réel, chiffres inconnus en `[placeholder]`.
- Boutons réels (`<button>`, `<a href>`), `aria-label` sur les boutons icône, `role="tab"`/`aria-selected` sur les onglets, `role="switch"`/`aria-checked` sur les interrupteurs.

## Review Focus

- Clic sur un onglet : seul son panneau s'affiche, `aria-selected` suit.
- Interrupteur d'un plugin coupé : ses skills s'affichent coupés, le compteur d'actifs baisse.
- Filtre Skills sans résultat : un message « Aucun skill ne correspond », pas une liste vide muette.
- Lien GitHub ajouté : la ligne apparaît en tête avec l'état « À installer », le champ se vide.
- Largeur 390 px : onglets défilent en ligne sans casser, tableaux de rôles dans une boîte qui défile.

---

### Task 0: Harnais de contrôle des artboards

**Files:**
- Create: `scratchpad/check_dc.js`

**Interfaces:**
- Produces: `node check_dc.js <fichier.dc.html> [scénario.js]` : imprime `balance OK` si `<sc-if>`, `<sc-for>`, `<div>` ouvrants = fermants, `holes OK` si chaque `{{nom}}` de premier niveau hors boucle existe dans `renderVals()`, puis exécute le scénario (fonction recevant `c`, le composant, et `v`, `c.renderVals`) et sort en code 1 au premier `assert` raté.

- [ ] **Step 1:** Écrire le harnais (stub `DCLogic` avec `setState` qui fusionne `this.state`).
- [ ] **Step 2:** Le lancer sur `Assistant.dc.html` déjà publié. Attendu : `balance OK`, `holes OK`.

### Task 1: Réglages, onglets et onglet API

**Files:**
- Modify: `project/Reglages.dc.html`

**Interfaces:**
- Produces: état `onglet` ∈ `'api' | 'mcp' | 'skills'`, défaut `'api'` ; valeurs `ongApi`, `ongMcp`, `ongSkills` (booléens d'affichage), `onglets` (liste `{id, nom, compte, sel, cls, pick}`).

- [ ] **Step 1: Scénario** `scen_onglets.js` : `v().ongApi === true` ; après `v().onglets[1].pick()`, `v().ongMcp === true && v().ongApi === false` et `v().onglets[1].sel === 'true'`.
- [ ] **Step 2:** Lancer, attendu FAIL (`onglets` absent).
- [ ] **Step 3:** Barre d'onglets sous le titre ; onglet API = carte Connexions actuelle, la ligne Claude remplacée par « Claude, abonnement Max » avec deux jauges `5 h` et `Semaine` en `[ %]` ; carte Plafonds conservée ; carte Équipe retirée.
- [ ] **Step 4:** Lancer, attendu PASS + `balance OK` + `holes OK`.

### Task 2: Onglet MCP

**Files:**
- Modify: `project/Reglages.dc.html`

**Interfaces:**
- Produces: `mcps` (liste `{nom, type, portee, etat, tag, on, aria, basculer}`), `ajoutMcp`, `taperMcp`, `ajouterMcp`.
- Données (état réel 16/11) : branchés `claude-in-chrome` (extension), `easel` (plugin) ; en échec `21st` (http, local), `ubersuggest` (http, local), `voicestudio` (http, perso), `playwright` (stdio), `shadcn` (stdio), `reactbits` (stdio), `claude-artifacts` (http), `nanobanana` (plugin claude-blog), `flora` (plugin flora-mcp-skills), `claude-vscode` (IDE, branché).

- [ ] **Step 1: Scénario** `scen_mcp.js` : `v().mcps.length === 12` ; `v().mcps[0].basculer()` inverse `on` ; `taperMcp({target:{value:'https://github.com/x/y'}})` puis `ajouterMcp()` : `v().mcps.length === 13`, `v().mcps[0].etat === 'À installer'`, `v().ajoutMcp === ''`.
- [ ] **Step 2:** FAIL attendu. **Step 3:** Implémenter. **Step 4:** PASS + contrôles.

### Task 3: Onglet Skills

**Files:**
- Modify: `project/Reglages.dc.html`

**Interfaces:**
- Produces: `groupes` (liste `{nom, source, compte, actifs, ouvert, on, basculer, deplier, skills:[{nom, detail, on, basculer}]}`), `filtre`, `taperFiltre`, `source`, `sources`, `vide`, `ajoutSkill`, `taperSkill`, `ajouterSkill`, `totalSkills`.
- Groupes (comptes réels du 16/11, extraits du listing de session) : Projet (`concept-extract`, `ingest-video`, `distilly`…), superpowers, marketing-skills, claude-seo, claude-ads, claude-blog, shopify-plugin, obsidian, impeccable, hyperframes, flora-mcp-skills, caveman, ponytail.

- [ ] **Step 1: Scénario** `scen_skills.js` : couper le groupe superpowers met tous ses `skills[i].on` à faux et `actifs === 0` ; `taperFiltre({target:{value:'zzz'}})` donne `v().vide === true` ; filtre `'seo'` ne garde que les groupes qui contiennent `seo` ; ajouter un lien donne un groupe « À installer » en tête.
- [ ] **Step 2:** FAIL attendu. **Step 3:** Implémenter. **Step 4:** PASS + contrôles.

### Task 4: Page Mon compte

**Files:**
- Create: `project/Compte.dc.html` (Sidebar `active` = `''`, 1440 × 1100)
- Modify: `project/canvas.json` (entrée `Compte.dc.html`, `x: 11140, y: 0`, titre « Mon compte », `expand: fill`, `is_interactive: true`, ajout à `order`)

- [ ] **Step 1:** Scénario `scen_compte.js` : bascule double facteur (`v().dfa` change) ; déconnexion d'une session retire la ligne.
- [ ] **Step 2-4:** FAIL, implémenter (profil `Raji`, e-mail `[ton e-mail]`, sécurité, sessions `[appareil]`, préférences langue, notifications de validation), PASS.

### Task 5: Page Équipe

**Files:**
- Create: `project/Equipe.dc.html` (1440 × 1100)
- Modify: `project/canvas.json` (entrée `Equipe.dc.html`, `x: 12660, y: 0`, titre « Équipe »)

- [ ] **Step 1:** Scénario `scen_equipe.js` : `v().membres.length === 1` ; inviter `[e-mail]` ajoute une invitation « En attente » ; tableau `roles` = 3 rôles (Propriétaire, Éditeur, Lecteur) × droits (publier sur Shopify, dépenser en pub, valider une action, gérer l'équipe).
- [ ] **Step 2-4:** FAIL, implémenter, PASS.

### Task 6: Menu compte

**Files:**
- Modify: `project/Sidebar.dc.html` (liens `Mon compte` → `Compte.dc.html`, `Équipe` → `Equipe.dc.html`)

- [ ] **Step 1:** `grep -c 'href="Compte.dc.html"'` et `Equipe.dc.html` = 1 chacun ; harnais `balance OK`.

### Task 7: Publication

- [ ] **Step 1:** Relire `project/canvas.json` en ligne juste avant (règle `design_index_read_first`), y reporter les deux entrées.
- [ ] **Step 2:** Une publication : `url` du canvas, `root` = dossier de travail, `file_path` = Reglages, `files` = Compte, Equipe, Sidebar, canvas.json.
- [ ] **Step 3:** Attendu : « Updated the Artifact ». Refus : relire le fichier nommé, refaire, au troisième refus prévenir Raji.
