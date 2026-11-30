# Cortex : Claude Code (Mac) en push (plan)

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:**
- le message part au Mac par push, chiffré ;
- le Mac publie lui-même le texte vers la page, chiffré ;
- les accords des sessions chaudes passent en stdio ;
- la session chaude s'initialise au préchauffage ;
- l'app Mac connecte le compte Claude de la personne.

Chaque changement est mesuré avant et après.

**Architecture :**
- **Chiffrement.** Clés dérivées sur le serveur, HMAC de `CORTEX_SECRET_REVEIL`, versionnées `v1`. AES-GCM en Web Crypto, des trois côtés : serveur (Node 22), relais (Node 22), navigateur. Le format est donc identique partout.
- **Transport.** Supabase Realtime en sujets publics secrets ; ces canaux ne voient passer que du chiffré.
- **Secours.** Le battement et le POST `/api/relais/flux` restent les replis.

**Tech Stack:** Next.js 16, vitest, relais Node 22 sans dépendance (`scripts/cortex-etat.mjs`), Tauri 2 (Rust) pour l'app Mac.

**Spec:** `docs/superpowers/specs/2026-11-30-cortex-claude-code-push-design.md`, avec ses « Décisions après la relecture du constructeur » et la section « Connecter mon compte Claude ».

## Global Constraints

- **Cadre Anthropic.**
  - Seul le binaire `claude` non modifié tourne, avec le login de la personne.
  - Cortex ne lit, ne stocke et ne relaie aucun jeton Claude.
  - Aucune imitation de Claude Code.
- **Sécurité.**
  - La clé de service ne quitte jamais le serveur.
  - Aucun texte de conversation ne passe en clair sur un canal public.
  - Aucune action de Claude avant la confirmation de la prise.
- **Relais.**
  - Sans dépendance : Web Crypto via `globalThis.crypto.subtle`.
  - Tests en HOME temporaire, avec `WebSocketImpl` toujours injecté.
- **Format chiffré.** `{ v: 1, iv, data }` en base64url, AES-GCM 256, IV de 12 octets, `data` = chiffré et tag. L'AAD est le sujet.
- **Libellés de dérivation** (jamais le même pour une clé et un sujet) :
  - `v1:appareil:<id>` donne `Kapp` ;
  - `v1:fil:<id>` donne `Kfil` ;
  - `v1:sujet-fil:<id>` donne le sujet `flux:<32 hex>`.
- **Critères.** Premier mot d'un message de suite : 2 s ou moins en médiane. Premier mot d'un premier message : 4 s ou moins.
- **Worktree.** `~/Dev/cortex-chantiers/push`, branche `push`, depuis `origin/main` (19f7c89 ou plus récent).
- **Livraison.**
  - `npx next build` avant tout push ;
  - commits en anglais ;
  - push, déploiement et nouveau DMG sur GO de Raji ;
  - avant de retirer un worktree, `pgrep -fl <chemin>` doit être vide.

## Review Focus

- **Le même id arrive par push et par battement :** la tâche tourne une seule fois.
- **Push reçu pendant une tâche, une pause ou un Quitter :** rien ne démarre, le battement suivant s'en charge.
- **Prise refusée** (tâche prise ailleurs, Mac occupé, tâche plus ancienne en attente) : aucun tour écrit à Claude, aucun texte publié.
- **Message forgé ou indéchiffrable sur un sujet :** ignoré, jamais affiché ni exécuté.
- **Realtime coupé :**
  - le relais revient au battement de 20 s et au POST du flux ;
  - la page revient au SSE ;
  - aucun message n'est perdu.

---

### Task 0 : mesure de base (avant tout changement)

**Files:** Modify `scripts/premier-mot.mjs`, `scripts/premier-mot.test.mjs`.

- [ ] **Tests rouges :**
  - « ne compte que les conversations (`chantier` nul), pas les maquettes ni les chantiers » ;
  - « rend aussi le délai de prise (`pris_le - cree_le`) en médiane ».
- [ ] **Implémentation :**
  - filtre `chantier=is.null` dans la requête ;
  - colonne `pris_le` lue ;
  - `resumer` rend `{ premier, suite, prise }`.
- [ ] **Ligne de base.** Lancer `bash scripts/premier-mot.sh --jours 3` depuis `~/Documents/ecom-cockpit` (son `.env.local`) et noter les chiffres dans le registre.
- [ ] **Commit** `chore(mesure): first-word metric counts conversations only and reports claim delay`.

### Task 1 : capture réelle du protocole stdio

**Files:** Create `scripts/fixtures/flux-stdio-accord.jsonl`, `scripts/fixtures/flux-stdio-init.jsonl`.

- [ ] **Capture.** Script jetable dans le scratchpad (non commité), HOME et dossier temporaires.
  - Lancer le vrai `claude` 2.1.308 avec `-p --input-format stream-json --output-format stream-json --verbose --permission-prompt-tool stdio`.
  - Envoyer `{"type":"control_request","request_id":"init-1","request":{"subtype":"initialize"}}`, puis un message qui demande d'écrire un fichier dans le dossier temporaire.
  - Relever :
    - la `control_response` d'initialize ;
    - le `control_request` `can_use_tool` exact (champs `tool_name`, `input`, `tool_use_id`, `request_id`) ;
    - la `control_response` attendue (allow et deny).
- [ ] **Fixtures.** Les deux fichiers avec les lignes nécessaires, caviardées : aucun e-mail, aucun id de compte, aucun chemin personnel.
- [ ] **Commit** `test(relais): real stdio permission and initialize wire format`.

### Task 2 : accords des sessions chaudes en stdio

**Files:** Modify `scripts/cortex-etat.mjs`, `scripts/cortex-relais.test.mjs`, `scripts/cortex-etat.test.mjs`.

**Interfaces:**
- Consumes : Task 1 fixtures.
- Produces :
  - `argumentsSessionChaude` met `--permission-prompt-tool stdio` et un `mcpRelais` sans `cortex_accord` ;
  - `export async function deciderAccord({ requete, tache, appeler, dormir, contexte })` donne `{ behavior: "allow", updatedInput } | { behavior: "deny", message }`. C'est la logique d'`accordMcp` extraite, partagée par les deux chemins.

- [ ] **Tests rouges :**
  - « session chaude : un `can_use_tool` reçoit sa `control_response` allow, classé comme accord-mcp le classait » ;
  - « refusé par le classement : deny avec le motif » ;
  - « carte Accord : même POST `/api/relais/accord` avec l'id de la tâche du tour, réponse après la décision » ;
  - « deux `can_use_tool` en même temps : traités en parallèle » ;
  - « `control_cancel_request` : la relecture s'arrête » ;
  - « tâche froide : garde accord-mcp » ;
  - « `verifierInit` d'une session chaude n'exige plus `cortex_accord` ».
- [ ] **Implémentation :**
  - le faux `lancerChaud` répond aux `control_request` ;
  - la boucle de `tourner` envoie chaque `can_use_tool` à `deciderAccord`, sans l'attendre, puis écrit la `control_response` sur l'entrée.
- [ ] **Commit** `feat(relais): hot-session permissions over stdio, cold tasks keep accord-mcp`.

### Task 3 : initialize au préchauffage

**Files:** Modify `scripts/cortex-etat.mjs`, `scripts/cortex-relais.test.mjs`.

- [ ] **Tests rouges :**
  - « `allumerChaude` envoie `initialize` et `ch.pret` se résout sur sa `control_response` » ;
  - « sans réponse en 10 s : `ch.pret` se résout quand même et le tour part (pas de blocage) » ;
  - « un tour attend `ch.pret` ; un seul lecteur de `ch.lignes` » ;
  - « la réponse d'initialize n'est jamais journalisée ».
- [ ] **Implémentation.** `MCP_CONNECTION_NONBLOCKING` ajouté derrière une constante `MCP_NON_BLOQUANT`. Elle n'est gardée à vrai que si la Task 8 montre un gain.
- [ ] **Commit** `feat(relais): warm sessions initialize at prewarm`.

### Task 4 : chiffrement partagé

**Files:**
- Create : `src/lib/relais/chiffre.ts`, `src/lib/relais/chiffre.test.ts`.
- Modify : `scripts/cortex-etat.mjs` (helpers `importerCle`, `chiffrer`, `dechiffrer`).

**Interfaces:**
- Produces, côté serveur :
  - `cleAppareil(id): string | null` ;
  - `cleFil(fil): string | null` ;
  - `sujetFlux(fil): string | null` (null sans secret) ;
  - `chiffrer(cleB64, objet, aad): Promise<{ v: 1; iv: string; data: string }>` ;
  - `dechiffrer(cleB64, message, aad): Promise<unknown | null>`.
- Le relais exporte les mêmes `chiffrer` et `dechiffrer`.

- [ ] **Tests rouges :**
  - « clés stables, distinctes par appareil et par fil, jamais égales au sujet » ;
  - « aller-retour serveur vers relais et relais vers serveur (le test importe le `.mjs`) » ;
  - « mauvaise clé, mauvais AAD ou message modifié : null » ;
  - « sans secret : null partout ».
- [ ] **Commit** `feat(relais): shared AES-GCM envelope and derived keys`.

### Task 5 : le message poussé au Mac

**Files:**
- Create : `src/app/api/relais/prendre/route.ts`.
- Modify :
  - `src/lib/relais/taches.ts` (`prendreTache`, battement `realtime.cle_appareil`, push dans `reveiller`) ;
  - `src/lib/relais/reveil.ts` (`pousserTache`) ;
  - `scripts/cortex-etat.mjs` (`ecouterReveil` avec `cleAppareil` et `surTache`, boucle) ;
  - `src/lib/hosted-access.test.ts` ;
  - les tests serveur et relais.

**Interfaces:**
- Produces :
  - `prendreTache(appareil, id): Promise<{ statut: 200; tache: TacheAPrendre; ecritures: Ecriture[] } | { statut: 409; raison: string }>`, idempotent pour l'appareil qui l'a déjà prise ;
  - la `TacheAPrendre` poussée porte en plus `flux: { sujet, cle }`.

- [ ] **Tests rouges, serveur :**
  - « prendre : 200 avec les écritures à appliquer ; deuxième appel du même appareil : même réponse » ;
  - « 409 si prise par un autre appareil, si l'appareil a une tâche vivante, si une tâche plus ancienne attend, si l'état n'est pas `en_attente` » ;
  - « `reveiller` pousse la tâche chiffrée avec `Kapp` sur le sujet de l'appareil, en plus du réveil » ;
  - « le battement donne `realtime.cle_appareil` ».
- [ ] **Tests rouges, relais :**
  - « un push déchiffré allume la session et lance `/api/relais/prendre` en parallèle ; le tour n'est écrit qu'après le 200 ; les écritures sont appliquées avant » ;
  - « 409 : aucun tour, aucun flux » ;
  - « même id par battement ensuite : ignoré » ;
  - « pendant une tâche, en pause ou au Quitter : le push est ignoré » ;
  - « message indéchiffrable : ignoré » ;
  - « la clé change à sujet égal : l'écoute est recréée » ;
  - « pendant la prise, le battement envoie `en_cours` = id (aucune orpheline) ».
- [ ] **Commit** `feat(relais): tasks pushed to the Mac, claimed in parallel with session start`.

### Task 6 : le texte direct du Mac vers la page

**Files:**
- Create : `src/app/api/assistant/flux/cle/route.ts`, `src/lib/assistant/fluxDirect.ts` (abonnement Phoenix navigateur et déchiffrement).
- Modify :
  - `scripts/cortex-etat.mjs` (`ecoute.publier`, `envoyerFlux`) ;
  - `src/app/(app)/assistant/ReponseClaudeCode.tsx` (`useFluxTexte`) ;
  - les tests.

**Interfaces:**
- Produces :
  - `GET /api/assistant/flux/cle?fil=` donne `{ sujet, cle, url, publishable }` après vérification de session et de propriété du fil ; 404 sinon ;
  - `abonnerFluxDirect({ url, publishable, sujet, cle, surMorceau, WebSocketImpl })` donne `{ fermer() }`.

- [ ] **Tests rouges :**
  - « relais : canal sain, les morceaux partent chiffrés sur `flux:` après `phx_join`, par lots de 80 ms environ, et plus en POST » ;
  - « relais : canal coupé, POST `/api/relais/flux` comme avant » ;
  - « relais : rien n'est publié avant la prise » ;
  - « route clé : fil d'un autre compte, 404 ; sans session, 401 » ;
  - « page : un morceau déchiffré est fusionné comme avant (`queueProvisoire`) ; un morceau indéchiffrable est ignoré ; pas de WebSocket en 3 s : le SSE actuel prend le relais ».
- [ ] **Commit** `feat(flux): the Mac streams encrypted text straight to the page`.

### Task 7 : Connecter mon compte Claude (app Mac)

**Files:**
- Modify :
  - `desktop/src-tauri/src/lib.rs` et `menu.rs` (ligne d'état du compte et action) ;
  - `scripts/cortex-etat.mjs` (pour les tâches : erreur « Not logged in » traduite).
- Create : `desktop/src-tauri/src/compte.rs`.

**Interfaces:**
- Produces :
  - `compte::statut(claude: &Path) -> Statut { Absent | NonConnecte | Connecte { email } }`, lu par `claude auth status` (JSON `loggedIn`, `email`) ;
  - `compte::connecter(claude: &Path)` lance `claude auth login --claudeai`, détaché.

- [ ] **Tests rouges (cargo) :**
  - « JSON connecté : Connecte avec l'e-mail » ;
  - « `loggedIn` faux : NonConnecte » ;
  - « binaire absent : Absent » ;
  - « libellés de menu : "Compte Claude : <email>", "Connecter mon compte Claude", "Installer Claude Code" ».
- [ ] **Test rouge (relais) :** « une fin "Not logged in" devient : Connecte ton compte Claude dans l'app Cortex (barre de menus) ».
- [ ] **Implémentation :**
  - le menu relit le statut à l'ouverture et toutes les 60 s ;
  - l'e-mail n'est affiché que dans le menu du Mac, jamais envoyé à Cortex.
- [ ] **Commit** `feat(desktop): connect your Claude account from the menu bar`.

### Task 8 : mesure après, vérification, mise en ligne

- [ ] `npx vitest run && npx tsc --noEmit && npx next build`, `cargo test`.
- [ ] Relecture finale neuve (Sonnet) sur la Review Focus. Corrections : test rouge d'abord.
- [ ] **GO de Raji**, puis :
  - push et déploiement ;
  - le relais se met à jour seul ;
  - nouveau DMG (`desktop`), envoyé par `scripts/televerser-app.sh`.
- [ ] **Mesure après.** `premier-mot` sur les conversations du jour, comparée à la ligne de base. `MCP_NON_BLOQUANT` n'est gardé que s'il fait gagner.
