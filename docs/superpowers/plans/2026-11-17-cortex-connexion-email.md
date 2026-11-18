# Cortex, connexion e-mail et mot de passe Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** remplacer le mot de passe unique partagé de Cortex en ligne par des comptes Supabase Auth (e-mail + mot de passe), avec inscription sur code d'invitation et mot de passe oublié, rendus comme la planche Connexion de la maquette.

**Architecture:** une couche `src/lib/auth/` crée les clients Supabase côté serveur (`@supabase/ssr`) et expose `utilisateurCortex()` (utilisateur valide ET marqué `app_metadata.cortex === true`). Le proxy et la garde du vault s'appuient dessus à la place du cookie HMAC. Chaque formulaire poste vers une route POST sous `/connexion/…` (fonctionne sans JavaScript). Les tests tournent contre un faux Supabase local (sous-ensemble de l'API Auth), jamais contre le vrai projet.

**Tech Stack:** Next.js 16.4 App Router (proxy, route handlers), `@supabase/ssr`, `@supabase/supabase-js`, Vitest 5, Playwright 1.65.

**Spec:** `docs/superpowers/specs/2026-11-17-cortex-connexion-email-design.md` (lire en entier, sections « Le design », « Bascule », « Réponses après la relecture »).

## Global Constraints

- Dépôt `~/Documents/ecom-cockpit`, worktree `~/Documents/ecom-cockpit-auth`, branche `auth-email` depuis `main` (`f7b282c`). Le `next dev` de Raji tourne sur `main` en 3210 : ne pas y toucher ; ports de test dédiés (3211 e2e, 3212 hébergé, 3230+ pour le faux Supabase).
- Mode hébergé = `modeHeberge()` actuel (inchangé). Hors mode hébergé : aucun verrou, comme aujourd'hui.
- Accès au vault en ligne = session Supabase valide (vérifiée par `getUser()`, pas par décodage local) ET `app_metadata.cortex === true`.
- Code d'invitation : variable `CORTEX_CODE_INVITATION` ; inscription fermée si absente ou longueur < 20 ; comparaison en temps constant (empreintes SHA-256 comparées octet à octet, comme l'ancien `motDePasseValide`).
- Inscription : création par l'API admin (`SUPABASE_SECRET_KEY`), `email_confirm: true`, `app_metadata: { cortex: true }`, `user_metadata: { prenom }`, puis connexion de la session.
- Messages qui ne révèlent rien : connexion ratée « E-mail ou mot de passe incorrect. » ; mot de passe oublié, toujours « Si un compte existe pour cette adresse, un lien vient de partir. » ; code d'invitation faux « Code d'invitation invalide. ».
- Réinitialisation par code PKCE : lien Supabase par défaut → `/connexion/nouveau-mot-de-passe?code=…`, `exchangeCodeForSession` côté serveur puis formulaire du nouveau mot de passe (voir l'amendement).
- Redirections après succès : `cheminInterne(suite)` existant (inchangé).
- `Cache-Control: private, no-store` et `frame-ancestors 'none'` sur toute réponse du proxy en mode hébergé ; `form-action 'self'` sur les pages du parcours de connexion.
- Retirés : `CORTEX_ACCESS_PASSWORD`, `motDePasseValide`, `creerSessionCortex`, `accesCortex`, `SESSION_CORTEX`, `DUREE_SESSION`, `ATTRIBUTS_SESSION` et le cookie `__Host-cortex-session`. Gardés : `modeHeberge`, `cheminInterne`.
- Rendu : planche `design/maquette-v3/Connexion.dc.html` à l'identique (bureau et mobile v21) sans le bouton Google ni le séparateur « ou avec ton e-mail » ; bibliothèque `src/components/ui/` ; pas de faux contrôle.
- Zéro tiret cadratin ; identifiants et textes en français.

### Routes du parcours (toutes libres sans session en mode hébergé, sauf mention)

| Route | Méthode | Rôle |
|---|---|---|
| `/connexion` | GET | page : onglet `?mode=connexion` (défaut) ou `?mode=inscription` ; erreurs par `?erreur=` |
| `/connexion/session` | POST | e-mail + mot de passe → `signInWithPassword` |
| `/connexion/inscription` | POST | prénom, e-mail, mot de passe, code → création admin + connexion |
| `/connexion/oubli` | GET | page « Mot de passe oublié » |
| `/connexion/oubli/envoi` | POST | `resetPasswordForEmail` (redirectTo = `URL` Netlify ou origine) |
| `/connexion/nouveau-mot-de-passe` | GET | `exchangeCodeForSession(code)` puis redirection vers la saisie |
| `/connexion/nouveau-mot-de-passe/saisie` | GET, POST | formulaire ; POST : `updateUser({ password })` (session exigée) |
| `/connexion/deconnexion` | POST | `signOut` + cookies effacés |

## Review Focus

- Un utilisateur Supabase sans `app_metadata.cortex` (autre application du même projet) ne lit rien : test proxy et garde du vault (tâche 2).
- Code d'invitation de 19 caractères dans la variable : inscription fermée même avec ce code exact (tâche 3).
- Lien de réinitialisation déjà utilisé ou expiré : message clair et retour vers « Mot de passe oublié », pas d'erreur brute (tâche 3).
- Session expirée côté Supabase pendant la navigation : le proxy rafraîchit la session ; jeton de rafraîchissement invalide → retour à `/connexion?suite=…` (tâche 2).
- Double envoi du formulaire d'inscription avec un e-mail déjà inscrit : message « Un compte existe déjà pour cette adresse. », aucune création (tâche 3).

---

### Task 1: Faux Supabase local et dépendances

**Files:** Create `e2e/faux-supabase.mjs`, `src/lib/auth/faux-supabase.test.ts` ; Modify `package.json`.

**Interfaces:**
- Produces: `demarrerFauxSupabase(port: number): Promise<{ url: string; arreter(): Promise<void>; utilisateurs(): Utilisateur[]; dernierLien(): string | null }>` (ESM, importable par Vitest et par `e2e/demarrer.mjs`). Sous-ensemble de l'API Auth : `POST /auth/v1/token?grant_type=password|refresh_token`, `GET /auth/v1/user`, `PUT /auth/v1/user`, `POST /auth/v1/logout`, `POST /auth/v1/recover` (enregistre `dernierLien()` au format `/connexion/nouveau-mot-de-passe?token_hash=…&type=recovery`), `POST /auth/v1/verify` (type recovery, token_hash), `POST /auth/v1/admin/users` (clé secrète exigée en `apikey`/`Authorization`), réponses au format GoTrue que `@supabase/supabase-js` attend (vérifier dans `node_modules/@supabase/auth-js`).

- [ ] **Step 1:** worktree (`git -C ~/Documents/ecom-cockpit worktree add ~/Documents/ecom-cockpit-auth -b auth-email main`, `npm ci`), puis `npm i @supabase/ssr @supabase/supabase-js`.
- [ ] **Step 2: tests qui échouent** (`faux-supabase.test.ts`, avec le vrai client `createClient` pointé sur le faux) : `inscrit par l'admin puis se connecte` (admin.createUser avec app_metadata.cortex → signInWithPassword renvoie une session, getUser renvoie app_metadata.cortex true) ; `mauvais mot de passe refusé` (erreur, pas de session) ; `admin sans clé secrète refusé` (401) ; `réinitialisation par token_hash` (resetPasswordForEmail → dernierLien non nul → verifyOtp({ type: "recovery", token_hash }) donne une session → updateUser({ password }) → connexion avec le nouveau) ; `déconnexion invalide la session` (signOut puis getUser avec l'ancien jeton échoue).
- [ ] **Step 3:** implémenter jusqu'au vert. **Step 4:** commit `test: local fake of the Supabase Auth API`.

### Task 2: Session Supabase dans le proxy et la garde du vault

**Files:** Create `src/lib/auth/supabase.ts`, `src/lib/auth/supabase.test.ts` ; Modify `src/proxy.ts`, `src/lib/vault/storage.ts` (`exigerSession`), `src/lib/hosted-access.ts` (retraits), `src/lib/hosted-access.test.ts`.

**Interfaces:**
- Consumes: `demarrerFauxSupabase` (tâche 1).
- Produces: `clientProxy(request: NextRequest, response: NextResponse): SupabaseClient` (cookies lus sur la requête, écrits sur la réponse) ; `clientServeur(): Promise<SupabaseClient>` (cookies de `next/headers`, pour routes et composants) ; `clientAdmin(): SupabaseClient` (clé secrète, sans session persistée) ; `utilisateurCortex(client: SupabaseClient): Promise<User | null>` (`getUser()` puis exige `app_metadata.cortex === true`).

- [ ] **Step 1: tests qui échouent.** `supabase.test.ts` : `utilisateurCortex refuse un utilisateur sans marque`, `accepte un utilisateur marqué`, `refuse sans session`. `hosted-access.test.ts` (règles du proxy, mode hébergé, faux Supabase) : chaque route du tableau « Routes du parcours » passe sans session avec sa méthode ; `/niches` GET HTML sans session → 303 `/connexion?suite=%2Fniches` ; non HTML → 401 ; utilisateur non marqué → traité comme sans session ; utilisateur marqué → passe avec `private, no-store` et `frame-ancestors 'none'` ; marqué sur GET `/connexion` → 303 vers `cheminInterne(suite)` ; jeton d'accès expiré avec rafraîchissement valide → passe et pose les nouveaux cookies ; rafraîchissement invalide → 303 vers `/connexion`. `storage.test.ts` : la garde refuse sans session ou utilisateur non marqué, accepte un marqué, ne fait rien hors mode hébergé.
- [ ] **Step 2:** FAIL. **Step 3:** implémenter (patron `@supabase/ssr` pour le proxy : créer la réponse, passer le client, `getUser()`, recopier les cookies sur toute réponse renvoyée, y compris les 303) ; retirer les primitives listées dans Global Constraints et `CORTEX_ACCESS_PASSWORD` du code. **Step 4:** PASS, lint, `npx next typegen && npx tsc --noEmit`. **Step 5:** commit `feat: Supabase session in the proxy and vault guard`.

### Task 3: Routes du parcours de connexion

**Files:** Create `src/app/connexion/inscription/route.ts`, `src/app/connexion/oubli/route.ts` (POST), `src/app/connexion/nouveau-mot-de-passe/route.ts` (POST), `src/lib/auth/invitation.ts` + test ; Modify `src/app/connexion/session/route.ts`, `src/app/connexion/deconnexion/route.ts` ; Test `src/lib/auth/parcours.test.ts`.

**Interfaces:**
- Consumes: `clientServeur`, `clientAdmin`, `utilisateurCortex` (tâche 2) ; `cheminInterne`, `modeHeberge`.
- Produces: `codeInvitationValide(saisi: FormDataEntryValue | null): Promise<boolean>` ; erreurs passées à la page par `?erreur=` avec les codes `identifiants`, `invitation`, `existe`, `champs`, `lien` (la page les traduit en messages de Global Constraints).

- [ ] **Step 1: tests qui échouent** (`invitation.test.ts`) : variable de 20 caractères et saisie égale → vrai ; saisie différente → faux ; variable de 19 caractères → faux même saisie égale ; variable absente → faux. (`parcours.test.ts`, handlers appelés avec des `Request` construites, faux Supabase, mode hébergé) : connexion bonne → 303 `suite` + cookies de session ; mauvaise → 303 `/connexion?erreur=identifiants` ; inscription avec bon code → utilisateur créé marqué `cortex`, prénom en métadonnée, 303 `/` avec session ; mauvais code → aucun utilisateur créé, `?mode=inscription&erreur=invitation` ; e-mail déjà inscrit → `erreur=existe`, un seul utilisateur ; oubli → même 303 `/connexion/oubli?envoye=1` pour un e-mail connu et inconnu ; nouveau mot de passe sans session de récupération → 303 `/connexion/oubli?erreur=lien` ; avec session → mot de passe changé, 303 `/` ; déconnexion → session fermée côté faux Supabase, cookies effacés, 303 `/connexion` ; chaque POST cross-site (`sec-fetch-site: cross-site`) → 403 ; hors mode hébergé, chaque POST → 404 sauf déconnexion (303 `/connexion`, rien d'effacé).
- [ ] **Step 2:** FAIL. **Step 3:** implémenter ; GET `/connexion/nouveau-mot-de-passe` (page de la tâche 4) appelle `verifyOtp({ type: "recovery", token_hash })` côté serveur et redirige vers `/connexion/oubli?erreur=lien` si le jeton est invalide ou déjà utilisé. **Step 4:** PASS, lint, tsc. **Step 5:** commit `feat: sign-in, invitation sign-up, password reset and sign-out routes`.

### Task 4: Pages du parcours à la maquette

**Files:** Modify `src/app/connexion/page.tsx`, `src/app/connexion/p-connexion.css` ; Create `src/app/connexion/oubli/page.tsx`, `src/app/connexion/nouveau-mot-de-passe/page.tsx` ; Modify `src/proxy.ts` si une page doit porter `form-action 'self'` ; Test `e2e/ecrans/p-connexion.spec.ts`, `e2e/heberge/verrou.spec.ts`, `e2e/demarrer.mjs`, `playwright.config.ts`.

**Interfaces:** Consumes les routes et codes d'erreur de la tâche 3.

- [ ] **Step 1:** page `/connexion` : planche Connexion, onglets « Se connecter » / « Créer un compte » par `?mode=` (liens, pas d'état client), champs de la planche (connexion : e-mail, mot de passe, lien « Mot de passe oublié » vers `/connexion/oubli` ; inscription : prénom, e-mail, mot de passe, code d'invitation), formulaires POST vers les routes de la tâche 3, champ caché `suite` filtré, erreurs en `role="alert"` reliées aux champs (`aria-describedby`), `autocomplete` (`email`, `current-password` / `new-password`, `given-name`). Pas de bouton Google ni de séparateur. Hors mode hébergé : `<Exemple />` et la ligne existante sur le verrou actif en ligne seulement. Pages `oubli` et `nouveau-mot-de-passe` dans le même cadre (carte du formulaire, panneau gauche identique).
- [ ] **Step 2: e2e.** Le projet `heberge` démarre le faux Supabase (port dédié) et l'app avec `NEXT_PUBLIC_CORTEX_HOSTED=true`, `NEXT_PUBLIC_SUPABASE_URL` et clés du faux, `CORTEX_CODE_INVITATION` de test (20+ caractères), stockage fichier sur le vault de test. `verrou.spec.ts` : `/` → `/connexion` ; inscription sans code valide → message ; inscription avec code → arrive sur l'Accueil ; déconnexion → `/connexion` ; connexion mauvais mot de passe → message ; connexion → Accueil ; tâche cochée persistée ; oubli → message identique pour adresse inconnue ; lien `dernierLien()` → nouveau mot de passe → connexion avec lui ; lien réutilisé → message lien invalide ; logos 200 connecté. `p-connexion.spec.ts` (hors hébergé) : rendu, deux onglets, aucun débordement 390/1440, pas de barre latérale.
- [ ] **Step 3:** captures 1440 et 390 de chaque page et de chaque onglet, comparées à la planche (rendu local de la maquette comme en 12c) ; lint, tsc, `npm test`, `npm run e2e` complet en dernier. **Step 4:** commit `feat: mockup sign-in, sign-up and reset pages`.

### Task 5: Configuration, documentation et pas-à-pas de bascule

**Files:** Modify `.env.example`, `README.md`, `netlify.toml` (commentaire seulement) ; Create `docs/bascule-connexion-email.md`.

- [ ] **Step 1:** `.env.example` : retirer `CORTEX_ACCESS_PASSWORD`, ajouter `CORTEX_CODE_INVITATION=` avec un commentaire (20 caractères minimum). README : section connexion à jour.
- [ ] **Step 2:** `docs/bascule-connexion-email.md`, pas-à-pas pour Raji, dans l'ordre : (1) Supabase, Authentication, Sign In / Providers : désactiver « Allow new users to sign up » ; (2) Authentication, URL Configuration : Site URL `https://cortex-ecom-cockpit.netlify.app`, Redirect URLs `https://cortex-ecom-cockpit.netlify.app/connexion/nouveau-mot-de-passe` ; (3) Emails, modèle « Reset Password » : lien `{{ .SiteURL }}/connexion/nouveau-mot-de-passe?token_hash={{ .TokenHash }}&type=recovery` ; (4) Netlify, variables : `CORTEX_CODE_INVITATION` (code fourni par le contrôleur, généré à part, jamais commité) ; (5) après déploiement : créer son compte par « Créer un compte » ; (6) supprimer `CORTEX_ACCESS_PASSWORD` de Netlify ; (7) retour arrière : redéployer le commit précédent dans Netlify (Deploys, Publish deploy).
- [ ] **Step 3:** `grep -rn "CORTEX_ACCESS_PASSWORD\|accesCortex\|motDePasseValide\|__Host-cortex-session" src e2e README.md .env.example` ne rend rien. Commit `docs: email sign-in configuration and cutover steps`.

### Task 6: Recette et mise en ligne (contrôleur)

- [ ] Revue de toute la branche (sécurité d'abord), une vague de corrections, suites vertes.
- [ ] Raji confirme les étapes (1) à (4) du pas-à-pas ; le contrôleur vérifie ce qui est vérifiable de l'extérieur (`/auth/v1/settings` du projet : `disable_signup` à vrai).
- [ ] Fusion `auth-email` sur `main`, push, contrôle Netlify : `/` → `/connexion` avec les deux onglets ; Raji crée son compte ; retrait de `CORTEX_ACCESS_PASSWORD`.

## Amendement du 17/11 (exécution)
La réinitialisation passe par le code PKCE (`?code=` puis `exchangeCodeForSession`), pas par `token_hash` : Supabase gratuit interdit d'éditer les modèles d'e-mail sans SMTP. Les mentions `token_hash`/`verifyOtp` des tâches 3 à 5 sont caduques. Routes réelles : POST `/connexion/oubli/envoi`, formulaire `/connexion/nouveau-mot-de-passe/saisie` (Next interdit page et route au même chemin).
