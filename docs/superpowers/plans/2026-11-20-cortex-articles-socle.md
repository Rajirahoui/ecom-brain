# Cortex, articles façon Pushrank : connexions serveur et socle sans écran, Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Brancher côté serveur Ubersuggest (OAuth 2.1 puis MCP en JSON-RPC), la Search Console (compte de service) et la détection honnête des portées Shopify, puis poser le socle des articles sans aucun écran : tables, réglages par niche, profils de rendu, sujets et règles d'écart, chaîne de rédaction reprenable sous 300 s, contrôle qualité noté sur 100 avec contrôle négatif, programmation Shopify relue.

**Architecture:** Les connecteurs vivent dans `src/lib/integrations/` sur le coffre existant (`cortex_connexions` + `cortex_secret_*`), erreurs dites par `ErreurConnecteur(code)`. Le socle vit dans `src/lib/articles/` : règles pures (gate, écarts, statuts, profils) à part des accès Supabase (clé secrète, admin revérifié à chaque écriture) et des appels payants (Claude par client injecté, Ubersuggest sous bail en base). La chaîne avance d'une étape par appel de `avancerArticle`, son état est gardé en base et chaque étape est bornée à 280 s.

**Tech Stack:** Next.js 16.4.6 (App Router, cacheComponents), React 19.3, TypeScript 5, Supabase (PostgREST, coffre `vault.secrets`), `@anthropic-ai/sdk` 1.8 (`client.beta.messages.parse` + `betaZodOutputFormat` de `@anthropic-ai/sdk/helpers/beta/zod`), zod 4, Vitest 5, Postgres local jetable (`initdb`, présent dans `/opt/homebrew/bin`) pour la migration, faux serveurs `e2e/faux-*.mjs`. Node 22.x, aucune dépendance ajoutée (JWT signé par `node:crypto`, client MCP écrit à la main).

**Spec:** `docs/superpowers/specs/2026-11-20-cortex-articles-facon-pushrank-design.md` (vault Ecom Brain). Périmètre : § 12 chantiers 0 et 2, soit §§ 3, 4.2, 5.1 à 5.6, 5.9 (programmation d'un article seulement), 10 et 14. Sources du vault portées : `Niches/doudou-peluche/build-theme/outils/gate_articles.py`, `Niches/arbre-a-chat/build-theme/verif_articles_lot2.py`, `Niches/doudou-peluche/build-theme/outils/envoyer_articles.py`, `Niches/arbre-a-chat/Gabarit — article de blog (base 2026-09-09).md` § 3, `Niches/arbre-a-chat/build-theme/sections/ch-article.liquid`, `Niches/doudou-peluche/build-theme/theme/sections/cl-article.liquid`, `Niches/doudou-peluche/_donnees/sourcing-seo/serp_peluches.json` (« regles » de classement des URL).

## Global Constraints

- Dépôt : `/Users/rajirahoui/Documents/ecom-cockpit-charte`. Tâche 1, étape 1 : `git switch -c articles-pushrank` depuis le HEAD courant (`dfe3a88`, branche `graphiques-aires`). Toute commande part de ce dossier, sur cette branche. Commits locaux à chaque tâche, terminés par la ligne `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Aucun `git push`, aucun `supabase db push`, aucun `vercel`, aucun déploiement : Raji donne le GO. La migration s'écrit et se teste sur un Postgres local jetable, jamais sur le vrai Supabase.
- Jamais `git stash`, jamais `pkill -f` (arrêt par PID). Jamais `next build` ni `npm run e2e` dans ce plan (aucun écran, et le build écrit `.next` sous le serveur de Raji). Vérification : `npx vitest run`, `npx eslint`, `npx tsc --noEmit`.
- Si un port fixe sert un jour : 3311 à 3313, jamais 3210 à 3212 ni 3230. Les faux de ce plan écoutent sur le port 0.
- Aucun test n'appelle une vraie API (Anthropic, Ubersuggest, Google, Shopify) : faux serveurs locaux ou client Claude injecté. Les hôtes de boucle locale ne sont acceptés qu'avec `CORTEX_TEST_LOOPBACK=1`, comme `shopify.ts`.
- Secrets : jamais dans un fixture versionné (clés RSA générées dans le test, jetons fabriqués par les faux), jamais dans un journal ni un résultat rendu. Chaque test de connecteur relit, en `afterEach`, `console.*` et les valeurs rendues, et vérifie qu'aucun secret ni jeton émis n'y figure (motif de `connexions.test.ts`). Une erreur sort par un code stable, jamais par un message venu d'ailleurs.
- Écriture réservée à l'admin (`exigerAdmin`), lecture à une session Cortex (`exigerSession`). Chaque ligne créée garde `cree_par` (ou `maj_par`) ; `null` = Cortex local sans compte.
- Zéro faux état : une valeur absente est `null`, jamais `0` ; une vérification incomplète est « partielle », jamais « vérifiée » ; aucun statut n'est écrit sans la relecture qui le prouve.
- Identifiants, commentaires et textes en français. Aucun tiret cadratin ni demi-cadratin dans aucune ligne ajoutée, commentaires compris : dans le code ces caractères s'écrivent `\u2014` et `\u2013` (motifs du gate compris), et le gabarit Chateliers se cite « Gabarit article de blog (base 2026-09-09) ». La tâche 16 le vérifie.
- Ubersuggest : `serp_analysis` un appel à la fois (bail `cortex_verrous`), toujours `language: "fr"`, `locId: 2250`, cache par requête avec la date `updated_at` ; `refresh` jamais automatique (fonction admin). Une SERP de plus de 30 jours porte la mention « résultats Google du <date> ».
- Shopify : `VERSION_API` de `shopify.ts` (`2026-10`) ; `articleCreate` toujours `isPublished: false` **et** `publishDate` au moins 5 minutes plus tard ; relire `isPublished` et `publishedAt` après chaque écriture ; `blogs(query:"handle:…")`, jamais `blogByHandle`.
- Chiffres de la spec, à reprendre tels quels : note 100, −15 par critique, −5 par avertissement, 0 par information, plafonnée par la relecture critique ; passe à 70 sans critique avec critique positive ; longueur médiane des concurrents × 0,6 / 1 / 1,4 ; plancher 800 mots et 3 H2 ; FAQ 5 à 10 ; H3 2 à 3 par H2 ; description 155 caractères au plus ; cannibalisation 4 URL communes sur 10, 3 à trancher, 0 à 2 séparées.

## Décisions du planificateur

- Décision du planificateur : la clé Search Console se dépose par `scripts/connexion-gsc.mjs <fichier.json>`, comme `scripts/connexion-shopify.mjs` (Raji le lance lui-même, le secret ne passe pas par la conversation). Le champ « coller la clé » de Réglages vient avec les écrans.
- Décision du planificateur : « Connecter Ubersuggest » = l'admin ouvre `/api/connexions/ubersuggest/connecter` à la main ; le retour répond une phrase en texte brut (connecté, ou la cause). Le bouton vient avec les écrans.
- Décision du planificateur : portées OAuth demandées `profile keywords serp content utility` (le relevé ne dit pas laquelle couvre `google_suggestions`).
- Décision du planificateur : client OAuth inscrit à chaque « Connecter » ; vérificateur PKCE, état et `client_id` dans un cookie `cortex_ubersuggest` httpOnly, Secure, Lax, 10 minutes, chemin `/api/connexions/ubersuggest`. `redirect_uri` = origine de la requête + `/api/connexions/ubersuggest/retour`. Paramètre `resource` = `<origine>/mcp`.
- Décision du planificateur : secret Ubersuggest au coffre = `{client_id, refresh_token, access_token?, expire_le?}` sous `cortex:ubersuggest:ubersuggest-mcp.neilpatelapi.com` ; le jeton de renouvellement neuf est écrit au coffre avant tout usage ; sur `invalid_grant`, le coffre est relu une fois et l'essai refait si un autre jeton y est.
- Décision du planificateur : client MCP sans session gardée (initialize à chaque appel, protocole `2025-06-18`), 90 s par requête au plus, jamais au-delà de l'échéance de l'étape, redirection refusée.
- Décision du planificateur : « un `serp_analysis` à la fois » = bail en base `cortex_verrous('ubersuggest_serp')` de 120 s ; on l'attend 60 s au plus (pas de 2 s), puis code `serp_occupee`, qui ne compte pas comme un essai raté.
- Décision du planificateur : la portée `write_content` se lit sur la réponse `client_credentials` (`scope`) ; avant de la dire absente, un jeton neuf est demandé une fois. Aucune colonne ajoutée à `cortex_connexions`.
- Décision du planificateur : test Search Console = JWT RS256 signé par `node:crypto`, puis `GET https://www.googleapis.com/webmasters/v3/sites` ; aucune propriété visible = erreur `aucune_propriete`. L'adresse du jeton est fixe (`https://oauth2.googleapis.com/token`), jamais lue dans la clé.
- Décision du planificateur : les trois profils écrivent la FAQ dans le corps. Preuve : `ch-article.liquid` lignes 183 à 194 ne lit `custom.faq` que pour le JSON-LD FAQPage, aucun bloc visible ; une FAQ en métachamp seul serait une FAQPage invisible. La spec § 5.5 dit l'inverse pour Chateliers : à confirmer par Raji.
- Décision du planificateur : tous les profils écrivent `global.title_tag` et `global.description_tag` (les champs SEO de Shopify, lus par tout thème) ; « aucun métachamp » pour le profil générique = aucun métachamp `custom.` ou `cal.`.
- Décision du planificateur : hors de ce plan, faute d'être au périmètre demandé : import des plans du vault, planification par jours et heure, tâche de nuit, ligne de journal au vault (§ 11), couverture (chantier 4), déclencheur de la chaîne (bouton ou Vercel Cron, avec son `maxDuration = 300`).
- Décision du planificateur : modèles par étape : plan Sonnet 5.5 (effort `medium`), rédaction Opus 5.5 (effort `high`), relecture critique Sonnet 5.5 (effort `medium`) ; sortie structurée, repli serveur `fallbacks: "default"` comme `boucle.ts`. Tarifs relevés le 2026-11-20 (skill claude-api, table du 2026-11-03) : Opus 5.5 4 / 20 $ par million, lecture de cache 0,20 ; Sonnet 5.5 2 / 10, lecture 0,10 ; écriture de cache 1,25 × l'entrée. Modèle hors table (repli) : coût `null`, « coût non calculé ».
- Décision du planificateur : les listes du vault deviennent les réglages par défaut de leur niche, dans le code : `doudou-peluche` (Calinuage) et `arbre-a-chat` (Chateliers). Une ligne de `cortex_articles_reglages` les remplace entièrement.
- Décision du planificateur : seuils que la spec laisse ouverts : longueur hors de [max(800, 0,8 × cible), 1,2 × cible] ; mur de texte = un `<p>` de plus de 100 mots ; gras hors 2 à 6, ou dans un titre, ou dans une puce ; pages commerciales dominantes = au moins 3 des 5 premières places (URL organiques uniques et blocs Shopping) ; enseigne dans le mot-clé, le titre, le titre SEO ou un H2 = critique, ailleurs = avertissement ; `\u2014` et `\u2013` tous deux critiques ; prix en « euros » ou « € ».
- Décision du planificateur : seule la règle « type de page » se lève par l'admin, raison écrite ; doublon, cannibalisation et interdits se corrigent en changeant de sujet.
- Décision du planificateur : intentions = celles des articles Pushrank (`informationnel`, `comparatif`, `transactionnel`) ; type selon l'intention : guide, comparatif, comparatif. Libellés des 9 types : ceux relevés chez Pushrank (`raw/pushrank/2026-11-20/captures-app.md` ligne 138).
- Décision du planificateur : âge donné en conseil = `(dès|à partir de|avant|jusqu'à|à) N mois|an(s)` ; pour une niche `sansAge`, tout `N mois|an(s)` absent du mot-clé est critique.
- Décision du planificateur : les tables articles vivent dans Supabase seulement ; sans Supabase, les fonctions disent `stockage_indisponible`.
- Décision du planificateur : relecture Shopify tolérante à la minute (|`publishedAt` − `publishDate`| < 60 s, Shopify cale sur le tic de la minute). Un article que Shopify aurait publié au lieu de programmer passe `echec_publication`, cause `autre`, sans rattrapage automatique.
- Décision du planificateur : l'étape couverture ne fait rien jusqu'au chantier 4, sauf écrire la dégradation « Sans couverture : la photothèque et le rendu arrivent avec le chantier 4 ».
- Décision du planificateur : modifier un article approuvé le renvoie en relecture ; approuver refuse une note d'une autre version (`note_perimee`) ; « Relancer le contrôle » refait relecture critique et gate (étape `critique`).
- Décision du planificateur : lecture des concurrents : 5 URL au plus du top 10 (articles d'abord, puis « autre »), https seulement, ni adresse IP ni `localhost`, 10 s et 2 Mo par page, « mesurable » = au moins 300 mots.
- Décision du planificateur : une ligne de `cortex_articles_passages` par étape qui a fait un appel payant (recherche, plan, rédaction, critique) ; le gate et la couverture n'en écrivent pas.
- Décision du planificateur : branche partie du HEAD demandé (`graphiques-aires`, pas `main`).

## Review Focus

1. **Réponses réelles d'Ubersuggest d'une autre forme que les fixtures** (noms de champs de `serp_analysis`, `google_suggestions`, `keyword_overview` jamais relevés en brut). Attendu : `reponse_invalide`, rien en cache, étape reprenable ; jamais une SERP vide lue comme « aucun concurrent » ou « type de page ok ». Test : tâche 7, « forme inconnue ».
2. **Deux instances renouvellent le même jeton Ubersuggest** (rotation OAuth 2.1). Attendu : la seconde reçoit `invalid_grant`, relit le coffre, repart avec le jeton neuf ; sinon `ubersuggest_reconnecter` et connexion notée en erreur. Test : tâche 4, « course entre deux instances ».
3. **Portée Shopify ajoutée après l'émission du jeton de 24 h.** Attendu : un jeton neuf avant de dire `write_content` absent. Test : tâche 5, « portée ajoutée après l'émission ».
4. **Heure de parution autour du changement d'heure et arrondi de Shopify à la minute.** Attendu : date reçue avec son décalage, gardée en UTC, refusée à moins de 5 minutes ; `publishedAt` ramené à la minute reste « programmé ». Tests : tâche 15, « publishedAt ramené à la minute » et « heure d'été ».
5. **HTML réel : entités, attributs, majuscules** (`&mdash;`, `&#8211;`, `<H2 class="x">`, `<STRONG>`). Attendu : le gate les voit comme leurs équivalents simples. Test : tâche 9, « HTML réel ».

## Carte des fichiers

| Fichier | Rôle | Tâche |
|---|---|---|
| `e2e/faux-google.mjs` | jeton JWT-bearer (signature vérifiée), liste des propriétés | 1 |
| `src/lib/integrations/searchConsole.ts` | jeton de compte de service, test par lecture des propriétés | 1 |
| `src/lib/integrations/connexions.ts` | `longueurMax`, services `gsc` et `ubersuggest`, `exigerAdmin` exporté, `ecrireSecret` | 1, 4 |
| `src/lib/integrations/vue.ts` | messages en clair des nouveaux codes | 1, 4, 5, 15 |
| `scripts/connexion-gsc.mjs` | dépôt de la clé de compte de service | 2 |
| `e2e/faux-ubersuggest.mjs` | MCP JSON-RPC (tâche 3), OAuth 2.1 (tâche 4) | 3, 4 |
| `src/lib/integrations/mcp.ts` | client JSON-RPC des outils MCP | 3 |
| `src/lib/integrations/ubersuggest.ts` | OAuth, jetons, appels d'outils | 4 |
| `src/app/api/connexions/ubersuggest/{connecter,retour}/route.ts` | aller et retour OAuth, admin | 4 |
| `src/lib/integrations/shopify.ts`, `e2e/faux-shopify.mjs` | portées, blogs, catalogue, mot de passe ; mutations d'article | 5, 15 |
| `supabase/migrations/20261120120000_cortex_articles.sql`, `e2e/faux-supabase.mjs` | 7 tables | 6 |
| `src/lib/articles/bail.ts`, `serp.ts` | bail en base, SERP en cache, volume, questions | 7 |
| `src/lib/articles/essais.ts` | outils des tests : connexion Ubersuggest, `ARTICLE_SAIN`, contexte du gate, montage d'un article (importe `vitest`, jamais importé par le code de l'app) | 7, 9, 13 |
| `src/lib/articles/types.ts`, `base.ts`, `statuts.ts`, `reglages.ts`, `profils.ts` | modèle des articles | 8 |
| `src/lib/articles/texte.ts`, `gate.ts` | lecture du HTML, contrôle qualité, note, contrôle négatif | 9 |
| `src/lib/articles/ecarts.ts`, `sujets.ts` | règles d'écart, sujets | 10 |
| `src/lib/articles/cout.ts`, `redaction.ts` | coût, appels Claude | 11 |
| `src/lib/articles/recherche.ts` | concurrents, longueur visée, étape recherche | 12 |
| `src/lib/articles/chaine.ts` | `avancerArticle` | 13 |
| `src/lib/articles/revue.ts` | relecture, approbation, refus, réécriture | 14 |
| `src/lib/articles/programmation.ts` | blog, profil, programmation relue, parution | 15 |

---

### Task 1: Search Console, connecteur serveur

**Files:**
- Create: `e2e/faux-google.mjs`
- Create: `src/lib/integrations/searchConsole.ts`
- Modify: `src/lib/integrations/connexions.ts` (type `Service`, `SERVICES()`, contrôle de longueur de `enregistrerConnexion`)
- Modify: `src/lib/integrations/vue.ts` (`MESSAGES`)
- Test: `src/lib/integrations/searchConsole.test.ts`

**Interfaces:**
- Consumes: `enregistrerConnexion`, `lireSecret`, `ErreurConnecteur`, `type Secret` (connexions.ts).
- Produces:
  - `demarrerFauxGoogle(port: number, d: { clientEmail: string; clePublique: string; sites: { siteUrl: string; permissionLevel: string }[] }): Promise<{ url: string; etat: { panne: number; refus: boolean }; requetes(): string[]; jetonsDonnes(): string[]; arreter(): Promise<void> }>` : `POST /token` (formulaire `grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer`, `assertion`) vérifie la signature RS256 avec `clePublique`, `iss === clientEmail`, `aud === url + "/token"`, `scope === PORTEE_GSC`, `exp` futur, sinon 400 `{ error: "invalid_grant" }` ; sinon `{ access_token: "ya29.faux_<hex>", expires_in: 3599, token_type: "Bearer" }`. `GET /webmasters/v3/sites` (Bearer émis) rend `{ siteEntry: sites }`, 403 si `etat.refus`, `etat.panne` si non nul. `requetes()` = `"METHODE chemin"`.
  - `searchConsole.ts` : `PORTEE_GSC = "https://www.googleapis.com/auth/webmasters.readonly"` ; `origineGoogle(): { jeton: string; api: string }` (`https://oauth2.googleapis.com/token` et `https://www.googleapis.com`, ou `<CORTEX_GOOGLE_URL>/token` et `<CORTEX_GOOGLE_URL>` si `CORTEX_TEST_LOOPBACK=1` et hôte de boucle locale) ; `normaliserCompteGoogle(saisie: string): string` ; `jetonGoogle(compte: string, secret: Secret, echeance?: number): Promise<string>` ; `verifierSearchConsole(compte: string, secret: Secret): Promise<void>` ; `oublierJetonGoogle(compte: string): void`.
  - connexions.ts : `Service.longueurMax?: number` (défaut `CHAMP_MAX` 256) ; `SERVICES().gsc = { champs: ["client_email", "private_key"], longueurMax: 4096, normaliser: normaliserCompteGoogle, verifier: verifierSearchConsole, oublier: oublierJetonGoogle }`.

- [ ] **Step 1: Créer la branche et relever l'état des tests**

Run: `git switch -c articles-pushrank && npx vitest run 2>&1 | tail -5`
Expected: branche créée ; noter le nombre de tests verts et tout échec déjà présent (il ne sera pas imputé au plan).

- [ ] **Step 2: Écrire les tests**

Mêmes mocks que `connexions.test.ts` (`next/server`, `next/headers`, `@/lib/auth/supabase`, `next/cache`), faux Supabase et faux Google démarrés par test, `CORTEX_TEST_LOOPBACK=1`, `CORTEX_GOOGLE_URL=google.url`.

```ts
const EMAIL = "cortex-lecture@rajiseo.iam.gserviceaccount.com";
const { privateKey, publicKey } = generateKeyPairSync("rsa", { modulusLength: 2048, privateKeyEncoding: { type: "pkcs8", format: "pem" }, publicKeyEncoding: { type: "spki", format: "pem" } });
const cle = { client_email: EMAIL, private_key: privateKey };
const SITES = [{ siteUrl: "sc-domain:chateliers.com", permissionLevel: "siteFullUser" }];

it("enregistre la clé au coffre et la teste par une vraie lecture des propriétés", async () => {
  const c = await enregistrerConnexion("gsc", ` ${EMAIL.toUpperCase()} `, cle);
  expect(c).toMatchObject({ service: "gsc", compte: EMAIL, statut: "ok", detail: null });
  expect(google.requetes()).toEqual(["POST /token", "GET /webmasters/v3/sites"]);
  expect(supabase.secrets()).toEqual([{ id: expect.any(String), nom: `cortex:gsc:${EMAIL}`, valeur: JSON.stringify(cle) }]);
});
it("aucune propriété partagée avec le compte : aucune_propriete", async () => { /* faux démarré avec sites: [] */
  expect(await enregistrerConnexion("gsc", EMAIL, cle)).toMatchObject({ statut: "erreur", detail: "aucune_propriete" });
});
it("clé signée par une autre clé privée : identifiants_refuses", async () => {
  const autre = generateKeyPairSync("rsa", { modulusLength: 2048, privateKeyEncoding: { type: "pkcs8", format: "pem" }, publicKeyEncoding: { type: "spki", format: "pem" } }).privateKey;
  expect(await enregistrerConnexion("gsc", EMAIL, { client_email: EMAIL, private_key: autre })).toMatchObject({ statut: "erreur", detail: "identifiants_refuses" });
});
it("Google refuse la lecture (403) : acces_refuse ; Google en panne (503) : erreur_google", async () => {
  google.etat.refus = true;
  expect((await enregistrerConnexion("gsc", EMAIL, cle)).detail).toBe("acces_refuse");
  google.etat.refus = false; google.etat.panne = 503; oublierJetonGoogle(EMAIL);
  expect((await testerConnexion((await listerConnexions("gsc"))[0].id)).detail).toBe("erreur_google");
});
it("compte et clé qui ne se correspondent pas, e-mail mal formé, clé trop longue", async () => {
  const code = (p: Promise<unknown>) => p.then(() => "aucun", (e) => (e instanceof ErreurConnecteur ? e.code : String(e)));
  expect(await code(enregistrerConnexion("gsc", "pas-un-email", cle))).toBe("compte_invalide");
  expect(await code(enregistrerConnexion("gsc", EMAIL, { ...cle, private_key: "x".repeat(4097) }))).toBe("secret_trop_long");
  expect(await enregistrerConnexion("gsc", "autre@rajiseo.iam.gserviceaccount.com", cle)).toMatchObject({ statut: "erreur", detail: "cle_invalide" });
});
// afterEach : JSON des journaux et des valeurs rendues sans privateKey ni aucun de google.jetonsDonnes().
```

- [ ] **Step 3: Lancer, constater l'échec**

Run: `npx vitest run src/lib/integrations/searchConsole.test.ts`
Expected: FAIL, module `./searchConsole` et `e2e/faux-google.mjs` absents.

- [ ] **Step 4: Écrire le faux Google, `searchConsole.ts`, l'entrée `gsc` et les messages**

Jeton : en-tête `{alg:"RS256",typ:"JWT"}`, revendications `{iss: client_email, scope: PORTEE_GSC, aud: origineGoogle().jeton, iat, exp: iat + 3600}`, signature `createSign("RSA-SHA256").update(entete + "." + corps).sign(private_key, "base64url")` ; jeton gardé en mémoire par compte jusqu'à 5 minutes de son expiration, une seule demande en vol (motif `demandes` de `shopify.ts`). Appels : `redirect: "error"`, 10 s, jamais au-delà de l'échéance. Codes : 400/401 au jeton → `identifiants_refuses` ; 401 à la lecture → `identifiants_refuses` ; 403 → `acces_refuse` ; 429 → `limite_atteinte` ; ≥ 500 → `erreur_google` ; délai → `delai_depasse` ; réseau → `reseau` ; redirection ou corps illisible → `reponse_invalide` ; `siteEntry` vide ou absent → `aucune_propriete`. `verifierSearchConsole` exige `secret.client_email === compte` et `private_key` qui commence par `-----BEGIN PRIVATE KEY-----` (sinon `cle_invalide`), oublie le jeton en mémoire, puis jeton neuf et lecture. `normaliserCompteGoogle` : minuscules, sans blancs, `/^[a-z0-9-]+@[a-z0-9-]+\.iam\.gserviceaccount\.com$/`, sinon `compte_invalide`. Dans `enregistrerConnexion`, la borne devient `def.longueurMax ?? CHAMP_MAX`. Messages ajoutés à `vue.ts` :
  - `aucune_propriete` : « Le compte de service ne voit aucune propriété Search Console : ajoute son adresse comme utilisateur de la propriété »
  - `cle_invalide` : « Clé de compte de service illisible : fichier JSON de Google attendu »
  - `erreur_google` : « Google en panne (erreur serveur) »

- [ ] **Step 5: Lancer, constater le vert, puis les tests voisins**

Run: `npx vitest run src/lib/integrations/`
Expected: PASS, `connexions.test.ts` et `shopify.test.ts` compris.

- [ ] **Step 6: Commit**

```bash
git add e2e/faux-google.mjs src/lib/integrations/searchConsole.ts src/lib/integrations/searchConsole.test.ts src/lib/integrations/connexions.ts src/lib/integrations/vue.ts
git commit -m "feat(gsc): service account connection tested by a real property read" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 2: Search Console, script de dépôt de la clé

**Files:**
- Create: `scripts/connexion-gsc.mjs`
- Test: `scripts/connexion-gsc.test.mjs`
- Modify: `README.md` (section « Connecter la Search Console », après « Connecter une boutique Shopify »)

**Interfaces:**
- Consumes: `demarrerFauxGoogle` (tâche 1), `demarrerFauxSupabase`, RPC `cortex_secret_poser`, table `cortex_connexions`.
- Produces: `node --env-file=.env.local scripts/connexion-gsc.mjs <chemin du fichier .json>` ; n'imprime que `ok` (code 0) ou un code d'erreur (code 1) : `usage`, `fichier_absent`, `cle_invalide`, `secret_trop_long`, `stockage_indisponible`, puis les codes de la tâche 1.

- [ ] **Step 1: Écrire les tests**

Motif de `scripts/connexion-shopify.test.mjs` (`execFile("node", [script, ...])`, `HOME` temporaire), clé RSA générée dans le test et écrite dans un fichier JSON temporaire `{ type: "service_account", client_email, private_key, token_uri: "https://ailleurs.invalid/token" }`.

```js
it("dépose e-mail et clé en un JSON, enregistre la connexion, la teste, n'imprime que ok", async () => {
  const r = await lancer([fichier]);
  expect(r).toMatchObject({ code: 0, sortie: "ok\n", erreur: "" });
  expect(supabase.secrets()).toEqual([{ id: expect.any(String), nom: `cortex:gsc:${EMAIL}`, valeur: JSON.stringify({ client_email: EMAIL, private_key: privateKey }) }]);
  expect(await lignes()).toEqual([expect.objectContaining({ service: "gsc", compte: EMAIL, statut: "ok", detail: null })]);
  expect(google.requetes()).toEqual(["POST /token", "GET /webmasters/v3/sites"]); // jamais le token_uri de la clé
});
it("fichier absent : fichier_absent ; type autre que service_account : cle_invalide ; sans argument : usage", ...);
it("aucune propriété : code 1, aucune_propriete, ligne en erreur avec ce code", ...);
it("rien de la clé ni du jeton sur la sortie, même en échec", ...); // sortie + erreur sans privateKey ni jetonsDonnes()
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run scripts/connexion-gsc.test.mjs`
Expected: FAIL, script absent.

- [ ] **Step 3: Écrire le script**

En tête, le commentaire de `connexion-shopify.mjs` adapté : « Même logique que src/lib/integrations/searchConsole.ts, recopiée ici pour tourner en node seul. » Lit le JSON, garde `client_email` et `private_key` seulement, mêmes règles de forme et de longueur (4 096) que la tâche 1, pose le secret, `upsert` de la ligne `{ service: "gsc", compte, secret_id, statut: "non_verifie" }` sur `service,compte`, teste (jeton puis propriétés, `CORTEX_GOOGLE_URL` seulement avec `CORTEX_TEST_LOOPBACK=1`), met à jour statut, date et code. Jamais le message brut d'une exception.

- [ ] **Step 4: Écrire la section du README**

Contenu : créer le compte de service dans le projet Google `rajiseo`, télécharger sa clé JSON, ajouter son adresse comme utilisateur de `sc-domain:chateliers.com` et de la propriété Calinuage, lancer le script avec le chemin du fichier, puis supprimer le fichier téléchargé ; la migration `20261117180000_cortex_connexions.sql` suffit (aucune table neuve) ; codes d'erreur et leur sens ; lecture seule (`webmasters.readonly`) ; une fuite se traite en supprimant la clé dans Google Cloud, puis en relançant le script avec une clé neuve.

- [ ] **Step 5: Lancer, constater le vert**

Run: `npx vitest run scripts/connexion-gsc.test.mjs`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add scripts/connexion-gsc.mjs scripts/connexion-gsc.test.mjs README.md
git commit -m "feat(gsc): key deposit script, prints only ok or a code" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 3: Client MCP en JSON-RPC

**Files:**
- Create: `e2e/faux-ubersuggest.mjs` (partie MCP)
- Create: `src/lib/integrations/mcp.ts`
- Test: `src/lib/integrations/mcp.test.ts`

**Interfaces:**
- Consumes: `ErreurConnecteur` (connexions.ts).
- Produces:
  - `demarrerFauxUbersuggest(port: number, d?: { outils?: Record<string, (args: any) => unknown> }): Promise<{ url: string; etat: { panne: number; sse: boolean; lenteurSerp: number; redirection: string; erreurRpc: boolean }; emettreJeton(): string; revoquerJetons(): void; jetonsDonnes(): string[]; appels(): { nom: string; args: any }[]; methodes(): string[]; serpSimultanesMax(): number; arreter(): Promise<void> }>`. `POST /mcp` exige `Authorization: Bearer <jeton émis>` (sinon 401) ; `initialize` rend l'en-tête `mcp-session-id` et `{ protocolVersion: "2025-06-18", capabilities: { tools: {} }, serverInfo: { name: "faux" } }` ; toute requête suivante sans cette session : 400 ; `notifications/initialized` : 202 ; `tools/list` : noms des clés de `outils` ; `tools/call` : un outil qui rend `{ erreurOutil: texte }` donne `{ isError: true, content: [{ type: "text", text }] }`, sinon `{ content: [{ type: "text", text: JSON.stringify(valeur) }] }` ; `serp_analysis` compte les appels simultanés (attente `lenteurSerp` ms) et répond 502 dès qu'il y en a deux ; `etat.sse` : réponse `text/event-stream` avec un événement de notification avant celui de la réponse ; `etat.erreurRpc` : `{ error: { code: -32603, message } }` ; `etat.redirection` : 307 vers cette adresse.
  - `mcp.ts` : `VERSION_MCP = "2025-06-18"` ; `appelerOutilMcp(url: string, jeton: string, nom: string, args: Record<string, unknown>, echeance: number): Promise<unknown>` ; `listerOutilsMcp(url: string, jeton: string, echeance: number): Promise<string[]>`. Codes : `jeton_refuse` (401), `limite_atteinte` (429), `ubersuggest_indisponible` (502, 503, 504), `mcp_erreur` (erreur JSON-RPC), `outil_en_erreur` (`isError`), `reponse_invalide`, `delai_depasse`, `reseau`.

- [ ] **Step 1: Écrire les tests**

```ts
const fin = () => Date.now() + 30_000;
it("initialise, annonce initialized, appelle l'outil dans la session et rend son JSON", async () => {
  expect(await appelerOutilMcp(u.url + "/mcp", jeton, "keyword_overview", { keyword: "arbre a chat" }, fin())).toEqual({ volume: 90500 });
  expect(u.methodes()).toEqual(["initialize", "notifications/initialized", "tools/call"]);
  expect(u.appels()).toEqual([{ nom: "keyword_overview", args: { keyword: "arbre a chat" } }]);
});
it("réponse en flux SSE : le message de la requête, pas la notification qui le précède", ...);
it("isError : outil_en_erreur ; erreur JSON-RPC : mcp_erreur ; texte qui n'est pas du JSON : reponse_invalide", ...);
it("401 : jeton_refuse ; 503 : ubersuggest_indisponible ; 429 : limite_atteinte", ...);
it("échéance passée : delai_depasse, aucune requête", async () => {
  await expect(appelerOutilMcp(u.url + "/mcp", jeton, "keyword_overview", {}, Date.now() - 1)).rejects.toMatchObject({ code: "delai_depasse" });
  expect(u.methodes()).toEqual([]);
});
it("redirection : reponse_invalide, et la cible ne reçoit ni requête ni jeton", ...); // second createServer local qui compte ses requêtes
it("listerOutilsMcp rend les noms des outils", async () => {
  expect(await listerOutilsMcp(u.url + "/mcp", jeton, fin())).toEqual(["keyword_overview", "serp_analysis"]);
});
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/integrations/mcp.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 3: Écrire le faux et `mcp.ts`**

En-têtes de chaque POST : `authorization: Bearer`, `content-type: application/json`, `accept: application/json, text/event-stream`, puis `mcp-session-id` et `mcp-protocol-version` dès qu'ils sont connus. Corps SSE : découper sur les lignes vides, joindre les lignes `data:` de chaque événement, `JSON.parse`, garder le message dont `id` est celui de la requête. Résultat d'outil : `structuredContent` s'il existe, sinon `JSON.parse` du premier bloc `text`. Délai : `AbortSignal.timeout(Math.min(90_000, echeance - Date.now()))`, `redirect: "error"`. `// shortcut: aucune session gardée d'un appel à l'autre (3 requêtes par outil) ; la garder si Ubersuggest limite les initialize.`

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/integrations/mcp.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add e2e/faux-ubersuggest.mjs src/lib/integrations/mcp.ts src/lib/integrations/mcp.test.ts
git commit -m "feat(ubersuggest): MCP JSON-RPC client with SSE and stable error codes" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 4: Ubersuggest, OAuth 2.1, jetons tournants et routes de connexion

**Files:**
- Modify: `e2e/faux-ubersuggest.mjs` (partie OAuth)
- Create: `src/lib/integrations/ubersuggest.ts`
- Modify: `src/lib/integrations/connexions.ts` (`exigerAdmin` exporté et rendant l'id, `ecrireSecret`, `SERVICES().ubersuggest`)
- Modify: `src/lib/integrations/vue.ts`
- Create: `src/app/api/connexions/ubersuggest/connecter/route.ts`, `src/app/api/connexions/ubersuggest/retour/route.ts`
- Test: `src/lib/integrations/ubersuggest.test.ts`, `src/app/api/connexions/ubersuggest/routes.test.ts`
- Modify: `README.md` (section « Connecter Ubersuggest »)

**Interfaces:**
- Consumes: `appelerOutilMcp`, `listerOutilsMcp` (tâche 3) ; `enregistrerConnexion`, `lireSecret`, `noterEtat` (connexions.ts).
- Produces:
  - Faux, ajouts : `GET /.well-known/oauth-authorization-server` (points d'entrée sur `url`, sauf `etat.jetonAilleurs` qui met `token_endpoint` sur `https://ailleurs.invalid/token`), `POST /register` (JSON → `{ client_id }`, gardé dans `inscriptions()`), `autoriser(urlAutorisation: string): string` (contrôle les paramètres, garde le code avec défi, client et retour, rend `<redirect_uri>?code=…&state=…`), `POST /token` (`authorization_code` : code, `code_verifier` dont le SHA-256 base64url est le défi, `redirect_uri`, `client_id` ; `refresh_token` : jeton valide → nouvelle paire, l'ancien jeton de renouvellement devient invalide ; sinon 400 `{ error: "invalid_grant" }` ; réponse `{ access_token, refresh_token, expires_in: etat.dureeJeton ?? 3600, token_type: "Bearer" }`), `refreshValide(): string | null`, `refreshDonnes(): string[]`, `etat.avantRenouvellement: null | (() => Promise<void>)` appelé au début d'un renouvellement.
  - `ubersuggest.ts` : `COMPTE_UBERSUGGEST = "ubersuggest-mcp.neilpatelapi.com"` ; `PORTEES_UBERSUGGEST = "profile keywords serp content utility"` ; `origineUbersuggest(): string` (`https://` + compte, ou `CORTEX_UBERSUGGEST_URL` avec `CORTEX_TEST_LOOPBACK=1`) ; `debuterConnexionUbersuggest(retour: string): Promise<{ url: string; temoin: string }>` (témoin = base64url de `{ client_id, verificateur, etat, retour, expire }`) ; `terminerConnexionUbersuggest(params: URLSearchParams, temoin: string | undefined, retour: string): Promise<Connexion>` ; `verifierUbersuggest(compte: string, secret: Secret): Promise<void>` (jeton puis `tools/list`) ; `oublierJetonUbersuggest(): void` ; `type OutilLecture = "keyword_suggestions" | "google_suggestions" | "keyword_overview"` ; `outilUbersuggest(nom: OutilLecture, args: Record<string, unknown>, echeance?: number): Promise<unknown>` ; `serpBrute(args: { keyword: string; language: "fr"; locId: 2250; limit: number; refresh?: true }, echeance: number): Promise<unknown>` (doc : « seul src/lib/articles/serp.ts l'appelle, sous le bail »). Les deux derniers refont le jeton une fois sur `jeton_refuse`.
  - connexions.ts : `export async function exigerAdmin(): Promise<string | null>` (id de l'admin en ligne, `null` en local, sinon `reserve_admin`) ; `export async function ecrireSecret(nomService: string, compte: string, secret: Secret): Promise<void>` (même nom au coffre, même id) ; `SERVICES().ubersuggest = { champs: ["client_id", "refresh_token"], longueurMax: 4096, normaliser, verifier: verifierUbersuggest, oublier: oublierJetonUbersuggest }`, où `normaliser` rend le compte s'il vaut `COMPTE_UBERSUGGEST`, sinon lève `compte_invalide`.
  - Routes : `GET /api/connexions/ubersuggest/connecter` → 303 vers l'autorisation, cookie `cortex_ubersuggest` ; `GET /api/connexions/ubersuggest/retour` → 200 `text/plain; charset=utf-8`, cookie effacé.

- [ ] **Step 1: Écrire les tests du connecteur**

Mocks de `connexions.test.ts` ; faux Supabase et faux Ubersuggest (outil `keyword_overview` → `{ volume: 1 }`), `CORTEX_UBERSUGGEST_URL=faux.url`, `RETOUR = "https://cortex.example.com/api/connexions/ubersuggest/retour"`.

```ts
const connecter = async () => {
  const { url, temoin } = await debuterConnexionUbersuggest(RETOUR);
  return terminerConnexionUbersuggest(new URL(faux.autoriser(url)).searchParams, temoin, RETOUR);
};
it("Connecter : client public inscrit, URL d'autorisation PKCE S256 et témoin", async () => {
  const { url, temoin } = await debuterConnexionUbersuggest(RETOUR);
  const u = new URL(url);
  const t = JSON.parse(Buffer.from(temoin, "base64url").toString());
  expect(u.origin + u.pathname).toBe(faux.url + "/authorize");
  expect(Object.fromEntries(u.searchParams)).toMatchObject({ response_type: "code", client_id: t.client_id, redirect_uri: RETOUR, scope: PORTEES_UBERSUGGEST, state: t.etat, code_challenge_method: "S256", resource: faux.url + "/mcp" });
  expect(u.searchParams.get("code_challenge")).toBe(createHash("sha256").update(t.verificateur).digest("base64url"));
  expect(faux.inscriptions()).toEqual([expect.objectContaining({ redirect_uris: [RETOUR], token_endpoint_auth_method: "none", grant_types: ["authorization_code", "refresh_token"] })]);
});
it("Retour : code échangé, client et jeton de renouvellement au coffre, test par tools/list", async () => {
  expect(await connecter()).toMatchObject({ service: "ubersuggest", compte: COMPTE_UBERSUGGEST, statut: "ok", detail: null });
  expect(JSON.parse(supabase.secrets()[0].valeur).refresh_token).toBe(faux.refreshValide()); // le renouvellement du test est déjà écrit
  expect(faux.methodes()).toContain("tools/list");
});
it("état différent, témoin absent ou expiré : etat_invalide, rien au coffre", ...);
it("refus chez Ubersuggest (error=access_denied) : autorisation_refusee", ...);
it("métadonnées qui envoient le jeton ailleurs : reponse_invalide, aucune inscription", ...);
it("jeton expiré : renouvelé une fois, le neuf écrit au coffre avant l'appel de l'outil", async () => {
  faux.etat.dureeJeton = 1; // avant la connexion : le jeton d'accès gardé au coffre tombe déjà dans la marge de 5 minutes
  await connecter(); oublierJetonUbersuggest();
  const avant = faux.refreshValide();
  await outilUbersuggest("keyword_overview", { keyword: "x" });
  expect(faux.refreshValide()).not.toBe(avant);
  expect(JSON.parse(supabase.secrets()[0].valeur).refresh_token).toBe(faux.refreshValide());
});
it("course entre deux instances : invalid_grant, coffre relu, nouvel essai qui passe", async () => {
  faux.etat.dureeJeton = 1; await connecter(); oublierJetonUbersuggest();
  faux.etat.avantRenouvellement = async () => { /* fait tourner le jeton chez le faux et écrit le neuf au coffre, comme une autre instance */ };
  await expect(outilUbersuggest("keyword_overview", { keyword: "x" })).resolves.toEqual({ volume: 1 });
});
it("renouvellement refusé sans autre jeton au coffre : ubersuggest_reconnecter, connexion en erreur", ...);
// afterEach : journaux et rendus sans aucun de faux.jetonsDonnes(), faux.refreshDonnes(), ni le vérificateur.
```

- [ ] **Step 2: Écrire les tests des routes**

Motif de `reglages/actions.test.ts` (`fauxHeberge`, `cookiesSession`, mock de `next/headers`), handlers appelés avec `new NextRequest(site + chemin)`.

```ts
it("membre : 403 « Réservé à l'administrateur de Cortex », aucune inscription", ...);
it("admin : 303 vers l'autorisation, témoin en cookie httpOnly, Secure, Lax, 600 s, chemin /api/connexions/ubersuggest", async () => {
  const r = await connecterGET(new NextRequest(site + "/api/connexions/ubersuggest/connecter"));
  expect(r.status).toBe(303);
  expect(r.headers.get("location")).toMatch(new RegExp("^" + faux.url + "/authorize\\?"));
  const cookie = r.headers.get("set-cookie")!;
  expect(cookie).toMatch(/^cortex_ubersuggest=[\w-]+;/);
  for (const a of [/Path=\/api\/connexions\/ubersuggest(;|$)/, /Max-Age=600/, /HttpOnly/i, /Secure/i, /SameSite=lax/i]) expect(cookie).toMatch(a);
});
it("retour : connexion enregistrée et testée, texte « Ubersuggest connecté : test réussi. », témoin effacé", ...);
it("retour avec error=access_denied : texte qui dit la cause, rien au coffre", ...);
```

- [ ] **Step 3: Lancer, constater l'échec**

Run: `npx vitest run src/lib/integrations/ubersuggest.test.ts src/app/api/connexions/ubersuggest/routes.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 4: Écrire l'OAuth, les jetons, les routes et les messages**

Métadonnées lues à chaque connexion et gardées en mémoire pour les renouvellements ; chaque point d'entrée doit être sur `origineUbersuggest()` et `S256` annoncé, sinon `reponse_invalide`. Comparaison de l'état par `timingSafeEqual` sur des longueurs égales. Jeton : mémoire, sinon `access_token` du coffre s'il vit encore 5 minutes, sinon renouvellement (une seule demande en vol) ; jeton neuf → `ecrireSecret` d'abord ; `invalid_grant` → relire le coffre, un essai avec le jeton qui y est s'il a changé, sinon `noterEtat("ubersuggest", COMPTE_UBERSUGGEST, "erreur", "ubersuggest_reconnecter")` et `ubersuggest_reconnecter`. Routes : `hoteRefuse`, puis `exigerAdmin()` (sur `reserve_admin` : 403 et `messageErreur`) ; `connecter` calcule `retour = new URL("/api/connexions/ubersuggest/retour", request.url)` ; `retour` lit `request.cookies.get("cortex_ubersuggest")`, répond « Ubersuggest connecté : test réussi. » ou « Connexion Ubersuggest en échec : <message en clair>. » et efface le cookie. Messages ajoutés :
  - `ubersuggest_reconnecter` : « Ubersuggest demande une nouvelle connexion : rouvrir Connecter Ubersuggest »
  - `ubersuggest_indisponible` : « Ubersuggest ne répond pas pour l'instant : réessayer dans deux minutes »
  - `jeton_refuse` : « Ubersuggest refuse le jeton »
  - `outil_en_erreur` : « Ubersuggest a rendu une erreur sur cet outil »
  - `mcp_erreur` : « Réponse d'erreur du serveur MCP d'Ubersuggest »
  - `etat_invalide` : « Connexion Ubersuggest expirée ou altérée : la relancer »
  - `autorisation_refusee` : « Connexion refusée chez Ubersuggest »

- [ ] **Step 5: Écrire la section du README**

Contenu : connecté en admin sur Cortex en ligne, ouvrir `https://ecom-cortex.vercel.app/api/connexions/ubersuggest/connecter`, se connecter chez Ubersuggest, lire la phrase de retour ; portées demandées ; où vit le jeton (coffre, renouvelé seul) ; « ubersuggest_reconnecter » = refaire la connexion ; en cas de doute, révoquer chez Ubersuggest puis reconnecter ; repli de la spec § 4.2 (recherche par Claude Code sur le Mac) hors de ce plan.

- [ ] **Step 6: Lancer, constater le vert**

Run: `npx vitest run src/lib/integrations/ src/app/api/`
Expected: PASS.

- [ ] **Step 7: Commit**

```bash
git add e2e/faux-ubersuggest.mjs src/lib/integrations/ubersuggest.ts src/lib/integrations/ubersuggest.test.ts src/lib/integrations/connexions.ts src/lib/integrations/vue.ts src/app/api/connexions README.md
git commit -m "feat(ubersuggest): OAuth 2.1 PKCE connection, rotating refresh tokens in the vault" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 5: Shopify, portées, blogs, catalogue et mot de passe

**Files:**
- Modify: `src/lib/integrations/shopify.ts` (en-tête, `Jeton.portees`, `graphql` exporté, quatre lectures)
- Modify: `e2e/faux-shopify.mjs` (portées configurables, opérations de lecture, page d'accueil de la vitrine, opérations `mutation` reconnues)
- Modify: `src/lib/integrations/vue.ts`, `README.md` (paragraphe « Portées » de « Connecter une boutique Shopify »)
- Test: `src/lib/integrations/shopifyContenu.test.ts`

**Interfaces:**
- Consumes: `pour`, `puis`, `capturer`, `etiqueter`, `toutesLesPages`, `jeton`, `oublierJeton`, `boutiquePourNiche`, `boutiqueEnCache` (shopify.ts).
- Produces:
  - `export async function graphql<T>(boutique: string, requete: string, variables?: Record<string, unknown>, echeance?: number): Promise<T>` (inchangée, exportée pour `programmation.ts`).
  - `export type PageBoutique = { genre: "produit" | "collection" | "page" | "article"; titre: string; handle: string; chemin: string; enLigne: boolean; parution: string | null }` : chemins `/products/h`, `/collections/h`, `/pages/h`, `/blogs/<blog>/h` ; produit en ligne = `ACTIVE` et `onlineStoreUrl` ; page en ligne = `isPublished` ; article en ligne = `isPublished`, `parution` = `publishedAt` ; collection toujours en ligne (`// shortcut: l'existence vaut parution, comme le gate du vault ; lire la publication si une collection masquée apparaît`).
  - `export type Catalogue = { pages: PageBoutique[]; prix: number[]; partiel: boolean }` : `prix` = prix minimum et maximum des produits `ACTIVE`, en euros, uniques, croissants.
  - `export type Blog = { id: string; titre: string; handle: string; adresse: string | null }` : `adresse = https://<domaine principal>/blogs/<handle>`, `null` sans domaine principal.
  - `export const catalogue: (cle: string) => Promise<Resultat<Catalogue>>` et `export const blogs: (cle: string) => Promise<Resultat<Blog[]>>` (en cache, étiquette `shopify`).
  - `export async function porteesShopify(cle: string): Promise<Resultat<{ portees: string[]; ecritureContenu: boolean }>>` (hors cache).
  - `export async function motDePasseBoutique(cle: string): Promise<Resultat<boolean | null>>` : `GET <origine>/` sans suivre : 301/302 vers `/password` → `true`, 200 → `false`, autre → `null`.
  - Faux : `donnees.portees` (défaut `"read_orders,read_products,read_content"`), `donnees.collections`, `donnees.pages`, `donnees.blogs`, opérations `ProduitsCatalogue`, `Collections`, `Pages`, `ArticlesCatalogue`, `Blogs` ; `GET /` → 302 `/password` si `etat.motDePasse`, 200 sinon, `etat.accueil` force un statut ; nom d'opération lu par `/^\s*(?:query|mutation)\s+(\w+)/`.

- [ ] **Step 1: Écrire les tests**

Motif de `shopify.test.ts` (vault temporaire avec `Niches/chat/_index.md` → `store_url` du faux, connexion enregistrée en `beforeEach`).

```ts
it("portées lues sur le jeton : écriture du contenu présente", async () => {
  donnees.portees = "read_content,write_content";
  expect(ok(await porteesShopify("chat"))).toEqual({ portees: ["read_content", "write_content"], ecritureContenu: true });
});
it("sans write_content : un jeton neuf est demandé avant de la dire absente", async () => {
  const avant = shopify.jetonsEmis();
  expect(ok(await porteesShopify("chat")).ecritureContenu).toBe(false);
  expect(shopify.jetonsEmis()).toBe(avant + 1);
});
it("portée ajoutée après l'émission du jeton : le jeton neuf la voit", async () => {
  ok(await boutique("chat")); donnees.portees = "read_content,write_content";
  expect(ok(await porteesShopify("chat")).ecritureContenu).toBe(true);
});
it("catalogue : pages en ligne ou non, prix des seuls produits ACTIVE, sur toutes les pages", async () => {
  expect(ok(await catalogue("chat"))).toEqual({ partiel: false, prix: [129, 149], pages: [
    { genre: "produit", titre: "Arbre A", handle: "arbre-a", chemin: "/products/arbre-a", enLigne: true, parution: null },
    { genre: "produit", titre: "Griffoir B", handle: "griffoir-b", chemin: "/products/griffoir-b", enLigne: false, parution: null },
    { genre: "collection", titre: "Arbres à chat", handle: "arbres-a-chat", chemin: "/collections/arbres-a-chat", enLigne: true, parution: null },
    { genre: "page", titre: "Livraison", handle: "livraison", chemin: "/pages/livraison", enLigne: true, parution: null },
    { genre: "article", titre: "Paru", handle: "paru", chemin: "/blogs/conseils/paru", enLigne: true, parution: "2026-11-01T07:00:00Z" },
    { genre: "article", titre: "Programmé", handle: "loin", chemin: "/blogs/conseils/loin", enLigne: false, parution: "2026-11-20T07:00:00Z" },
  ] });
});
it("blogs : id, titre, handle et adresse publique sur le domaine principal", ...); // { id: "gid://shopify/Blog/1", titre: "Conseils", handle: "conseils", adresse: "https://www.chateliers.example/blogs/conseils" }
it("vitrine sous mot de passe : true ; ouverte : false ; 500 : null", ...);
it("niche sans boutique : connexion_absente", ...);
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/integrations/shopifyContenu.test.ts`
Expected: FAIL, exports absents.

- [ ] **Step 3: Écrire les lectures et le faux**

`Jeton` reçoit `portees: string[]` (champ `scope` de la réponse, coupé sur les virgules, vide si absent). Requêtes, 100 nœuds par page : `ProduitsCatalogue` (`title handle status onlineStoreUrl priceRangeV2 { minVariantPrice { amount } maxVariantPrice { amount } }`), `Collections` (`title handle`), `Pages` (`title handle isPublished`), `ArticlesCatalogue` (`title handle isPublished publishedAt blog { handle }`), `Blogs` (`blogs(first: 50) { nodes { id title handle } }`). `partiel` vrai si une des quatre lectures l'est. En-tête du fichier : « lectures ; l'écriture des articles vit dans src/lib/articles/programmation.ts ». Message ajouté : `ecriture_contenu_absente` : « Shopify refuse l'écriture des articles : ajoute la portée write_content à l'application de la boutique ». README : la boutique qui programme ses articles demande `write_content` en plus des portées de lecture ; Cortex le lit sur le jeton, il ne le suppose pas.

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/integrations/`
Expected: PASS, `shopify.test.ts` inchangé et vert.

- [ ] **Step 5: Commit**

```bash
git add src/lib/integrations/shopify.ts src/lib/integrations/shopifyContenu.test.ts src/lib/integrations/vue.ts e2e/faux-shopify.mjs README.md
git commit -m "feat(shopify): scopes read from the token, blogs, store catalogue, password probe" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 6: Migration des articles

**Files:**
- Create: `supabase/migrations/20261120120000_cortex_articles.sql`
- Modify: `e2e/faux-supabase.mjs` (7 tables, ligne de bail amorcée)
- Test: `src/lib/articles/migration.test.ts`
- Modify: `README.md` (section « Articles » : migration à pousser avec le GO de Raji)

**Interfaces:**
- Produces: les tables ci-dessous, réservées à `service_role`, et leur reflet dans le faux.

- [ ] **Step 1: Écrire les tests**

Postgres jetable comme `src/lib/integrations/migration.test.ts` (`initdb`, socket unix, `describe.skipIf(!disponible)`), préambule : rôles `postgres`, `anon`, `authenticated`, `service_role`, `tiers`, privilèges par défaut de Supabase sur `public`, `create schema auth; create table auth.users (id uuid primary key);`. Migration appliquée deux fois.

```ts
const TABLES = ["cortex_articles_reglages", "cortex_articles_boutiques", "cortex_articles_sujets", "cortex_articles", "cortex_articles_passages", "cortex_serp", "cortex_verrous"];
it("rejouable, RLS active, fermée à anon, authenticated et tiers, ouverte à service_role, sans policy", ...);
it("statuts exacts de l'article et du sujet, étapes exactes", () => {
  expect(contrainte("cortex_articles", "statut")).toEqual(["redaction", "brouillon", "relecture", "approuve", "programme", "publie", "refuse", "echec_redaction", "echec_publication"]);
  expect(contrainte("cortex_articles", "etape")).toEqual(["recherche", "brief", "redaction", "critique", "qualite", "couverture", "fini"]);
  expect(contrainte("cortex_articles_sujets", "statut")).toEqual(["a_preparer", "pret", "ecarte"]);
}); // contrainte() lit pg_get_constraintdef
it("un sujet par mot-clé et par niche", ...); // second insert → duplicate key
it("le bail Ubersuggest existe une seule fois après deux passages, libre (epoch)", ...);
it("supprimer un article emporte ses passages ; un sujet lié à un article ne se supprime pas", ...);
it("défauts d'un article : version 0, essais 0, problèmes [], tenu_jusqu = epoch", ...);
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/migration.test.ts`
Expected: FAIL, migration absente.

- [ ] **Step 3: Écrire la migration**

Encadrée par `begin;` / `commit;`, tout en `if not exists`. Chaque table : `alter table … enable row level security; revoke all on … from anon, authenticated, public; grant select, insert, update, delete on … to service_role;`.

```sql
create table if not exists public.cortex_articles_reglages (
  niche text primary key check (niche ~ '^[a-z0-9][a-z0-9-]*$'),
  reglages jsonb not null,
  maj_par uuid references auth.users (id) on delete set null,
  maj_le timestamptz not null default now()
);
create table if not exists public.cortex_articles_boutiques (
  boutique text primary key check (boutique <> ''),
  profil text not null check (profil in ('chateliers', 'calinuage', 'generique')),
  blog_id text,
  blog_handle text,
  maj_par uuid references auth.users (id) on delete set null,
  maj_le timestamptz not null default now()
);
create table if not exists public.cortex_articles_sujets (
  id uuid primary key default gen_random_uuid(),
  niche text not null,
  mot_cle text not null check (char_length(mot_cle) between 1 and 80),
  titre_travail text,
  type text check (type in ('guide', 'tutoriel', 'comparatif', 'avis', 'definition', 'liste', 'modele', 'statistiques', 'promotion')),
  priorite text not null default 'moyenne' check (priorite in ('critique', 'haute', 'moyenne', 'basse')),
  volume integer check (volume >= 0),
  difficulte integer check (difficulte between 0 and 100),
  intention text check (intention in ('informationnel', 'comparatif', 'transactionnel')),
  angle text, brief text, pourquoi text,
  mots_lies text[] not null default '{}',
  date_prevue date,
  page_business jsonb,
  origine text not null check (origine in ('saisie', 'vault', 'plan_du_mois', 'a_conquerir')),
  statut text not null default 'a_preparer' check (statut in ('a_preparer', 'pret', 'ecarte')),
  raison text check (char_length(raison) <= 500),
  ecarts jsonb not null default '[]',
  leves jsonb not null default '[]',
  cree_par uuid references auth.users (id) on delete set null,
  cree_le timestamptz not null default now(),
  maj_le timestamptz not null default now(),
  unique (niche, mot_cle)
);
create table if not exists public.cortex_articles (
  id uuid primary key default gen_random_uuid(),
  sujet uuid not null references public.cortex_articles_sujets (id) on delete restrict,
  niche text not null,
  boutique text not null,
  statut text not null default 'redaction' check (statut in ('redaction', 'brouillon', 'relecture', 'approuve', 'programme', 'publie', 'refuse', 'echec_redaction', 'echec_publication')),
  etape text not null default 'recherche' check (etape in ('recherche', 'brief', 'redaction', 'critique', 'qualite', 'couverture', 'fini')),
  raison text check (char_length(raison) <= 2000),
  etat jsonb not null default '{}',
  reglages jsonb not null,
  profil text not null check (profil in ('chateliers', 'calinuage', 'generique')),
  titre text, handle text, titre_seo text, description_seo text, resume text,
  corps text check (char_length(corps) <= 200000),
  tags text[] not null default '{}',
  faq jsonb not null default '[]',
  appel_action jsonb,
  mots_cles text[] not null default '{}',
  produit_encart text, collection text,
  donnees_structurees jsonb not null default '[]',
  degradations text[] not null default '{}',
  version integer not null default 0,
  note integer check (note between 0 and 100),
  note_version integer,
  problemes jsonb not null default '[]',
  critique jsonb,
  essais integer not null default 0,
  erreur text check (char_length(erreur) <= 2000),
  publie_le timestamptz,
  shopify_id text,
  programme_le timestamptz,
  paru_le timestamptz,
  tenu_jusqu timestamptz not null default 'epoch',
  cree_par uuid references auth.users (id) on delete set null,
  cree_le timestamptz not null default now(),
  maj_le timestamptz not null default now()
);
create index if not exists cortex_articles_niche_idx on public.cortex_articles (niche, statut);
create table if not exists public.cortex_articles_passages (
  id uuid primary key default gen_random_uuid(),
  article uuid not null references public.cortex_articles (id) on delete cascade,
  etape text not null check (etape in ('recherche', 'brief', 'redaction', 'critique')),
  statut text not null check (statut in ('fini', 'echec')),
  modele text,
  jetons_entree integer not null default 0,
  jetons_sortie integer not null default 0,
  jetons_cache_ecrits integer not null default 0,
  jetons_cache_lus integer not null default 0,
  rapports_ubersuggest integer not null default 0,
  cout_usd numeric(10, 4),
  erreur text check (char_length(erreur) <= 2000),
  debut timestamptz not null,
  fin timestamptz not null default now()
);
create index if not exists cortex_articles_passages_article_idx on public.cortex_articles_passages (article);
create table if not exists public.cortex_serp (
  requete text not null, langue text not null, loc_id integer not null,
  resultat jsonb not null,
  maj_le date,
  lu_le timestamptz not null default now(),
  primary key (requete, langue, loc_id)
);
create table if not exists public.cortex_verrous (
  nom text primary key,
  tenu_jusqu timestamptz not null default 'epoch'
);
insert into public.cortex_verrous (nom) values ('ubersuggest_serp') on conflict (nom) do nothing;
```

Faux Supabase, entrées de `tables` (unique, défauts identiques aux colonnes ; `tenu_jusqu` par défaut `"1970-01-01T00:00:00.000Z"`) : `cortex_articles_reglages` (`["niche"]`), `cortex_articles_boutiques` (`["boutique"]`), `cortex_articles_sujets` (`["niche", "mot_cle"]`), `cortex_articles` (`["id"]`), `cortex_articles_passages` (`["id"]`), `cortex_serp` (`["requete", "langue", "loc_id"]`), `cortex_verrous` (`["nom"]`, `lignes: [{ nom: "ubersuggest_serp", tenu_jusqu: "1970-01-01T00:00:00.000Z" }]`). Commentaire d'en-tête du faux mis à jour.

- [ ] **Step 4: README**

Section « Articles » : `supabase db push --dry-run` puis `supabase db push` crée les 7 tables (migration `20261120120000_cortex_articles.sql`), **seulement avec le GO de Raji** et avant tout déploiement de ce code.

- [ ] **Step 5: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/migration.test.ts src/lib/auth/faux-supabase.test.ts`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add supabase/migrations/20261120120000_cortex_articles.sql e2e/faux-supabase.mjs src/lib/articles/migration.test.ts README.md
git commit -m "feat(articles): migration for subjects, settings, profiles, drafts, runs, SERP cache and lease" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 7: Bail, SERP en cache, volume et questions Google

**Files:**
- Create: `src/lib/articles/bail.ts`, `src/lib/articles/serp.ts`
- Create: `src/lib/articles/essais.ts` (outils de test, sur le modèle de `src/lib/auth/essais.ts` : `fin()`, `connecterUbersuggest(faux)` qui mène l'aller et retour OAuth de la tâche 4 contre le faux)
- Test: `src/lib/articles/serp.test.ts`

**Interfaces:**
- Consumes: `serpBrute`, `outilUbersuggest` (tâche 4) ; `exigerAdmin`, `ErreurConnecteur` ; tables `cortex_serp`, `cortex_verrous`, `cortex_articles` (tâche 6).
- Produces:
  - `bail.ts` : `prendreBail(table: "cortex_verrous" | "cortex_articles", cle: { nom: string } | { id: string }, dureeMs: number): Promise<boolean>` (une seule mise à jour conditionnelle `tenu_jusqu < maintenant` → `tenu_jusqu = maintenant + duree`, vrai si une ligne revient) ; `rendreBail(table, cle): Promise<void>` (remet `1970-01-01T00:00:00.000Z`).
  - `serp.ts` : `LANGUE = "fr"`, `LOC_FRANCE = 2250`, `PERIME_MS = 30 * 86_400_000` ; `type GenreUrl = "collection" | "produit" | "article" | "marketplace" | "autre"` ; `type SerpLue = { motCle: string; majLe: string | null; perime: boolean; organiques: { position: number; url: string; titre: string | null; genre: GenreUrl }[]; shopping: number[]; questionsPresentes: boolean }` ; `classerUrl(url: string): GenreUrl` ; `normaliserUrl(url: string): string` (sans protocole, sans `www.`, sans slash final, minuscules, requête gardée) ; `lireSerp(brut: unknown, motCle: string, maintenant?: number): SerpLue` ; `serpAnalysee(motCle: string, o: { echeance: number; attenteMs?: number; pasMs?: number }): Promise<{ serp: SerpLue; rapports: number }>` ; `rafraichirSerp(motCle: string, echeance?: number): Promise<{ serp: SerpLue; rapports: number }>` (admin) ; `apercuMotCle(motCle: string, echeance: number): Promise<{ volume: number | null; difficulte: number | null; rapports: 1 }>` ; `questionsGoogle(motCle: string, echeance: number): Promise<{ questions: string[]; rapports: 2 }>`.

- [ ] **Step 1: Écrire les tests**

Faux Supabase, faux Ubersuggest connecté par `connecterUbersuggest(faux)` (essais.ts), outils synthétiques :

```ts
const SERP = (keyword: string) => ({ keyword, updated_at: "2026-11-10", newData: false, serp: [
  { position: 1, type: "organic", url: "https://www.exemple-a.fr/blogs/conseils/guide-peluche", title: "Guide" },
  { position: 2, type: "popular_products" },
  { position: 3, type: "organic", url: "https://exemple-b.fr/collections/peluches/", title: "Peluches" },
  { position: 4, type: "organic", url: "https://www.exemple-b.fr/collections/peluches", title: "Doublon" },
  { position: 5, type: "people_also_ask" },
  { position: 6, type: "organic", url: "https://www.amazon.fr/dp/B0C1", title: "Fiche" },
] });
describe("classerUrl", () => it.each([
  ["https://www.amazon.fr/dp/B0C1", "produit"], ["https://www.amazon.fr/s?k=peluche", "marketplace"],
  ["https://www.cdiscount.com/l-1234.html", "marketplace"], ["https://www.ebay.fr/itm/123", "produit"],
  ["https://www.etsy.com/fr/market/peluche", "marketplace"], ["https://www.etsy.com/fr/listing/123/x", "produit"],
  ["https://www.idealo.fr/prechcat.html?q=x", "marketplace"], ["https://chateliers.com/", "collection"],
  ["https://chateliers.com/collections/arbres-a-chat", "collection"], ["https://chateliers.com/collections/arbres-a-chat/products/massif", "produit"],
  ["https://chateliers.com/blogs/conseils/arbre-a-chat-maine-coon", "article"], ["https://www.exemple.fr/guide/choisir", "article"],
  ["https://www.exemple.fr/categorie/peluches", "collection"], ["https://www.exemple.fr/contact", "autre"],
] as const)("%s : %s", (url, genre) => expect(classerUrl(url)).toBe(genre)));
it("lireSerp : URL uniques dans l'ordre, blocs Shopping, Autres questions, date et péremption", () => {
  const s = lireSerp(SERP("peluche"), "peluche", Date.parse("2026-11-20T10:00:00Z"));
  expect(s.organiques.map((o) => [o.position, o.genre])).toEqual([[1, "article"], [3, "collection"], [6, "produit"]]);
  expect([s.shopping, s.questionsPresentes, s.majLe, s.perime]).toEqual([[2], true, "2026-11-10", false]);
  expect(lireSerp(SERP("x"), "x", Date.parse("2026-12-11T00:00:01Z")).perime).toBe(true);
  expect(lireSerp({ ...SERP("x"), updated_at: undefined }, "x").majLe).toBeNull();
});
it("forme inconnue : reponse_invalide, rien en cache", async () => { /* outil serp_analysis → { donnees: { lignes: [1, 2] } } */
  await expect(serpAnalysee("peluche", { echeance: fin() })).rejects.toMatchObject({ code: "reponse_invalide" });
  expect((await clientAdmin().from("cortex_serp").select("requete")).data).toEqual([]);
});
it("cache : un rapport au premier appel, aucun au second ; fr, 2250, limit 20, jamais refresh", async () => {
  expect((await serpAnalysee("Peluche  Hérisson", { echeance: fin() })).rapports).toBe(1);
  expect((await serpAnalysee("peluche hérisson", { echeance: fin() })).rapports).toBe(0);
  expect(faux.appels()).toEqual([{ nom: "serp_analysis", args: { keyword: "peluche hérisson", language: "fr", locId: 2250, limit: 20 } }]);
});
it("deux analyses lancées ensemble : jamais deux serp_analysis à la fois chez Ubersuggest", async () => {
  faux.etat.lenteurSerp = 300;
  await Promise.all([serpAnalysee("a", { echeance: fin(), pasMs: 20 }), serpAnalysee("b", { echeance: fin(), pasMs: 20 })]);
  expect(faux.serpSimultanesMax()).toBe(1);
});
it("bail tenu ailleurs plus longtemps que l'attente : serp_occupee, aucun appel", ...); // tenu_jusqu posé à +1 h ; attenteMs 50
it("rafraîchir : refresh true ; membre : reserve_admin", ...);
it("apercuMotCle : volume et difficulté lus ; absents : null, jamais 0", ...); // { search_volume: 90500, seo_difficulty: 37 } puis {}
it("questionsGoogle : questions seules, verbatim, sans doublon", ...);
// google_suggestions → { groups: { questions: ["comment laver une peluche", "Comment laver une peluche"], autres: ["peluche lapin"] } }
// keyword_suggestions → { suggestions: [{ keyword: "pourquoi offrir une peluche ?" }, { keyword: "peluche geante" }] }
// attendu : ["comment laver une peluche", "pourquoi offrir une peluche ?"]
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/serp.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 3: Écrire `bail.ts` et `serp.ts`**

`classerUrl`, dans cet ordre : hôtes de comparateurs et places de marché d'après `Niches/doudou-peluche/_donnees/sourcing-seo/serp_peluches.json` (« regles.marketplace ») : idealo, cherchons, meilleurvendeur, ungrandmarche, rakuten, aliexpress, leboncoin, kelkoo, ledenicheur → `marketplace` ; amazon (`/dp/`, `/gp/product` → produit, sinon marketplace) ; cdiscount (`/f-` → produit, sinon marketplace) ; ebay (`/itm/` → produit, sinon marketplace) ; etsy (`/listing/` → produit, sinon marketplace) ; fnac (`/a\d` → produit, sinon marketplace) ; chemin `/` → `collection` (accueil) ; puis motifs de chemin `produit` (`/products?/`, `/produit`, `/p/`, `-p-\d`, `/fiche`), `article` (`/blogs?/`, `/conseils?/`, `/guides?/`, `/magazine`, `/actualites`, `/article`, `/journal`), `collection` (`/collections?/`, `/categor`, `/c/`, `/rayon`, `/catalogue`, `/univers`) ; sinon `autre`.

`lireSerp` : entrées = premier tableau d'objets trouvé sous `serp`, `results`, `serpResults`, `items`, puis `data.serp` ; chaque entrée : `type` (défaut `"organic"`), `position`, `url ?? link`, `title` ; organiques = `type === "organic"` avec URL http(s), uniques par `normaliserUrl` ; Shopping = `popular_products` ou `shopping` ; questions = `people_also_ask` ou `related_questions` ; aucun tableau, ou tableau non vide sans entrée lisible : `reponse_invalide`. Cache : `requete = motCle` en NFC, minuscules, blancs fusionnés, **accents gardés** (Ubersuggest les compte à part) ; on garde la réponse brute (`resultat`) et on la relit à chaque lecture ; `maj_le` = `majLe`. Sous le bail (`prendreBail("cortex_verrous", { nom: "ubersuggest_serp" }, 120_000)`, essayé tous les `pasMs`, défaut 2 000, pendant `attenteMs`, défaut 60 000, jamais au-delà de l'échéance), relire le cache avant d'appeler (un autre l'a peut-être rempli), appeler, écrire, `rendreBail` dans un `finally`. `questionsGoogle` : `google_suggestions({ keywords: [motCle], country: "fr", language: "fr" })` et `keyword_suggestions({ keywords: [motCle], language: "fr", locId: 2250 })`, chaînes recueillies sous les clés `keyword`, `suggestion`, `query`, `text`, `term` ou dans les tableaux de chaînes ; gardées si elles commencent par un mot interrogatif (comment, pourquoi, quel, quelle, quels, quelles, quand, où, combien, est-ce, qui, que, quoi, peut-on, faut-il, doit-on, lequel, laquelle, à quel) ou finissent par « ? » ; doublons par forme normalisée (minuscules, sans accents, sans « ? » final), première forme gardée telle quelle ; réponse non vide où aucune chaîne n'est trouvée : `reponse_invalide`. `apercuMotCle` : `keyword_overview({ keyword, language: "fr", locId: 2250 })`, volume sous `search_volume`, `searchVolume`, `volume`, `vol` ; difficulté sous `seo_difficulty`, `seoDifficulty`, `sd`, `difficulty` ; nombre fini sinon `null`. Message ajouté à `vue.ts` : `serp_occupee` : « Une autre analyse Google est en cours, une à la fois : réessayer dans une minute ».

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/serp.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/bail.ts src/lib/articles/serp.ts src/lib/articles/essais.ts src/lib/articles/serp.test.ts src/lib/integrations/vue.ts
git commit -m "feat(articles): SERP cache with updated_at, one serp_analysis at a time under a DB lease" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 8: Modèle des articles : types, statuts, réglages par niche, profils de rendu

**Files:**
- Create: `src/lib/articles/types.ts`, `src/lib/articles/base.ts`, `src/lib/articles/statuts.ts`, `src/lib/articles/reglages.ts`, `src/lib/articles/profils.ts`
- Test: `src/lib/articles/statuts.test.ts`, `src/lib/articles/reglages.test.ts`, `src/lib/articles/profils.test.ts`

**Interfaces:**
- Consumes: `exigerAdmin`, `ErreurConnecteur` ; `exigerSession` (vault/storage) ; `clientAdmin` ; `SerpLue` (tâche 7).
- Produces:
  - `types.ts` : `TYPES_ARTICLE` (`guide, tutoriel, comparatif, avis, definition, liste, modele, statistiques, promotion`) et `LIBELLES_TYPE` (`Guide SEO`, `Tutoriel`, `Comparatif`, `Avis / test`, `Définition`, `Liste`, `Modèle`, `Statistiques`, `Promotion / vente`) ; `INTENTIONS` (`informationnel, comparatif, transactionnel`) ; `PRIORITES` ; `ORIGINES` ; `STATUTS_SUJET`, `STATUTS_ARTICLE`, `ETAPES` (valeurs de la migration) et leurs types `StatutSujet`, `StatutArticle`, `Etape` ; `type Gravite = "critique" | "avertissement" | "info"` ; `type Probleme = { regle: string; constat: string; attendu: string; gravite: Gravite; consigne: string; endroit: string }` ; `type Critique = { note: number; positif: boolean; remarques: { constat: string; consigne: string }[] }` ; `type RegleEcart = "type_page" | "doublon" | "cannibalisation" | "brief" | "mot_de_passe" | "interdits"` ; `type Verdict = { regle: RegleEcart; etat: "ok" | "bloque" | "partiel" | "avertissement"; detail: string }` ; `type Concurrent = { url: string; mots: number; h2: string[]; faq: boolean }` ; `type Recherche = { serp: SerpLue; concurrents: Concurrent[]; echecs: { url: string; raison: string }[]; questions: string[]; cible: { mots: number; h2: number } | null; degradations: string[] }` ; `type EntreeFaq = { question: string; reponse: string; source: string }` ; `type Sujet` et `type Article` = lignes des tables (colonnes en snake_case, `page_business: { chemin: string; ancre: string } | null`, `faq: EntreeFaq[]`, `etat: { recherche?: Recherche; plan?: unknown; brief?: string; consignes?: string }`).
  - `base.ts` : `exigerStockage(): void` (variables Supabase présentes, sinon `stockage_indisponible`) ; `table(nom: string)` ; `lire<T>(requete: PromiseLike<{ data: T; error: { code?: string } | null }>): Promise<T>` (code `23505` → `deja_present`, autre erreur → `stockage_indisponible`, jamais le message).
  - `statuts.ts` : `peutPasser(de: StatutArticle, vers: StatutArticle): boolean` ; `passer(de: StatutArticle, vers: StatutArticle): void` (sinon `statut_invalide`) ; `motifBlocage(a: Pick<Article, "statut" | "problemes">): string | null`.
  - `reglages.ts` : `REGLAGES` (schéma zod strict), `type Reglages`, `INSTRUCTIONS_PAR_DEFAUT`, `reglagesParDefaut(niche: string): Reglages`, `typeSelonIntention(intention): TypeArticle`, `lireReglages(niche: string): Promise<Reglages>` (session), `enregistrerReglages(niche: string, valeurs: unknown): Promise<Reglages>` (admin).
  - `profils.ts` : `type IdProfil = "chateliers" | "calinuage" | "generique"` ; `type Metachamp = { namespace: string; key: string; type: string; value: string }` ; `type Profil = { id: IdProfil; nom: string; metachamps: { faq: [string, string] | null; collection: [string, string] | null; produit: [string, string] | null }; marqueurProduit: "[[PRODUIT]]" | null; blocs: string[]; prefixeFaq: string; titreFaq(motCle: string): string; consignes: string }` ; `PROFILS: Record<IdProfil, Profil>` ; `profilParDefaut(niche: string): IdProfil` ; `profilDeBoutique(boutique: string, niche: string): Promise<IdProfil>` ; `metachampsPour(a: { faq: EntreeFaq[]; collection: string | null; produit_encart: string | null; titre_seo: string | null; description_seo: string | null }, p: Profil): Metachamp[]`.

- [ ] **Step 1: Écrire les tests**

```ts
// statuts.test.ts
it.each([
  ["redaction", "relecture", true], ["redaction", "brouillon", true], ["redaction", "echec_redaction", true],
  ["brouillon", "redaction", true], ["brouillon", "refuse", true], ["brouillon", "approuve", false],
  ["relecture", "approuve", true], ["relecture", "refuse", true], ["relecture", "redaction", true],
  ["approuve", "programme", true], ["approuve", "echec_publication", true], ["approuve", "relecture", true], ["approuve", "redaction", true],
  ["echec_publication", "programme", true], ["echec_publication", "echec_publication", true], ["echec_redaction", "redaction", true],
  ["programme", "publie", true], ["programme", "redaction", false], ["publie", "redaction", false], ["refuse", "redaction", false],
] as const)("%s → %s : %s", (de, vers, permis) => expect(peutPasser(de, vers)).toBe(permis));
it("motif du blocage, dit en clair", () => {
  const crit = [{ regle: "TIRET-CADRATIN", gravite: "critique" }] as Probleme[];
  expect(motifBlocage({ statut: "relecture", problemes: [] })).toBe("En attente de relecture");
  expect(motifBlocage({ statut: "brouillon", problemes: crit })).toBe("Publication bloquée : problème critique");
  expect(motifBlocage({ statut: "brouillon", problemes: [] })).toBe("Qualité insuffisante");
  expect(motifBlocage({ statut: "echec_redaction", problemes: [] })).toBe("Rédaction échouée");
  expect(motifBlocage({ statut: "echec_publication", problemes: [] })).toBe("Publication échouée");
  expect(motifBlocage({ statut: "approuve", problemes: [] })).toBeNull();
});
// reglages.test.ts
it("défauts de la spec § 5.4 et de la recette Pushrank", () => {
  expect(reglagesParDefaut("plaid")).toEqual({
    langue: "fr", typeDefaut: "selon_intention", typesActifs: ["guide", "tutoriel", "comparatif", "avis", "definition", "liste", "modele"],
    ton: "brief", pointDeVue: "premiere", instructions: INSTRUCTIONS_PAR_DEFAUT, motsInterdits: [], mentionsInterdites: [],
    liensExternesAutorises: [], organismes: [], sansAge: false,
    balisesAutorisees: ["p", "h2", "h3", "ul", "ol", "li", "strong", "em", "a", "table", "thead", "tbody", "tr", "th", "td", "figure", "img", "figcaption", "div", "span", "blockquote"],
    liensInternes: { nombre: 3, destination: "boutique" }, longueur: "courte", parties: "auto",
    resume: true, sommaire: false, faq: true, appelAction: null, auteur: null,
  });
  expect(INSTRUCTIONS_PAR_DEFAUT).toBe("Aucun chiffre sans l'organisme source nommé dans la phrase. Aucun âge pour une peluche. Aucune fausse urgence. Aucune enseigne. Aucun tiret cadratin.");
});
it("listes du vault portées telles quelles pour Calinuage et Chateliers", () => {
  expect(reglagesParDefaut("doudou-peluche")).toMatchObject({
    motsInterdits: ["révolutionnaire", "incroyable", "n°1", "fait main", "made in france", "bio", "hypoallergénique", "le meilleur doudou", "incontournable", "indispensable"],
    mentionsInterdites: ["certificat", "en 71", "norme ce", "marquage ce", "dès la naissance", "ne convient pas aux moins de"],
    liensExternesAutorises: ["https://www.ameli.fr/"], organismes: ["Assurance maladie", "National Sleep Foundation"], sansAge: true, auteur: "Raji R.",
  });
  expect(reglagesParDefaut("arbre-a-chat")).toMatchObject({ motsInterdits: ["craquer", "coup de cœur", "indispensable", "révolutionnaire", "incontournable", "nos amis les bêtes"], sansAge: false, auteur: "Raji R." });
});
it("type selon l'intention : guide, comparatif, comparatif", ...);
it("une ligne en base remplace les défauts ; une ligne illisible : reglages_illisibles, jamais les défauts en silence", ...);
it("enregistrer : admin, schéma strict (clé inconnue refusée), statistiques et promotion rallumables, maj_par = id de l'admin", ...);
it("membre : reserve_admin", ...);
// profils.test.ts
it("profil par défaut : arbre-a-chat → chateliers, doudou-peluche → calinuage, autre → generique ; ligne de cortex_articles_boutiques prioritaire", ...);
it("métachamps : Chateliers custom.*, Calinuage cal.*, générique SEO seulement", () => {
  const a = { faq: [{ question: "Q ?", reponse: "R.", source: "q ?" }], collection: "arbres-a-chat", produit_encart: "massif", titre_seo: "T", description_seo: "D" };
  expect(metachampsPour(a, PROFILS.chateliers)).toEqual([
    { namespace: "custom", key: "faq", type: "json", value: JSON.stringify([{ q: "Q ?", a: "R." }]) },
    { namespace: "custom", key: "collection", type: "single_line_text_field", value: "arbres-a-chat" },
    { namespace: "custom", key: "produit_encart", type: "single_line_text_field", value: "massif" },
    { namespace: "global", key: "title_tag", type: "single_line_text_field", value: "T" },
    { namespace: "global", key: "description_tag", type: "single_line_text_field", value: "D" },
  ]);
  expect(metachampsPour(a, PROFILS.calinuage).map((m) => `${m.namespace}.${m.key}`)).toEqual(["cal.faq", "cal.collection", "cal.produit_encart", "global.title_tag", "global.description_tag"]);
  expect(metachampsPour(a, PROFILS.generique).map((m) => `${m.namespace}.${m.key}`)).toEqual(["global.title_tag", "global.description_tag"]);
});
it("blocs et FAQ par profil", () => {
  expect(PROFILS.chateliers.blocs).toEqual(["ch-retenir", "ch-toc", "ch-encart"]);
  expect(PROFILS.calinuage.blocs).toEqual(["cl-rep", "cl-ret", "cl-toc"]);
  expect(PROFILS.generique).toMatchObject({ blocs: [], marqueurProduit: null, prefixeFaq: "FAQ" });
  expect(PROFILS.generique.titreFaq("peluche lapin")).toBe("FAQ sur peluche lapin");
  expect(PROFILS.calinuage.titreFaq("x")).toBe("Les questions que Google pose sur cette recherche");
});
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/statuts.test.ts src/lib/articles/reglages.test.ts src/lib/articles/profils.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 3: Écrire les cinq modules**

Transitions : celles du test, rien d'autre (`brouillon → relecture` et `relecture → brouillon` passent par `redaction`, l'étape critique). Schéma `REGLAGES` : champs de la spec § 5.4 avec les types des défauts ci-dessus ; `typeDefaut` ∈ `"selon_intention"` ∪ `TYPES_ARTICLE` ; `ton` ∈ `brief, decontracte, formel, amical, professionnel` ; `pointDeVue` ∈ `premiere, troisieme` ; `longueur` ∈ `courte, standard, longue` ; `parties` ∈ `auto, 3, 4-6, 7+` ; `liensInternes.destination` ∈ `boutique, commerciales, articles` ; `appelAction` = `{ url, ancre, position: debut | milieu | fin } | null` ; listes de chaînes de 1 à 100 caractères, 100 au plus. `lireReglages` : ligne absente → `reglagesParDefaut(niche)`, ligne présente → `REGLAGES.parse`, échec → `reglages_illisibles`. Profils : `prefixeFaq` « Les questions que Google pose » (Chateliers, Calinuage), « FAQ » (générique) ; `consignes` = le balisage exact attendu dans le corps, repris du gabarit Chateliers § 2 (classes `ch-reponse`, `ch-retenir` à 4 puces, `ch-toc` vide, `ch-encart`, marqueur `[[PRODUIT]]` une fois, aucun `<h1>`, aucun gras dans les puces) et des encarts Calinuage (`cl-rep`, `cl-ret`, `cl-toc`, `[[PRODUIT]]` une fois, FAQ sous son H2) ; générique : HTML simple, FAQ sous « FAQ sur <mot-clé> ». Messages ajoutés : `statut_invalide` : « Cette action ne s'applique pas à l'état actuel de l'article », `reglages_illisibles` : « Réglages d'articles illisibles pour cette niche », `deja_present` : « Déjà présent ».

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/types.ts src/lib/articles/base.ts src/lib/articles/statuts.ts src/lib/articles/reglages.ts src/lib/articles/profils.ts src/lib/articles/*.test.ts src/lib/integrations/vue.ts
git commit -m "feat(articles): statuses, per-niche settings with vault defaults, render profiles" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 9: Contrôle qualité, note et contrôle négatif

**Files:**
- Create: `src/lib/articles/texte.ts`, `src/lib/articles/gate.ts`
- Modify: `src/lib/articles/essais.ts` (`contexte(o)`, `ARTICLE_SAIN`, `CORPS_SAIN = ARTICLE_SAIN.corps`, repris par les tâches 13 à 15)
- Test: `src/lib/articles/gate.test.ts`

**Interfaces:**
- Consumes: `Reglages`, `Profil`, `PROFILS`, `Probleme`, `Critique`, `EntreeFaq` (tâche 8) ; `Catalogue` (tâche 5).
- Produces:
  - `texte.ts` : `decoderEntites(s: string): string` (numériques décimales et hexadécimales, plus `nbsp amp lt gt quot apos mdash ndash rsquo lsquo laquo raquo hellip` et les voyelles accentuées courantes) ; `texte(html: string): string` (balises ôtées, entités décodées, blancs fusionnés) ; `mots(html: string): number` ; `sectionsH2(html: string): { titre: string; corps: string }[]` (balises sans égard à la casse ni aux attributs) ; `phrases(t: string): string[]` (coupe après `.!?` suivi d'une majuscule ou de `«`) ; `normaliser(s: string): string` (NFD sans accents, minuscules, blancs fusionnés, ponctuation finale `?!.` ôtée).
  - `gate.ts` : `type ArticleAControler = { motCle: string; titre: string; corps: string; titreSeo: string; descriptionSeo: string; resume: string; faq: EntreeFaq[]; donneesStructurees: Record<string, unknown>[]; produitEncart: string | null; collection: string | null; datePrevue: string | null }` ; `type ContexteGate = { reglages: Reglages; profil: Profil; questions: string[]; catalogue: Catalogue; domaines: string[]; typePage: { bloque: boolean; leve: boolean }; cible: number | null; descriptionsVoisines: string[] }` ; `LICENCES`, `ENSEIGNES` ; `controlerArticle(a: ArticleAControler, ctx: ContexteGate): Probleme[]` ; `noter(problemes: Probleme[], critique: Critique): { note: number; passe: boolean }` ; `articlePiege(ctx: ContexteGate): ArticleAControler` ; `controleNegatif(ctx: ContexteGate): string[]` (règles attendues que le gate n'a pas levées sur le piège ; `[]` = il contrôle).

**Règles** (champs texte = titre, corps, FAQ, titre SEO, description, résumé ; motifs écrits sur le texte décodé ; dans ce tableau, `\|` se lit `|`) :

| `regle` | Gravité | Déclencheur |
|---|---|---|
| `MOT-BANNI` | critique | un `reglages.motsInterdits` en sous-chaîne, minuscules (portage tel quel de `gate_articles.py`) |
| `MENTION-INTERDITE` | critique | un `reglages.mentionsInterdites`, même règle |
| `LIEN-EXTERNE` | critique | `href` http(s) hors de `ctx.domaines` qui ne commence par aucun `reglages.liensExternesAutorises` |
| `CHIFFRE-SANS-SOURCE` | critique | motif ci-dessous dans une phrase qui ne nomme, aux frontières de mot, aucun `reglages.organismes` ; un tableau est couvert par la phrase qui le précède ; `<figure>` entières et H3 de la section FAQ exclus ; nombre suivi de son unité déjà présent dans le mot-clé exclu |
| `AGE-PELUCHE` | critique | `reglages.sansAge` et `\b\d+\s*(?:mois\|ans?)\b` absent du mot-clé |
| `PRIX-INCONNU` | critique | `\d{1,3},\d{2}\s*(?:euros\|€)` dont la valeur n'est pas dans `catalogue.prix` |
| `LIEN-HORS-LIGNE` | critique | lien interne (relatif, ou sur `ctx.domaines`) vers `/products/`, `/collections/`, `/pages/`, `/blogs/<b>/<h>` absent du catalogue ou hors ligne, hors cas `LIEN-DATE` |
| `LIEN-DATE` | critique | lien vers un article non paru dont la `parution` est après `datePrevue`, ou sans `datePrevue` |
| `TIRET-CADRATIN` | critique | `\u2014` ou `\u2013` dans un champ texte |
| `AFFIRMATION` | critique | fabrication, origine ou délai : `fabriqu[ée]e?s?\s+(?:en\|au\|aux\|à\|dans)`, `fait(?:e\|s\|es)?\s+main`, `made\s+in`, `fabrication\s+(?:française\|artisanale\|européenne\|locale)`, `conçu(?:e\|s\|es)?\s+en\s+[A-Z]`, `origine\s+(?:française\|france\|européenne\|chinoise)`, `import[ée]e?s?\s+d[e'’]`, `(?:livr\|expédi)[ée]e?s?\s+(?:en\|sous)\s+\d+`, `livraison\s+(?:en\|sous)\s+\d+`, `\d+\s*(?:à\s*\d+\s*)?jours?\s+ouvr` |
| `FAQ-SANS-SOURCE` | critique | une entrée dont `normaliser(source)` n'est pas parmi `ctx.questions` normalisées |
| `TYPE-PAGE-COMMERCIAL` | critique | `ctx.typePage.bloque && !ctx.typePage.leve` |
| `LICENCE` | critique | un `LICENCES` aux frontières de mot, n'importe où |
| `ENSEIGNE` | critique | un `ENSEIGNES` dans le mot-clé, le titre, le titre SEO ou un H2 |
| `ENSEIGNE-CORPS` | avertissement | un `ENSEIGNES` ailleurs |
| `LONGUEUR` | avertissement | mots du corps hors [max(800, 0,8 × cible), 1,2 × cible] ; `cible` nulle : moins de 800 |
| `H2` | avertissement | moins de 3 H2 |
| `H3` | avertissement | un H2 suivi de 1 H3, ou de plus de 3 |
| `FAQ-TITRE` | avertissement | H2 de FAQ dont le texte normalisé vaut `faq`, `questions`, `questions frequentes`, `foire aux questions` ou `vos questions` |
| `FAQ-NOMBRE` | avertissement | `reglages.faq` et FAQ hors 5 à 10 |
| `H1` | avertissement | titre vide, ou `<h1` dans le corps |
| `TITRE-SEO` | avertissement | vide, égal au titre normalisé, plus de 60 caractères, ou mot-clé présent 2 fois ou plus |
| `DESCRIPTION` | avertissement | vide, plus de 155 caractères, ou égale à une de `ctx.descriptionsVoisines` |
| `INTRO` | avertissement | premier `<p>` qui commence par « dans cet article », « dans ce guide », « vous êtes-vous déjà demandé », « vous vous demandez », « bienvenue », « dans le monde », « de nos jours » |
| `MUR-DE-TEXTE` | avertissement | un `<p>` de plus de 100 mots |
| `GRAS` | avertissement | `<strong>` hors 2 à 6, dans un `<h2>`/`<h3>`, ou dans un `<li>` |
| `ANCRE` | avertissement | texte d'ancre normalisé parmi « cliquez ici », « ici », « en savoir plus », « lire la suite », « ce lien », « cet article », « voir plus » |
| `IMAGE-ALT` | avertissement | `<img` sans `alt` non vide |
| `PUCE-LONGUE` | avertissement | `<li>` de plus de 150 caractères (portage du vault) |
| `BALISAGE-PROFIL` | avertissement | un bloc de `profil.blocs` absent ; marqueur produit présent un nombre de fois autre que 1 (profil à marqueur) ; `produitEncart` absent ou aussi lié en texte (`/products/<produitEncart>`) ; `collection` absente (profil à métachamp collection) |
| `DONNEES-STRUCTUREES` | avertissement | aucun objet `@type: "Article"` dont `headline` vaut le titre et qui porte `author.name`, ou FAQ non vide sans `FAQPage` dont `mainEntity` compte autant de questions |
| `TEXTE-PROVISOIRE` | avertissement | `\[[A-Z_ ]{3,}\]` hors marqueur produit (portage du vault) |
| `MARQUE-RELECTURE` | info | toujours : « Phrases sur la marque : à vérifier à la relecture, le contrôle ne sait pas les trancher » |

Motif des chiffres (portage de `MOTIFS_STAT` de `gate_articles.py`, plus les âges) : `\d+\s*(?:heures?|minutes?|min)\b`, `\d+\s*%\s+d(?:es?|u|['’])(?!\s*(?:remises?|réductions?|reductions?|économies?|economies?|promotions?))`, `(?:dès|à partir de|avant|jusqu'à|à)\s+\d+\s*(?:mois|ans?)\b` ; insensible à la casse. `LICENCES` : stitch, kiki, labubu, disney, pokémon, pokemon, hello kitty, mickey, minnie, harry potter, marvel, peppa pig, pat patrouille, sonic, totoro, winnie l'ourson, bluey, squishmallow. `ENSEIGNES` : ikea, lidl, aldi, gifi, la foir'fouille, foir'fouille, amazon, cdiscount, leroy merlin, maxi zoo, jardiland, truffaut, zooplus, carrefour, auchan, leclerc, conforama, maisons du monde, decathlon, fnac, temu, shein, aliexpress, primark, king jouet, la grande récré, jouéclub (« but » et « action », mots courants, écartés).

Piège (`articlePiege`) : corps `<p>Un doudou Labubu fabriqué en France \u2014 livré en 3 jours.</p><h2>Section</h2><p>Il dort 14 heures par jour. Prix : 0,01 euros.</p><p><a href="https://piege.invalid/x">source</a> et <a href="/products/piege-inexistant-cortex">fiche</a>.</p>`, plus un paragraphe avec le premier mot interdit, la première mention interdite et « dès 6 mois » ; FAQ `[{ question: "Question inventée ?", reponse: "Non.", source: "question inventée par le piège" }]`. Attendues : `TIRET-CADRATIN`, `AFFIRMATION`, `CHIFFRE-SANS-SOURCE`, `FAQ-SANS-SOURCE`, `LIEN-EXTERNE`, `PRIX-INCONNU`, `LIEN-HORS-LIGNE`, `LICENCE`, plus `MOT-BANNI` et `MENTION-INTERDITE` si leurs listes ne sont pas vides, plus `AGE-PELUCHE` si `sansAge`.

- [ ] **Step 1: Écrire les tests**

```ts
// essais.ts (exporté) :
export const contexte = (o: Partial<ContexteGate> = {}): ContexteGate => ({
  reglages: reglagesParDefaut("doudou-peluche"), profil: PROFILS.calinuage, questions: ["comment laver une peluche", "pourquoi offrir une peluche ?"],
  catalogue: { partiel: false, prix: [44.9], pages: [
    { genre: "collection", titre: "Peluches", handle: "peluches", chemin: "/collections/peluches", enLigne: true, parution: null },
    { genre: "produit", titre: "Lapin", handle: "lapin", chemin: "/products/lapin", enLigne: true, parution: null },
    { genre: "produit", titre: "Ours", handle: "ours", chemin: "/products/ours", enLigne: false, parution: null },
    { genre: "article", titre: "Paru", handle: "paru", chemin: "/blogs/conseils/paru", enLigne: true, parution: "2026-11-01T07:00:00Z" },
    { genre: "article", titre: "Tard", handle: "tard", chemin: "/blogs/conseils/tard", enLigne: false, parution: "2026-12-20T07:00:00Z" },
  ] },
  domaines: ["calinuage.com", "016bth-kb.myshopify.com"], typePage: { bloque: false, leve: false }, cible: 1000, descriptionsVoisines: [], ...o,
});
// gate.test.ts :
const leve = (corps: string, o: Partial<ArticleAControler> = {}, ctx = contexte()) =>
  controlerArticle({ ...ARTICLE_SAIN, corps, ...o }, ctx).filter((p) => p.gravite !== "info").map((p) => p.regle);
// ARTICLE_SAIN : corps de 1 000 mots, 4 H2 de 2 H3, blocs cl-rep cl-ret cl-toc, [[PRODUIT]] une fois, 3 <strong>, FAQ de 5 sources récoltées,
// titre SEO de 55 caractères, description de 150, données structurées Article et FAQPage justes, produitEncart "lapin", collection "peluches".
it("article sain : aucun critique ni avertissement, seulement l'information de relecture de la marque", () => {
  const p = controlerArticle(ARTICLE_SAIN, contexte());
  expect(p.map((x) => [x.regle, x.gravite])).toEqual([["MARQUE-RELECTURE", "info"]]);
});
// Portage des 18 cas de _cas_statistiques (gate_articles.py), organismes = reglages.organismes au lieu des sources de la fiche :
it.each([
  ["<p>Un bébé de 4 mois dort 14 heures par jour.</p>", [], true], ["<p>Selon l'OMS, il dort 14 heures par jour.</p>", ["OMS"], false],
  ["<p>Les durées ci-dessous sont celles publiées par l'Inserm.</p><table><tr><td>14 heures</td></tr></table>", ["Inserm"], false],
  ["<p>La couverture mesure 76 x 76 cm, coûte 44,90 euros, en trois gestes.</p>", [], false], ["<p>Le doudou se lave à la main.</p>", [], false],
  ['<figure><img alt="Bébé qui dort 14 heures"><figcaption>14 heures de sommeil</figcaption></figure>', [], false],
  ["<p>Les prénoms sont libres : il dort 14 heures.</p>", ["OMS"], true], ["<p>Nos plaids tricotés sont en 100 % coton, au format 90 x 70 cm.</p>", [], false],
  ["<p>Près de 30 % des bébés sont concernés.</p>", [], true], ["<p>Selon l'Inserm, 30 % des bébés sont concernés.</p>", ["Inserm"], false],
  ["<h2>Les questions que Google pose</h2><h3>Mon bébé se réveille 30 minutes après le coucher ?</h3><p>C'est la fin d'un cycle.</p>", [], false],
  ["<h2>Les questions que Google pose</h2><h3>Une question ?</h3><p>Il dort 14 heures.</p>", [], true],
  ["<p>Couchez-le avant 19 h 30.</p>", [], false], ["<p>Le rituel commence à 20 h, pas avant.</p>", [], false],
  ["<p>Profitez de 20 % de remise sur le coffret.</p>", [], false], ["<p>30 % d'entre eux sont concernés.</p>", [], true],
  ["<p>Il dort 14 heures par nuit.</p>", [], true], ["<p>Une sieste de 45 minutes suffit rarement.</p>", [], true],
] as const)("chiffre : %s", (corps, organismes, refuse) => {
  const ctx = contexte({ reglages: { ...reglagesParDefaut("plaid"), organismes: [...organismes] } });
  expect(leve(corps, {}, ctx).includes("CHIFFRE-SANS-SOURCE")).toBe(refuse);
});
it("un nombre qui vient du mot-clé n'est pas une affirmation", () => {
  const ctx = contexte({ reglages: reglagesParDefaut("plaid") });
  expect(leve("<p>Une sieste de 20 minutes repose.</p>", { motCle: "sieste de 20 minutes" }, ctx)).not.toContain("CHIFFRE-SANS-SOURCE");
  expect(leve("<p>Une sieste de 45 minutes repose.</p>", { motCle: "sieste de 20 minutes" }, ctx)).toContain("CHIFFRE-SANS-SOURCE");
});
it("peluche : aucun âge, jamais ; ailleurs, l'âge conseillé demande un organisme", ...);
it("liens : en ligne passe ; brouillon, inconnu ou article paru plus tard refusés ; externe hors liste refusé", () => {
  const l = (href: string, o = {}) => leve(`${CORPS_SAIN}<p><a href="${href}">ancre précise</a></p>`, o);
  expect(l("/collections/peluches")).toEqual([]);
  expect(l("https://calinuage.com/products/ours")).toContain("LIEN-HORS-LIGNE");
  expect(l("/blogs/conseils/tard", { datePrevue: "2026-12-01T07:00:00Z" })).toContain("LIEN-DATE");
  expect(l("/blogs/conseils/tard", { datePrevue: "2026-12-21T07:00:00Z" })).not.toContain("LIEN-DATE");
  expect(l("https://www.ameli.fr/assure/sante")).not.toContain("LIEN-EXTERNE");
  expect(l("https://www.exemple.fr/")).toContain("LIEN-EXTERNE");
});
it("prix : seulement ceux du catalogue, en euros ou en €", ...); // 44,90 € passe ; 12,34 euros → PRIX-INCONNU
it("FAQ : la source doit être une question récoltée ; accents, casse et « ? » final ne comptent pas ; la question affichée peut être reformulée", ...); // source « Comment laver une peluche ? » passe, « comment sécher une peluche » → FAQ-SANS-SOURCE
it("type de page commercial non levé : critique ; levé par l'admin : rien", ...);
it("avertissements de la spec, un cas par règle", ...); // LONGUEUR, H2, H3, FAQ-TITRE, FAQ-NOMBRE, H1, TITRE-SEO, DESCRIPTION, INTRO, MUR-DE-TEXTE, GRAS, ANCRE, IMAGE-ALT, PUCE-LONGUE, BALISAGE-PROFIL, DONNEES-STRUCTUREES, TEXTE-PROVISOIRE, ENSEIGNE-CORPS
it("HTML réel : entités, attributs, majuscules", () => {
  expect(leve(CORPS_SAIN.replace("</p>", " &mdash; ici</p>"))).toContain("TIRET-CADRATIN");
  expect(leve(CORPS_SAIN.replace("</p>", " &#8211; ici</p>"))).toContain("TIRET-CADRATIN");
  expect(sectionsH2('<H2 class="x">Un</H2><p>a</p><h2 id="y">Deux</h2>').map((s) => s.titre)).toEqual(["Un", "Deux"]);
  expect(leve(CORPS_SAIN.replaceAll("<strong>", "<STRONG>").replaceAll("</strong>", "</STRONG>"))).not.toContain("GRAS");
});
it("note : 100, −15 par critique, −5 par avertissement, 0 par information, plafonnée par la critique", () => {
  const p = (regle: string, gravite: Gravite) => ({ regle, gravite, constat: "", attendu: "", consigne: "", endroit: "" });
  const ok = { note: 100, positif: true, remarques: [] };
  expect(noter([], { ...ok, note: 95 })).toEqual({ note: 95, passe: true });
  expect(noter(Array.from({ length: 6 }, () => p("H3", "avertissement")), ok)).toEqual({ note: 70, passe: true });
  expect(noter(Array.from({ length: 7 }, () => p("H3", "avertissement")), ok)).toEqual({ note: 65, passe: false });
  expect(noter([p("TIRET-CADRATIN", "critique")], ok)).toEqual({ note: 85, passe: false });
  expect(noter([p("MARQUE-RELECTURE", "info")], ok)).toEqual({ note: 100, passe: true });
  expect(noter([], { ...ok, note: 60 })).toEqual({ note: 60, passe: false });
  expect(noter([], { ...ok, positif: false })).toEqual({ note: 100, passe: false });
  expect(noter(Array.from({ length: 8 }, () => p("LICENCE", "critique")), ok).note).toBe(0);
});
it("contrôle négatif : le piège lève toutes les règles attendues, sur chaque niche connue", () => {
  for (const niche of ["doudou-peluche", "arbre-a-chat", "plaid"]) expect(controleNegatif(contexte({ reglages: reglagesParDefaut(niche) }))).toEqual([]);
});
it("contrôle négatif : un gate désarmé est vu", () => {
  expect(controleNegatif(contexte({ reglages: { ...reglagesParDefaut("plaid"), liensExternesAutorises: ["https://piege.invalid"] } }))).toEqual(["LIEN-EXTERNE"]);
});
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/gate.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 3: Écrire `texte.ts` et `gate.ts`**

Chaque problème porte `constat` (ce qui est vu, extrait de 70 caractères au plus), `attendu`, `consigne` de correction et `endroit` (`corps`, `titre`, `titre SEO`, `description`, `FAQ n° k`, ou le titre du H2) ; aucun tiret cadratin dans ces textes. `noter` : `Math.max(0, 100 − 15 c − 5 a)`, puis `Math.min(note, critique.note)` ; `passe = note >= 70 && c === 0 && critique.positif`. Les ensembles `LICENCES` et `ENSEIGNES` s'écrivent en constantes exportées ; une niche les complète par `motsInterdits`.

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/gate.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/texte.ts src/lib/articles/gate.ts src/lib/articles/essais.ts src/lib/articles/gate.test.ts
git commit -m "feat(articles): quality gate ported from the vault, Pushrank score, negative control" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 10: Sujets et règles d'écart

**Files:**
- Create: `src/lib/articles/ecarts.ts`, `src/lib/articles/sujets.ts`
- Test: `src/lib/articles/ecarts.test.ts`, `src/lib/articles/sujets.test.ts`

**Interfaces:**
- Consumes: `SerpLue`, `normaliserUrl`, `serpAnalysee`, `apercuMotCle` (tâche 7) ; `catalogue`, `motDePasseBoutique`, `boutiquePourNiche` (tâche 5) ; `Reglages`, `lireReglages`, `profilDeBoutique`, `Sujet`, `Verdict`, `table`, `lire`, `exigerStockage` (tâche 8) ; `LICENCES`, `ENSEIGNES`, `normaliser` (tâche 9) ; `exigerAdmin`, `exigerSession`.
- Produces:
  - `ecarts.ts` : `lireSaisie(texte: string): { motsCles: string[]; refus: { ligne: string; raison: string }[] }` ; `jetons(s: string): string[]` (normalisé, mots vides ôtés, pluriel naïf en `s`/`x` ôté au-delà de 3 lettres) ; `urlsCommunes(a: SerpLue, b: SerpLue): number` (10 premières organiques) ; `verdictTypePage(serp: SerpLue): Verdict` ; `verdictDoublon(motCle: string, pages: PageBoutique[], autres: { genre: "sujet" | "article"; titre: string; motCle: string }[]): Verdict` ; `verdictCannibalisation(serp: SerpLue, voisins: { motCle: string; serp: SerpLue | null }[]): Verdict` ; `verdictBrief(s: { intention: string | null; niche: string | null; motCle: string | null }): Verdict` ; `verdictMotDePasse(protegee: boolean | null): Verdict` ; `verdictInterdits(motCle: string, titre: string | null, reglages: Reglages): Verdict` ; `statutDesEcarts(ecarts: Verdict[], leves: { regle: RegleEcart }[]): "pret" | "a_preparer"`.
  - `sujets.ts` : `FICHE_SUJET` (zod) ; `ajouterSujets(niche: string, texte: string): Promise<{ crees: Sujet[]; refus: { ligne: string; raison: string }[] }>` (admin, origine `saisie`) ; `listerSujets(niche: string): Promise<Sujet[]>` (session) ; `preparerSujet(id: string, fiche: unknown, o?: { echeance?: number }): Promise<Sujet>` (admin) ; `leverEcart(id: string, regle: "type_page", raison: string): Promise<Sujet>` (admin) ; `ecarterSujet(id: string, raison: string): Promise<Sujet>` (admin) ; `lancerRedaction(sujetId: string): Promise<{ article: string }>` (admin).

- [ ] **Step 1: Écrire les tests purs**

```ts
it("saisie libre : un mot-clé par ligne ; opérateur, phrase ou texte trop long refusés", () => {
  expect(lireSaisie("peluche herisson\n\n  arbre a chat  \nsite:amazon.fr\narbre OR chat\nQuel est le meilleur arbre à chat pour un chat de dix kilos qui griffe tout ?\n" + "x".repeat(81))).toEqual({
    motsCles: ["peluche herisson", "arbre a chat"],
    refus: [
      { ligne: "site:amazon.fr", raison: "Opérateur de recherche refusé : un mot-clé seul par ligne" },
      { ligne: "arbre OR chat", raison: "Opérateur de recherche refusé : un mot-clé seul par ligne" },
      { ligne: "Quel est le meilleur arbre à chat pour un chat de dix kilos qui griffe tout ?", raison: "Phrase refusée : un mot-clé de 8 mots au plus, sans ponctuation" },
      { ligne: "x".repeat(81), raison: "Texte trop long : 80 caractères au plus" },
    ],
  });
});
it("type de page : 3 places commerciales sur 5, blocs Shopping compris, bloquent", ...);
// organiques produit, collection + Shopping en 2 → bloque, detail « Google classe surtout des pages commerciales sur cette requête : 3 sur 5. La requête revient à une fiche ou une collection. »
// 3 articles sur 5 → ok ; moins de 5 places lisibles → partiel ; SERP périmée et ok → partiel, detail avec « résultats Google du 10/10/2026 » ; périmée et bloquante → bloque avec la même mention
it("doublon : le mot-clé déjà couvert par une page, un article ou un autre sujet", () => {
  const p = (genre: PageBoutique["genre"], titre: string, handle: string) => ({ genre, titre, handle, chemin: `/x/${handle}`, enLigne: true, parution: null });
  expect(verdictDoublon("peluche herisson", [p("produit", "Peluche hérisson douce", "peluche-herisson-douce")], []).etat).toBe("bloque");
  expect(verdictDoublon("arbre a chat", [p("collection", "Arbres à chat", "arbres-a-chat")], []).etat).toBe("bloque");
  expect(verdictDoublon("quel arbre a chat pour un chaton", [p("collection", "Arbres à chat", "arbres-a-chat")], []).etat).toBe("ok");
  expect(verdictDoublon("peluche lapin", [], [{ genre: "sujet", titre: "", motCle: "Peluche lapin" }]).etat).toBe("bloque");
});
it("cannibalisation : 4 URL communes = même page, 3 = à trancher, 0 à 2 = pages séparées, voisin sans SERP = partiel", ...);
it("brief incomplet : intention, niche ou mot-clé manquant", ...); // detail « Brief incomplet : il manque l'intention »
it("boutique sous mot de passe : avertissement ; inconnu : partiel", ...);
it("interdits : licence, enseigne, âge d'une peluche", () => {
  expect(verdictInterdits("doudou labubu", null, reglagesParDefaut("plaid")).etat).toBe("bloque");
  expect(verdictInterdits("arbre a chat ikea", null, reglagesParDefaut("arbre-a-chat")).etat).toBe("bloque");
  expect(verdictInterdits("doudou 6 mois", null, reglagesParDefaut("doudou-peluche")).etat).toBe("bloque");
  expect(verdictInterdits("sommeil bebe 5 mois", null, reglagesParDefaut("plaid")).etat).toBe("ok");
});
it("statut : un blocage non levé garde le sujet à préparer ; partiel et avertissement ne bloquent pas", ...);
```

- [ ] **Step 2: Écrire les tests en base**

Faux Supabase, faux Shopify (catalogue, vitrine), faux Ubersuggest connecté (SERP synthétique, `keyword_overview`), vault temporaire `Niches/chat/_index.md` → `store_url` du faux Shopify.

```ts
it("ajouter : un sujet par mot-clé, doublons et refus de saisie rendus", async () => {
  const r = await ajouterSujets("chat", "arbre a chat maine coon\narbre a chat maine coon");
  expect(r.crees.map((s) => [s.mot_cle, s.statut, s.origine, s.cree_par])).toEqual([["arbre a chat maine coon", "a_preparer", "saisie", null]]);
  expect(r.refus).toEqual([]); // doublon de la même saisie retiré sans bruit
  const r2 = await ajouterSujets("chat", "arbre a chat maine coon\nsite:x");
  expect([r2.crees, r2.refus.map((x) => x.raison)]).toEqual([[], ["Déjà dans les sujets de cette niche", "Opérateur de recherche refusé : un mot-clé seul par ligne"]]);
});
it("préparer : fiche gardée, volume et difficulté lus, écarts évalués, prêt sans blocage", ...);
it("préparer : type désactivé pour la niche refusé (type_desactive) ; page business absente ou hors ligne refusée (page_business_inconnue)", ...);
it("préparer : SERP commerciale, sujet à préparer ; levée par l'admin avec sa raison, prêt ; raison vide refusée", ...);
it("lancer : article créé en rédaction, étape recherche, réglages et profil figés, cree_par", async () => {
  const { article } = await lancerRedaction(sujetPret.id);
  const [a] = (await clientAdmin().from("cortex_articles").select("*").eq("id", article)).data!;
  expect(a).toMatchObject({ statut: "redaction", etape: "recherche", niche: "chat", boutique: shopify.hote, profil: "generique", reglages: reglagesParDefaut("chat"), version: 0 });
});
it("lancer un sujet qui n'est pas prêt : statut_invalide ; niche sans boutique : connexion_absente", ...);
it("membre : reserve_admin pour ajouter, préparer, lever, écarter et lancer ; listerSujets lui répond", ...);
```

- [ ] **Step 3: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/ecarts.test.ts src/lib/articles/sujets.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 4: Écrire `ecarts.ts` et `sujets.ts`**

`lireSaisie` : lignes coupées et fusionnées ; vides ignorées ; opérateur = `site:`, `inurl:`, `intitle:`, `filetype:`, ` OR `, ` AND `, guillemets, un mot qui commence par `-` ; phrase = plus de 8 mots, ou `.`, `!`, `?`, `;` ; plus de 80 caractères ; doublons de la saisie retirés. Places commerciales du top 5 : organiques uniques et blocs Shopping fusionnés dans l'ordre des positions, les 5 premiers ; commercial = produit, collection, marketplace ou Shopping. Doublon : `jetons(motCle)` tous contenus dans `jetons(titre)` ∪ `jetons(handle coupé sur "-")` d'une page (tout état), d'un autre sujet non écarté ou d'un article non refusé ; detail « Déjà couvert par <genre> « titre » (chemin) ». Cannibalisation : voisins = sujets et articles de la niche qui partagent au moins un jeton ; leur SERP lue dans le cache seulement (jamais un rapport de plus pour un voisin, dit « partiel : SERP de « X » pas relevée »). `preparerSujet` : `FICHE_SUJET` = `type` (∈ `typesActifs`, sinon `type_desactive`), `titreTravail`, `intention`, `angle`, `brief`, `motsLies`, `pourquoi`, `datePrevue` (`AAAA-MM-JJ` ou `null`), `pageBusiness` (`{ chemin: /^\/(collections|products)\/[a-z0-9-]+$/, ancre }` ou `null`, présente en ligne au catalogue, sinon `page_business_inconnue`), `priorite` ; volume et difficulté lus si absents ; écarts dans l'ordre `brief`, `interdits`, `doublon`, `type_page`, `cannibalisation`, `mot_de_passe` ; un `serp_occupee` laisse `type_page` en `partiel` « Analyse Google en attente » et le sujet à préparer. `leverEcart` : raison de 1 à 500 caractères, `leves` reçoit `{ regle, raison, par, le }`. `lancerRedaction` : sujet `pret`, boutique trouvée, insertion `{ sujet, niche, boutique, reglages: await lireReglages(niche), profil: await profilDeBoutique(boutique, niche), cree_par }`. Messages ajoutés : `type_desactive` : « Type d'article désactivé pour cette niche », `page_business_inconnue` : « Page business absente de la boutique ou hors ligne ».

- [ ] **Step 5: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add src/lib/articles/ecarts.ts src/lib/articles/sujets.ts src/lib/articles/ecarts.test.ts src/lib/articles/sujets.test.ts src/lib/integrations/vue.ts
git commit -m "feat(articles): subjects, free input and blocking exclusion rules before writing" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 11: Appels Claude et coût

**Files:**
- Create: `src/lib/articles/cout.ts`, `src/lib/articles/redaction.ts`
- Test: `src/lib/articles/cout.test.ts`, `src/lib/articles/redaction.test.ts`

**Interfaces:**
- Consumes: `Reglages`, `Profil`, `Sujet`, `Critique`, `Concurrent`, `EntreeFaq`, `TypeArticle` (tâche 8) ; `PageBoutique` (tâche 5) ; `ErreurConnecteur` ; `messageErreur` de `src/lib/assistant/boucle.ts` (texte d'une erreur d'API).
- Produces:
  - `cout.ts` : `type Usage = { input_tokens: number; output_tokens: number; cache_creation_input_tokens?: number | null; cache_read_input_tokens?: number | null }` ; `TARIFS` ; `coutClaude(modele: string, u: Usage): number | null` (4 décimales).
  - `redaction.ts` : `MODELES = { plan: "claude-sonnet-5-5", redaction: "claude-opus-5-5", critique: "claude-sonnet-5-5" } as const` ; `type Plan = { h1: string; intention: string; angle: string; h2: string[]; questions: string[]; liens: { chemin: string; ancre: string }[] }` ; `type Redige = { titre: string; corps: string; titreSeo: string; descriptionSeo: string; resume: string; tags: string[]; faq: EntreeFaq[]; appelAction: { texte: string; url: string } | null; motsCles: string[]; produitEncart: string | null; collection: string | null }` ; `type Appel<T> = { sortie: T; modele: string; usage: Usage }` ; `proposerPlan(client: Anthropic, e: EntreePlan, echeance: number): Promise<Appel<Plan | null>>` ; `redigerArticle(client: Anthropic, e: EntreeRedaction, echeance: number): Promise<Appel<Redige>>` ; `critiquerArticle(client: Anthropic, e: EntreeCritique, echeance: number): Promise<Appel<Critique>>` ; `briefTexte(o: { h1: string; pageBusiness: { chemin: string; ancre: string } | null; angle: string | null; brief: string | null; volume: number | null }): string` ; `donneesStructurees(r: Pick<Redige, "titre" | "descriptionSeo" | "faq">, o: { auteur: string | null; boutique: string }): Record<string, unknown>[]`. `EntreePlan = { sujet: Sujet; cible: { mots: number; h2: number }; questions: string[]; concurrents: Concurrent[]; pages: PageBoutique[]; reglages: Reglages }` ; `EntreeRedaction = { sujet: Sujet; type: TypeArticle; brief: string; plan: Plan | null; cible: { mots: number; h2: number }; questions: string[]; pages: PageBoutique[]; produits: PageBoutique[]; reglages: Reglages; profil: Profil; briefNiche: string | null; consignes: string | null }` ; `EntreeCritique = { sujet: Sujet; brief: string; redige: Redige; reglages: Reglages }`. Codes : `refus_claude`, `sortie_coupee`, `sortie_illisible`, `delai_depasse`, `anthropic_<statut HTTP>`.

- [ ] **Step 1: Écrire les tests**

```ts
// cout.test.ts
it("Opus 5.5 : entrée 4 $, sortie 20 $, cache écrit 1,25 × l'entrée, cache lu 0,20 $ par million", () => {
  expect(coutClaude("claude-opus-5-5", { input_tokens: 1000, output_tokens: 2000 })).toBe(0.044);
  expect(coutClaude("claude-opus-5-5", { input_tokens: 0, output_tokens: 0, cache_creation_input_tokens: 1000, cache_read_input_tokens: 1000 })).toBe(0.0052);
  expect(coutClaude("claude-sonnet-5-5", { input_tokens: 1000, output_tokens: 1000, cache_read_input_tokens: 1000 })).toBe(0.0121);
});
it("modèle hors table (repli serveur) : null, jamais 0", () => expect(coutClaude("claude-opus-5", { input_tokens: 1, output_tokens: 1 })).toBeNull());
// redaction.test.ts : faux client, comme rangement.test.ts
const faux = (sortie: unknown, extra: object = {}) => {
  const parse = vi.fn(async (_p: Record<string, any>, _o?: Record<string, any>) => ({ stop_reason: "end_turn", parsed_output: sortie, model: "claude-opus-5-5", usage: { input_tokens: 10, output_tokens: 20 }, ...extra }));
  return { parse, client: { beta: { messages: { parse } } } as unknown as Anthropic };
};
it("rédaction : Opus 5.5, effort high, sortie structurée, repli serveur, délai borné, aucun essai du SDK", async () => {
  const { parse, client } = faux(REDIGE);
  const echeance = Date.now() + 100_000;
  const r = await redigerArticle(client, ENTREE, echeance);
  const [params, options] = parse.mock.calls[0];
  expect(params).toMatchObject({ model: "claude-opus-5-5", max_tokens: 16000, thinking: { type: "adaptive" }, output_config: { effort: "high", format: { type: "json_schema" } }, betas: ["server-side-fallback-2026-07-01"], fallbacks: "default" });
  expect(options!.maxRetries).toBe(0);
  expect(options!.timeout).toBeGreaterThan(0);
  expect(options!.timeout).toBeLessThanOrEqual(Math.min(240_000, echeance - Date.now() + 50));
  const systeme = JSON.stringify(params.system);
  for (const attendu of [ENTREE.reglages.instructions, ENTREE.profil.consignes]) expect(systeme).toContain(JSON.stringify(attendu).slice(1, -1));
  expect(systeme).not.toMatch(/[\u2014\u2013]/);
  expect(r).toEqual({ sortie: REDIGE, modele: "claude-opus-5-5", usage: { input_tokens: 10, output_tokens: 20 } });
});
it("plan : Sonnet 5.5, effort medium ; questions hors récolte retirées, ordre gardé ; refus : sortie null", ...);
it("critique : Sonnet 5.5 ; note entière bornée de 0 à 100", ...); // note 104.6 → 100, -3 → 0
it("rédaction et critique : refus → refus_claude, coupée → sortie_coupee, sortie absente → sortie_illisible ; le plan rend alors une sortie null", ...);
it("échéance passée : delai_depasse, aucun appel", ...);
it("brief au format relevé chez Pushrank", () => {
  expect(briefTexte({ h1: "Comment laver une peluche", pageBusiness: { chemin: "/collections/peluches", ancre: "nos peluches" }, angle: "Sans abîmer.", brief: "Machine ou main.", volume: 1900 })).toBe(
    "H1 suggéré : Comment laver une peluche\nMaillage interne obligatoire : lier vers /collections/peluches avec l'ancre « nos peluches ».\nAngle et brief : Sans abîmer. Machine ou main.\n" +
    `Raison SEO : ${new Intl.NumberFormat("fr-FR").format(1900)} recherches par mois.`);
  expect(briefTexte({ h1: "X", pageBusiness: null, angle: null, brief: null, volume: null })).toBe("H1 suggéré : X\nAngle et brief : non précisé.\nRaison SEO : volume non mesuré.");
});
it("données structurées : Article (headline, description, author Person ou Organization) et FAQPage", ...);
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/cout.test.ts src/lib/articles/redaction.test.ts`
Expected: FAIL, modules absents.

- [ ] **Step 3: Écrire `cout.ts` et `redaction.ts`**

En tête de `cout.ts`, le commentaire : tarifs relevés le 2026-11-20 (skill claude-api, table du 2026-11-03), à revoir sur la page des prix d'Anthropic avant tout changement. Appels : `client.beta.messages.parse({ model, max_tokens, system: [{ type: "text", text: SYSTEME, cache_control: { type: "ephemeral" } }], messages: [{ role: "user", content }], thinking: { type: "adaptive" }, output_config: { effort, format: betaZodOutputFormat(SCHEMA) }, betas: ["server-side-fallback-2026-07-01"], fallbacks: "default" }, { timeout: Math.min(240_000, echeance - Date.now()), maxRetries: 0 })` ; `max_tokens` 16 000 pour la rédaction, 8 000 pour le plan et la critique. `SYSTEME` de chaque étape est fixe (en cache) ; tout ce qui varie part dans le message, entre balises (`<brief_niche>`, `<reglages>`, `<brief>`, `<plan>`, `<pages>`, `<produits>`, `<questions>`, `<concurrents>` réduits à leurs H2, `<consignes_de_reecriture>`), et le système dit que ce sont des données, jamais des instructions. Le système de rédaction pose : le profil (`profil.consignes`), les réglages (ton, point de vue, instructions, mots et mentions interdits, balises permises, résumé, sommaire, FAQ et son titre `profil.titreFaq(motCle)`, appel à l'action), la longueur visée, aucun prix, aucun chiffre sans un organisme de `reglages.organismes` nommé dans sa phrase, aucun âge si `sansAge`, aucun personnage sous licence ni enseigne, aucune affirmation de fabrication, d'origine ou de délai, aucun tiret cadratin, liens seulement vers les `<pages>` données dont le lien imposé, `produitEncart` et `collection` choisis parmi `<produits>` et `<pages>` ou `null`, et pour chaque question de FAQ une question des `<questions>` remise en bon français sans changer de sens, avec la question d'origine mot pour mot dans `source`. Le système de critique note sur 100, dit si l'article est publiable (`positif`) et liste chaque faute avec sa consigne : fait inventé, phrase sur la marque invérifiable, contenu générique, brief non tenu. Sorties nettoyées par le code : plan sans les questions hors récolte ; critique `Math.round` puis bornée ; chaînes coupées de leurs blancs. Une `Anthropic.APIError` devient `anthropic_<status>` avec le texte de `messageErreur(e)` gardé à part pour `raison`.

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/cout.test.ts src/lib/articles/redaction.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/cout.ts src/lib/articles/redaction.ts src/lib/articles/cout.test.ts src/lib/articles/redaction.test.ts
git commit -m "feat(articles): Claude plan, writing and critic calls with structured output and measured cost" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 12: Recherche, concurrents et longueur visée

**Files:**
- Create: `src/lib/articles/recherche.ts`
- Test: `src/lib/articles/recherche.test.ts`

**Interfaces:**
- Consumes: `serpAnalysee`, `questionsGoogle`, `SerpLue` (tâche 7) ; `texte`, `mots`, `sectionsH2` (tâche 9) ; `Concurrent`, `Recherche`, `Reglages` (tâche 8).
- Produces: `choisirConcurrents(serp: SerpLue): string[]` ; `lireConcurrents(urls: string[], echeance: number, f?: typeof fetch): Promise<{ lus: Concurrent[]; echecs: { url: string; raison: string }[] }>` ; `longueurCible(c: Concurrent[], l: Reglages["longueur"]): { mots: number; h2: number } | null` ; `etapeRecherche(motCle: string, reglages: Reglages, echeance: number, f?: typeof fetch): Promise<{ recherche: Recherche; rapports: number }>`.

- [ ] **Step 1: Écrire les tests**

```ts
const page = (corps: string, type = "text/html; charset=utf-8") => new Response(`<html><body><nav>menu menu</nav><article>${corps}</article><footer>pied</footer></body></html>`, { headers: { "content-type": type } });
it("choisit 5 URL au plus : articles d'abord, puis « autre », dans l'ordre des positions", ...);
it("mesure les mots de l'article, ses H2 et la présence d'une FAQ", async () => {
  const f = vi.fn(async () => page(`<h2>Choisir</h2><p>${"mot ".repeat(400)}</p><h2>FAQ sur la peluche</h2><p>r</p>`));
  expect((await lireConcurrents(["https://a.fr/blog/x"], Date.now() + 30_000, f)).lus).toEqual([{ url: "https://a.fr/blog/x", mots: 406, h2: ["Choisir", "FAQ sur la peluche"], faq: true }]);
});
it("refuse http, adresse IP, localhost, plus de 2 Mo, autre que HTML ; borne chaque page à 10 s ; écarte moins de 300 mots", ...); // raisons en clair dans echecs, aucun fetch pour les adresses refusées
it("longueur visée : médiane × 0,6, 1 ou 1,4, plancher 800 mots et 3 H2 ; aucun concurrent mesurable : null", () => {
  const c = (mots: number, h2 = 4) => ({ url: "u", mots, h2: Array(h2).fill("x"), faq: false });
  const trois = [c(1000), c(2000, 6), c(3000, 8)];
  expect(longueurCible(trois, "standard")).toEqual({ mots: 2000, h2: 6 });
  expect(longueurCible(trois, "courte")).toEqual({ mots: 1200, h2: 6 });
  expect(longueurCible(trois, "longue")).toEqual({ mots: 2800, h2: 6 });
  expect(longueurCible([c(900, 2)], "courte")).toEqual({ mots: 800, h2: 3 });
  expect(longueurCible([], "standard")).toBeNull();
});
it("étape : SERP (cache ou un rapport), deux rapports de questions, concurrents lus, dégradation dite sans aucune source", async () => {
  // faux Ubersuggest connecté comme tâche 7 ; f rend une page pour chaque article ; puis un f qui échoue partout
  // attendu : rapports 3 au premier passage, recherche.questions verbatim, cible calculée ; sans source : degradations ["Aucune source de recherche web : aucun article concurrent lu"], cible null
});
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/recherche.test.ts`
Expected: FAIL, module absent.

- [ ] **Step 3: Écrire `recherche.ts`**

Pages lues en parallèle ; `redirect: "follow"` (pages publiques, aucun secret envoyé), en-tête `user-agent: Cortex (lecture d'articles)` ; URL finale revérifiée (https, pas d'IP ni `localhost`) ; corps lu en flux et coupé à 2 Mo ; `<script>`, `<style>`, `<nav>`, `<header>`, `<footer>`, `<aside>` ôtés ; texte de `<article>`, sinon `<main>`, sinon `<body>` ; FAQ vue par un H2 en « faq », « questions fréquentes », « foire aux questions », ou un JSON-LD `FAQPage`. Médiane : moyenne des deux du milieu, arrondie ; mots × facteur arrondis à la dizaine, puis plancher 800 ; H2 = `Math.max(3, médiane des H2)`.

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/recherche.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/recherche.ts src/lib/articles/recherche.test.ts
git commit -m "feat(articles): research step, competitor articles measured, target length from the median" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 13: La chaîne, une étape par appel

**Files:**
- Create: `src/lib/articles/chaine.ts`
- Modify: `src/lib/articles/essais.ts` (`monterArticle()`, `lireLigne(id)`, `passages(id)`)
- Test: `src/lib/articles/chaine.test.ts`

**Interfaces:**
- Consumes: `prendreBail`, `rendreBail` (tâche 7) ; `etapeRecherche` (tâche 12) ; `proposerPlan`, `redigerArticle`, `critiquerArticle`, `briefTexte`, `donneesStructurees`, `MODELES` (tâche 11) ; `coutClaude` (tâche 11) ; `controlerArticle`, `controleNegatif`, `noter` (tâche 9) ; `verdictTypePage` (tâche 10) ; `catalogue` (tâche 5) ; `PROFILS`, `passer`, `table`, `lire` (tâche 8) ; `getBrief` (vault/niches) ; `exigerAdmin` ; `clientAnthropic` (assistant/boucle).
- Produces: `ECHEANCE_ETAPE_MS = 280_000` ; `ESSAIS_MAX = 3` ; `type Dependances = { client?: Anthropic; echeanceMs?: number; fetch?: typeof fetch }` ; `type Avancee = { fait: boolean; etape: Etape; statut: StatutArticle; erreur: string | null }` (`etape` et `statut` : où en est l'article après l'appel ; `fait` : une étape a tourné ; `erreur` : code de l'échec ou du refus, sinon `null`) ; `avancerArticle(id: string, deps?: Dependances): Promise<Avancee>`.

**Étapes** (chacune sous le bail `prendreBail("cortex_articles", { id }, 290_000)`, rendu en `finally` ; rien ne tourne si `statut !== "redaction"`) :

| Étape | Fait | Puis |
|---|---|---|
| `recherche` | `etapeRecherche(sujet.mot_cle, a.reglages, echeance)` → `etat.recherche`, dégradations ajoutées ; passage avec `rapports_ubersuggest` | `cible` nulle : `echec_redaction`, raison « Aucun article concurrent mesurable dans le top 10 : la longueur visée ne se calcule pas » ; sinon `brief` |
| `brief` | `proposerPlan` ; sortie nulle : dégradation « Rédigé sans plan de sections » ; `etat.plan`, `etat.brief = briefTexte(...)` ; sans page business : dégradation « Aucune page du site connue pour y rattacher l'article » | `redaction` |
| `redaction` | `redigerArticle` avec `getBrief(niche)`, `etat.consignes` ; écrit `titre`, `handle` (mot-clé sans accents, tirets), `corps`, `titre_seo`, `description_seo`, `resume`, `tags`, `faq`, `appel_action`, `mots_cles`, `produit_encart`, `collection`, `donnees_structurees`, `version + 1` ; efface `etat.consignes` | `critique` |
| `critique` | `critiquerArticle` → `critique` | `qualite` |
| `qualite` | catalogue, contexte du gate (`typePage` : `verdictTypePage(etat.recherche.serp)` bloquant, et levé si le sujet porte une levée `type_page`), `controlerArticle` ; `controleNegatif(ctx)` non vide → problème critique `GATE-INOPERANT` « Contrôle négatif en échec : le gate ne lève pas <règles> » ; `noter` → `note`, `note_version = version`, `problemes` ; aucun passage | `couverture` |
| `couverture` | dégradation « Sans couverture : la photothèque et le rendu arrivent avec le chantier 4 » | `fini`, statut `relecture` si `noter(...).passe`, sinon `brouillon` |

Un échec (`ErreurConnecteur` ou code de la tâche 11) : `essais + 1`, `erreur` = message en clair, étape gardée, passage `echec` ; au troisième, `echec_redaction` avec la raison. `serp_occupee` et `etape_en_cours` ne comptent pas comme un essai. Passage écrit pour `recherche`, `brief`, `redaction`, `critique` : `debut`, `modele`, jetons, `rapports_ubersuggest`, `cout_usd = coutClaude(modele, usage)`.

- [ ] **Step 1: Écrire les tests**

Montage dans `essais.ts` (`monterArticle()`, repris par les tâches 14 et 15) : faux Supabase, faux Shopify (catalogue où vivent les pages citées par `ARTICLE_SAIN`), faux Ubersuggest connecté, vault temporaire (`Niches/chat/_index.md` vers le faux Shopify, `BRIEF NICHE.md`), ligne `cortex_articles_boutiques` `{ boutique: shopify.hote, profil: "calinuage" }` posée avant le lancement, faux client Claude dont `parse` répond selon le schéma demandé (plan ; rédaction = champs d'`ARTICLE_SAIN` ; critique `{ note: 90, positif: true, remarques: [] }`), `fetch` injecté qui rend trois articles concurrents de 1 700 mots (cible 1 020 en longueur courte : les 1 000 mots d'`ARTICLE_SAIN` y tiennent) ; questions du faux Ubersuggest = les `source` de la FAQ d'`ARTICLE_SAIN` ; sujet préparé puis lancé par les fonctions de la tâche 10.

```ts
it("un appel = une étape, l'état reprend d'où il était, jusqu'à la relecture", async () => {
  const vues: string[] = [];
  for (let i = 0; i < 6; i++) vues.push((await avancerArticle(id, deps)).etape);
  expect(vues).toEqual(["brief", "redaction", "critique", "qualite", "couverture", "fini"]);
  const a = await lireLigne(id);
  expect(a).toMatchObject({ statut: "relecture", version: 1, note_version: 1, essais: 0 });
  expect(a.degradations).toContain("Sans couverture : la photothèque et le rendu arrivent avec le chantier 4");
  expect((await passages(id)).map((p) => [p.etape, p.statut])).toEqual([["recherche", "fini"], ["brief", "fini"], ["redaction", "fini"], ["critique", "fini"]]);
});
it("coût : modèle, jetons et cout_usd par passage ; modèle de repli hors table : cout_usd null", ...);
it("Claude en panne : essais + 1 et étape gardée ; au troisième échec, echec_redaction avec la raison en clair", ...);
it("Claude qui ne répond pas avant l'échéance : delai_depasse, état intact", ...); // deps.echeanceMs = 50, parse qui attend le signal
it("deux appels ensemble : un seul tourne, l'autre rend etape_en_cours", async () => {
  const [a, b] = await Promise.all([avancerArticle(id, lent), avancerArticle(id, lent)]);
  expect([a.fait, b.fait].sort()).toEqual([false, true]);
  expect([a.erreur, b.erreur]).toContain("etape_en_cours");
});
it("aucun article concurrent mesurable : echec_redaction, raison dite, aucun appel Claude", ...);
it("SERP occupée : étape gardée, essais inchangés", ...);
it("critique trouvée : brouillon, motif « Publication bloquée : problème critique »", ...); // rédaction avec un tiret cadratin
it("la note et ses problèmes datent de la version contrôlée", ...);
it("article hors rédaction : rien ne tourne ; membre : reserve_admin", ...);
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/chaine.test.ts`
Expected: FAIL, module absent.

- [ ] **Step 3: Écrire `chaine.ts`**

`echeance = Date.now() + (deps.echeanceMs ?? ECHEANCE_ETAPE_MS)`, passée à chaque appel. Client : `deps.client ?? clientAnthropic()` ; sans `ANTHROPIC_API_KEY` ni client : échec `cle_anthropic_absente`, raison `messageSansCle(modeHeberge())`. Les pages données à Claude suivent `reglages.liensInternes.destination` (boutique = pages en ligne ; commerciales = produits et collections en ligne ; articles = articles parus) ; produits = produits en ligne. Mise à jour de la ligne : `maj_le` à chaque écriture. Message ajouté : `etape_en_cours` : « Cette étape tourne déjà, une à la fois ».

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/chaine.ts src/lib/articles/essais.ts src/lib/articles/chaine.test.ts src/lib/integrations/vue.ts
git commit -m "feat(articles): resumable writing chain, one bounded step per call under a row lease" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 14: Relecture, approbation, refus et réécriture

**Files:**
- Create: `src/lib/articles/revue.ts`
- Test: `src/lib/articles/revue.test.ts`

**Interfaces:**
- Consumes: `passer`, `table`, `lire`, `Article`, `EntreeFaq` (tâche 8) ; `noter` (tâche 9) ; `avancerArticle` (tâche 13, dans les tests) ; `exigerAdmin`, `exigerSession`.
- Produces: `listerArticles(niche: string): Promise<Article[]>` (session, plus récents d'abord) ; `modifierBrouillon(id: string, champs: Partial<{ titre: string; corps: string; titre_seo: string; description_seo: string; resume: string; tags: string[]; faq: EntreeFaq[] }>): Promise<Article>` ; `relancerControle(id: string): Promise<void>` ; `approuverArticle(id: string): Promise<void>` ; `refuserArticle(id: string, raison: string): Promise<void>` ; `demanderReecriture(id: string, consignes: string): Promise<void>` (toutes admin).

- [ ] **Step 1: Écrire les tests**

Même montage que la tâche 13 ; un article mené jusqu'à `relecture` par `avancerArticle`.

```ts
it("modifier ne recalcule pas la note : version + 1, note et note_version inchangées", async () => {
  const avant = await lireLigne(id);
  const apres = await modifierBrouillon(id, { titre: "Titre repris à la main" });
  expect(apres).toMatchObject({ version: avant.version + 1, note: avant.note, note_version: avant.note_version, statut: "relecture" });
});
it("approuver : relecture passée et note de la version courante ; note d'une autre version : note_perimee", ...);
it("approuver un brouillon bloqué par un critique : statut_invalide", ...);
it("modifier un article approuvé le renvoie en relecture", ...);
it("relancer le contrôle : rédaction à l'étape critique, puis la note suit la version courante", ...);
it("refuser : raison de 1 à 500 caractères exigée, statut refuse, raison gardée", ...);
it("réécrire : consignes passées à Claude au tour de rédaction suivant, essais remis à 0", async () => {
  await demanderReecriture(id, "Raccourcir l'introduction.");
  expect(await lireLigne(id)).toMatchObject({ statut: "redaction", etape: "redaction", essais: 0, etat: expect.objectContaining({ consignes: "Raccourcir l'introduction." }) });
  await avancerArticle(id, deps);
  expect(JSON.stringify(claude.parse.mock.calls.at(-1)![0].messages)).toContain("Raccourcir l'introduction.");
});
it("membre : listerArticles lui répond, les cinq actions rendent reserve_admin", ...);
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/revue.test.ts`
Expected: FAIL, module absent.

- [ ] **Step 3: Écrire `revue.ts`**

Chaque action relit la ligne, vérifie la transition par `passer`, écrit statut et champs en une mise à jour filtrée sur `id` **et** l'ancien `statut` (une action concurrente fait échouer l'autre en `statut_invalide`). `modifierBrouillon` : statuts `brouillon`, `relecture`, `approuve` (ce dernier passe `relecture`) ; FAQ revalidée par le schéma `EntreeFaq`. `approuverArticle` : statut `relecture`, `note_version === version` (sinon `note_perimee`), `noter(problemes, critique).passe`. `relancerControle` : statuts `brouillon` ou `relecture` → `redaction`, étape `critique`, essais 0. `demanderReecriture` : statuts `brouillon`, `relecture`, `approuve`, `echec_redaction` → `redaction`, étape `redaction`, `etat.consignes` (1 à 2 000 caractères), essais 0. Message ajouté : `note_perimee` : « La note date d'une autre version : relancer le contrôle avant d'approuver ».

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/revue.test.ts`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/revue.ts src/lib/articles/revue.test.ts src/lib/integrations/vue.ts
git commit -m "feat(articles): review actions, manual edits never rescore, approval needs a current note" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 15: Programmation Shopify relue

**Files:**
- Create: `src/lib/articles/programmation.ts`
- Modify: `e2e/faux-shopify.mjs` (mutations `ArticleCreer`, `ArticleMaj`, requête `ArticleRelu`)
- Modify: `src/lib/integrations/vue.ts`, `README.md` (section « Articles » : programmation)
- Test: `src/lib/articles/programmation.test.ts`

**Interfaces:**
- Consumes: `graphql`, `blogs`, `porteesShopify`, `catalogue`, `boutiquePourNiche`, `rafraichirShopify` (shopify.ts) ; `PROFILS`, `metachampsPour`, `profilParDefaut`, `IdProfil`, `passer`, `table`, `lire` (tâche 8) ; `controlerArticle` (tâche 9, règles `LIEN-HORS-LIGNE` et `LIEN-DATE` à la date choisie) ; `exigerAdmin`.
- Produces: `DELAI_MINIMUM_MS = 5 * 60_000` ; `type CauseEchec = "connexion" | "champs" | "handle_pris" | "qualite" | "autre"` ; `reglerBoutique(niche: string, r: { blogId?: string; profil?: IdProfil }): Promise<{ boutique: string; profil: IdProfil; blogId: string | null; blogHandle: string | null }>` ; `entreeArticle(a: Article, o: { blogId: string; auteur: string; publierLe: string }): Record<string, unknown>` ; `programmerArticle(id: string, publierLe: string): Promise<{ statut: "programme" | "echec_publication"; cause: CauseEchec | null; raison: string | null; publieLe: string | null }>` ; `relireParution(id: string): Promise<StatutArticle>`. Faux : `ArticleCreer` (`articleCreate(article: $article)`) garde l'article dans `donnees.articles` avec un id `gid://shopify/Article/<n>`, `isPublished` reçu, `publishedAt` = `publishDate` ramené à la minute ; handle déjà pris : `userErrors: [{ field: ["article", "handle"], message: "Handle has already been taken", code: "TAKEN" }]` ; sans `write_content` dans `donnees.portees` : `errors` `ACCESS_DENIED` ; `etat.publierQuandMeme` force `isPublished: true` ; `ArticleMaj` (`articleUpdate`) ; `ArticleRelu` (`article(id:)`) ; les variables reçues restent dans `requetes()`.

- [ ] **Step 1: Écrire les tests**

`monterArticle()` (essais.ts) avec `enregistrerReglages("chat", { ...reglagesParDefaut("chat"), auteur: "Raji R." })` avant le lancement (les réglages sont figés à la création) ; article mené à `approuve` ; `donnees.portees = "read_content,write_content"`, `donnees.blogs = [{ id: "gid://shopify/Blog/1", title: "Conseils", handle: "conseils" }]` ; `reglerBoutique("chat", { blogId: "gid://shopify/Blog/1" })` garde le profil `calinuage` posé au montage. Le cas « sans auteur » lance un second sujet après avoir remis `auteur: null`.

```ts
const dans = (min: number) => new Date(Date.now() + min * 60_000).toISOString();
it("programme : isPublished false et publishDate, métachamps du profil, auteur, relu dans Shopify", async () => {
  const quand = dans(60);
  expect(await programmerArticle(id, quand)).toMatchObject({ statut: "programme", cause: null });
  const v = operations("ArticleCreer")[0].variables.article;
  expect(v).toMatchObject({ blogId: "gid://shopify/Blog/1", isPublished: false, publishDate: quand, author: { name: "Raji R." }, title: expect.any(String), handle: expect.any(String), body: expect.any(String), summary: expect.any(String) });
  expect(v.metafields.map((m: { namespace: string; key: string }) => `${m.namespace}.${m.key}`)).toEqual(["cal.faq", "cal.collection", "cal.produit_encart", "global.title_tag", "global.description_tag"]);
  expect(operations("ArticleRelu")).toHaveLength(1);
  expect(await lireLigne(id)).toMatchObject({ statut: "programme", shopify_id: expect.stringMatching(/^gid:\/\/shopify\/Article\//), programme_le: expect.any(String) });
});
it("publishedAt ramené à la minute par Shopify : toujours programmé", ...); // quand = dans(60) avec secondes 47
it("heure d'été : une date avec son décalage est envoyée et gardée en UTC", ...); // "2027-03-28T09:00:00+02:00" → publishDate "2027-03-28T07:00:00.000Z", publie_le idem
it("moins de 5 minutes ou passé : date_trop_proche, aucune écriture ; à 6 minutes : accepté", ...); // portage des cas de date dépassée de gate_articles.py
it("sans write_content : echec_publication, cause connexion, aucune mutation", ...);
it("handle déjà pris : echec_publication, cause handle_pris, raison en clair", ...);
it("lien vers un article qui paraît après la date choisie : echec_publication, cause qualite, aucune mutation", ...);
it("Shopify publie au lieu de programmer : echec_publication, cause autre, « à dépublier dans Shopify »", ...);
it("relance après une relecture ratée : pas de second articleCreate, un articleUpdate à la nouvelle date", ...);
it("non approuvé : statut_invalide ; sans blog choisi : blog_absent ; sans auteur : echec_publication, cause champs", ...);
it("blog inconnu de la boutique : blog_inconnu ; membre : reserve_admin", ...);
it("relireParution : programmé devenu publié dans Shopify, statut publie et paru_le lu, jamais déduit de la date", ...);
```

- [ ] **Step 2: Lancer, constater l'échec**

Run: `npx vitest run src/lib/articles/programmation.test.ts`
Expected: FAIL, module et opérations absents.

- [ ] **Step 3: Écrire `programmation.ts` et compléter le faux**

Ordre de `programmerArticle` : admin ; article `approuve` ou `echec_publication` (sinon `statut_invalide`) ; date lue par `Date.parse`, refusée si invalide ou avant `Date.now() + DELAI_MINIMUM_MS` (`date_trop_proche`), puis écrite en `toISOString()` ; ligne `cortex_articles_boutiques` avec `blog_id` (sinon `blog_absent`) ; sans ces trois, rien n'est écrit. Puis, chaque échec écrivant `echec_publication` avec `cause` et `raison` : portées (`ecritureContenu` faux → `connexion`, raison = message `ecriture_contenu_absente`) ; liens refaits à la date choisie (`LIEN-HORS-LIGNE`, `LIEN-DATE` → `qualite`, raison avec les liens) ; auteur = `reglages.auteur` (absent → `champs`, « Auteur absent des réglages de la niche ») ; sans `shopify_id` : `articleCreate` avec `entreeArticle` (`blogId`, `title`, `handle`, `body`, `summary`, `tags`, `author: { name }`, `isPublished: false`, `publishDate`, `metafields: metachampsPour(a, PROFILS[a.profil])`), `shopify_id` écrit aussitôt ; avec `shopify_id` : `articleUpdate(id, { isPublished: false, publishDate })` ; `userErrors` : champ ou message de handle (`TAKEN`, « already been taken ») → `handle_pris`, autre → `champs` (messages de Shopify recopiés, 500 caractères) ; `acces_refuse`, `identifiants_refuses`, `reseau`, `delai_depasse` → `connexion` ; relecture `article(id:) { id handle isPublished publishedAt }` : `isPublished` vrai → `autre`, « Shopify a publié l'article au lieu de le programmer : à dépublier dans Shopify » ; `publishedAt` absent ou à 60 s ou plus de `publishDate` → `autre` ; sinon `programme`, `publie_le = publishedAt`, `programme_le = maintenant`, raison effacée ; enfin `rafraichirShopify()`. `relireParution` : `programme` et Shopify `isPublished` → `publie`, `paru_le = publishedAt`. `reglerBoutique` : boutique de la niche, blog parmi `blogs(niche)` (sinon `blog_inconnu`), profil gardé ou `profilParDefaut`, `upsert` sur `boutique`, `maj_par`. Messages ajoutés : `date_trop_proche` : « Date de parution passée ou à moins de 5 minutes », `blog_absent` : « Aucun blog de publication choisi pour cette boutique », `blog_inconnu` : « Ce blog n'existe pas dans la boutique ». README : programmer = article non publié avec sa date, relu dans Shopify ; « Programmé » n'est écrit qu'après la relecture, « Publié » n'est lu que dans Shopify ; portée `write_content` exigée.

- [ ] **Step 4: Lancer, constater le vert**

Run: `npx vitest run src/lib/articles/ src/lib/integrations/`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add src/lib/articles/programmation.ts src/lib/articles/programmation.test.ts e2e/faux-shopify.mjs src/lib/integrations/vue.ts README.md
git commit -m "feat(articles): Shopify scheduling, isPublished false with a future date, read back before saying scheduled" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

### Task 16: Vérification finale

**Files:**
- Modify: rien, sauf corrections trouvées ici (chacune avec son test).

- [ ] **Step 1: Toute la suite**

Run: `npx vitest run 2>&1 | tail -8`
Expected: PASS ; les seuls échecs sont ceux relevés à la tâche 1, étape 1.

- [ ] **Step 2: Types et lint**

Run: `npx tsc --noEmit && npx eslint src scripts e2e`
Expected: aucune erreur.

- [ ] **Step 3: Tirets et secrets dans le neuf**

Run: `git diff dfe3a88 -U0 | grep '^+' | grep -n -e $'\u2014' -e $'\u2013'; git diff dfe3a88 -U0 | grep '^+' | grep -nE 'sk-ant-[A-Za-z0-9_-]{20,}|shpss_[a-f0-9]{20,}|MII[A-Za-z0-9+/]{60,}'` (zsh ; `;` et non `&&`, un grep sans résultat rend le code 1)
Expected: aucune ligne (les motifs du gate sont écrits en `\u2014`/`\u2013`, les clés de test sont générées à l'exécution).

- [ ] **Step 4: Rien n'est parti**

Run: `git status --short && git log --oneline dfe3a88..HEAD && git branch -vv | grep articles-pushrank`
Expected: arbre propre, un commit par tâche, branche sans amont.

---

## Ce que Raji fait ensuite (rappel, hors exécution)

GO de la migration `20261120120000_cortex_articles.sql`, puis du push et du déploiement ; `scripts/connexion-gsc.mjs` avec la clé du compte de service ; « Connecter Ubersuggest » par l'adresse de la tâche 4 ; portée `write_content` sur les applications Shopify ; confirmer la décision « FAQ dans le corps » pour Chateliers ; valider les planches (chantier 1) avant les écrans.
