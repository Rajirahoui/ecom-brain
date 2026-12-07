# Cortex Sites v2, lot 5 (En ligne) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** une niche en ligne gagne l'onglet **En ligne**.
- Pages d'arrivée des 28 derniers jours, avec sessions et conversion lues dans Shopify.
- Sur la page choisie : les chiffres de comportement de Microsoft Clarity, et un lien vers sa carte de chaleur.
- Une proposition « Cortex propose », avec sa raison en une ligne et « Retoucher cette page ».
- La **retouche** : la chaîne habituelle (maquette, code, Contrôles), mais codée sur une copie non publiée du thème en ligne. « Publier la retouche » attend 5 sur 5 et la carte de garde-fou. « Remettre l'ancien » republie le thème d'avant, carte aussi.

**Architecture :**
- **Pages d'arrivée.** `lirePagesVisitees` (`src/lib/integrations/shopifyVentes.ts`) lit déjà ShopifyQL `FROM sessions … GROUP BY landing_page_path` sur 28 jours. La requête a été relancée en lecture sur le vrai store de doudou-peluche le 07/12 :
  - colonnes `landing_page_path` (STRING), `sessions` et `sessions_that_completed_checkout` (INTEGER rendus en texte) ;
  - aucune erreur.

  Si la portée `read_reports` manque, le repli lit les commandes par page d'arrivée sur `orders { customerJourneySummary { lastVisit { landingPage } } }`, validé le même jour, qui rend l'URL complète. Les sessions sont alors « inconnu ».
- **Clarity.**
  - Une connexion par store dans Réglages : service `clarity` de `cortex_connexions`, compte = la boutique myshopify, secret `{projet, jeton}`.
  - L'étape de nuit `clarity` fait un appel par store et par jour, `project-live-insights?numOfDays=1&dimension1=URL`. Les métriques par page vont dans `cortex_clarity_jours`, la seule migration du lot.
  - L'onglet résume les jours stockés.
- **Retouche.**
  - Valider une version d'une niche en ligne ne refuse plus. L'enfant `code` porte `retouche: true`, et sa consigne fait dupliquer le thème publié (`themeDuplicate`, puis attendre `processing: false`). Elle pousse dans la copie, refuse à 19 thèmes et ne publie rien.
  - Nouveau métier relais `publier_theme` : il publie un thème donné (carte de garde-fou existante sur `theme_publish`) et écrit l'id du thème qu'il remplace. Ce même métier sert « Publier la retouche » et « Remettre l'ancien ».

**Tech Stack :**
- Cortex : Next.js App Router, TypeScript, Vitest (`renderToStaticMarkup`, `fauxHeberge`), Playwright (banc hébergé), Supabase (migration SQL).
- Vault : recette Markdown seulement.
- API Data Export de Microsoft Clarity.

**Spec :** `docs/superpowers/specs/2026-12-06-cortex-sites-v2-design.md` (vault Ecom Brain).
- § Objectifs 1 (bouton « Voir ce qui convertit »), 2 (onglet En ligne) et 9 ;
- § Le design 8 ;
- § Données (`cortex_clarity_jours`) ;
- § Lots point 5 ;
- Écarts (carte de chaleur) ;
- Précisions 4, 5 et 7.

Planche `EnLigne` de https://claude.ai/artifact/8GJTaV2CFYB2aSWrY3TvxD.

## Écarts avec la spec, tranchés ici

1. **Consentement Clarity : le script ne se charge qu'après l'accord.** La doc Microsoft (Consent Mode, consentv2, relue le 07/12) dit qu'avant le consentement, Clarity collecte quand même, sans cookie, avec un id par page vue. La spec demande que rien ne soit collecté avant l'accord. Le snippet du thème ne charge donc `clarity.ms/tag/<projet>` qu'une fois l'analyse acceptée dans le bandeau Shopify (Customer Privacy API), puis il appelle `consentv2`.
   - L'app Clarity de l'App Store Shopify n'est pas utilisée : sa doc ne parle ni du bandeau ni de la Customer Privacy API.
   - Coût : Clarity ne voit que les visiteurs qui acceptent. L'onglet le dit.
2. **Champs Clarity par métrique.** La doc ne donne que `Traffic` (`totalSessionCount` en texte). Les autres noms viennent de réponses publiées, pas de la doc :
   - `ScrollDepth.averageScrollDepth` ;
   - `DeadClickCount`, `RageClickCount` et `QuickbackClick`, chacun `.sessionsWithMetricPercentage` ;
   - `URL` dans chaque entrée.

   La tâche 2 les valide sur une vraie réponse si un jeton existe. Sinon, le lecteur reste strict : une métrique absente ou mal formée vaut « inconnu », jamais 0, et le premier appel réel se fait au contrôle de Raji.
3. **ID du projet Clarity dans le thème.** Le Mac ne lit pas les secrets de Cortex. Le snippet lit le réglage de thème `cx_clarity`, que Raji colle une fois dans Personnaliser. Une retouche duplique le thème, et le réglage suit.
4. **Carte de chaleur.** Le lien s'ouvre sur les cartes du projet, `https://clarity.microsoft.com/projects/view/<projet>/heatmaps`. La page se choisit dans Clarity : aucun paramètre d'URL de Clarity n'est documenté.
5. **Une URL Clarity devient un chemin.** On garde `pathname`, sans requête ni fragment, et sans barre finale sauf pour `/`, pour la croiser avec `landing_page_path`. Si plusieurs URL donnent le même chemin, on garde l'entrée qui a le plus de sessions.
   - Coût : une page vue surtout avec un paramètre (`?variant=`) est lue sur sa variante la plus vue.
6. **Un jour Clarity** est la veille, en jour de Paris, de la nuit qui l'a relevé. L'étape saute un store déjà relevé pour ce jour : aucun second appel. Un appel raté n'écrit rien, et une relance du cron le même jour peut rappeler (10 appels par jour).
7. **« Cortex propose », la règle.** Une page est proposée si elle a au moins 50 sessions sur 28 jours, une conversion sous la moyenne du store (achats sur sessions des pages lues) et un défilement moyen Clarity sous 40 %. Si plusieurs pages passent, on garde celle qui a le plus de sessions. Une seule proposition.
8. **Retouche sur un store sans maquette Cortex** (store codé avant l'atelier) : l'onglet En ligne marche (Shopify et Clarity), mais « Retoucher cette page » est remplacé par une phrase. La retouche part d'une maquette.
9. **19 thèmes.** Le jeton Cortex n'a pas `read_themes` (`shopify.ts:635`) : Cortex ne peut pas compter les thèmes. C'est la consigne de code qui refuse, avant toute écriture, et la tâche s'arrête avec la phrase.
10. **« Remettre l'ancien »** vit dans l'onglet En ligne, sous le thème. « Publier la retouche » vit dans le panneau de Contrôles, à la place de « Mettre en ligne » quand la niche est en ligne.
11. **Une seule migration**, `cortex_clarity_jours`. `chantier` est en jsonb, et `retouche` comme `publication` y entrent sans migration.
12. **« N pages lues sur M »** (précision 4) : Clarity ne dit pas combien de pages il a vues. Sa seule coupe connue est la limite de 1 000 lignes. Quand une métrique en rend 1 000, le jour est marqué `tronquee`, et l'onglet le dit : « Clarity a rendu 1 000 lignes, son maximum : des pages peuvent manquer. »

## Global Constraints

- **Dépôts.**
  - Cortex : `~/Documents/ecom-cockpit`, base `origin/main` (817f311 ou plus récent). Worktree `~/Dev/cortex-chantiers/sites-v2-lot5`, branche `sites-v2-lot5`.
  - Vault : `~/Documents/Ecom Brain`, branche courante. Ne commiter que les fichiers de ce plan : Raji a d'autres changements non commités (`git add` fichier par fichier, et hunk seul si le fichier en porte d'autres).
- **Migration.** `supabase/migrations/20261224100000_cortex_clarity_jours.sql`, seule du lot.
  - Si main a pris ce numéro avant le push, renuméroter au suivant libre.
  - Elle est poussée sur le GO de Raji, jamais en même temps qu'une autre.
- **Copie visible.** « Claude Code » ou « Claude », jamais « Mac », « relais » ni « ordinateur ». Pas de tiret cadratin. Aucun sous-titre sous un h1. Nombres et pourcentages à la française (`toLocaleString("fr-FR")`, une décimale au plus).
- **Phrases fixées (zéro faux état)** :
  - « Store pas relié à Cortex : relie-le dans Réglages. » ;
  - « Shopify ne donne pas les sessions à Cortex (portée read_reports absente) : seules les commandes par page d'arrivée s'affichent. » ;
  - « Shopify n'a pas répondu : recharge la page. » ;
  - « Aucune visite sur les 28 derniers jours. » ;
  - « Clarity n'est pas connecté pour ce store : connecte-le dans Réglages. » ;
  - « Lecture Clarity impossible pour le moment : recharge la page. » ;
  - « Pas encore de mesure Clarity pour cette page : la nuit prochaine en apportera. » ;
  - « Clarity a rendu 1 000 lignes, son maximum : des pages peuvent manquer. » ;
  - « Clarity ne compte que les visiteurs qui ont accepté les cookies. » ;
  - « Voir la carte de chaleur dans Clarity » ;
  - « Rien à proposer : aucune page ne cumule fort trafic, conversion sous la moyenne et défilement faible. » ;
  - « Cortex propose a besoin du défilement Clarity : connecte Clarity dans Réglages. » ;
  - « Cortex propose a besoin des sessions Shopify. » ;
  - raison : « <page> : <S> visites en 28 jours, <c> % de conversion contre <cs> % pour le store, défilement moyen <d> %. » ;
  - « Retoucher cette page » ;
  - « Pas encore de maquette dans l'atelier : la retouche part d'une maquette. » ;
  - « Le store n'est pas en ligne. » ;
  - « La retouche n'est pas encore codée : valide une version pour la coder sur une copie du thème en ligne. » ;
  - « Publier la retouche demande 5 portes sur 5 : N pour l'instant. » ;
  - « 5 portes sur 5 : la retouche attend ton GO. » ;
  - « Ton GO : la publication attend ton accord dans sa carte. » ;
  - « Claude Code publie le thème. » ;
  - « La publication s'est arrêtée. » ;
  - « Retouche publiée. » ;
  - « La publication est déjà en cours. » ;
  - « Aperçu absent : Claude Code doit recoder la retouche. » ;
  - « Contrôles : N sur 5. La publication demande 5 sur 5. » ;
  - « Ancien thème introuvable : rien à remettre. » ;
  - « Le thème d'avant la dernière publication reste dans Shopify. » ;
  - « Claude Code n'est pas connecté : <libellé du voyant>. » (lot 4) ;
  - Réglages, codes d'erreur Clarity :
    - `jeton_refuse` : « Jeton refusé par Clarity : recrée-le dans Clarity, Paramètres, Exportation de données. » ;
    - `limite_jour` : « Clarity a atteint ses 10 appels du jour : réessaie demain. » ;
    - `clarity_indisponible` : « Clarity n'a pas répondu : réessaie plus tard. » ;
    - `reponse_invalide` : « Réponse Clarity illisible. ».
- **Valeurs fixées :**
  - Clarity :
    - `CLARITY_URL = "https://www.clarity.ms/export-data/api/v1/project-live-insights"`, en-tête `Authorization: Bearer <jeton>`, requête `numOfDays=1&dimension1=URL` (vérification : `numOfDays=1` seul) ;
    - `LIGNES_MAX_CLARITY = 1000` ;
    - projet `^[a-z0-9]{6,20}$` ;
    - jeton `^[A-Za-z0-9._-]{20,4096}$` ;
    - délai d'appel 20 s.
  - `JOURS_EN_LIGNE = 28`, `MIN_SESSIONS_PAGE = 50`, `DEFILEMENT_FAIBLE = 40` (en %) ;
  - `?page=` : commence par `/`, pas par `//`, 300 caractères au plus, et doit être une page lue ; sinon la première page lue ;
  - retouche : refus à 19 thèmes ou plus (Shopify en garde 20), copie nommée « Retouche v<version> » ;
  - « Ancien thème : <id> », id de 6 à 20 chiffres, sur sa propre ligne.
- **HALAL et GO.**
  - Rien n'est publié sans 5 sur 5, revérifié par le serveur au lancement, et sans la carte.
  - La retouche ne touche jamais au thème publié, aux produits ni au mot de passe.
  - Aucun chiffre inventé : une valeur qu'on ne sait pas lire est « inconnu » avec sa raison, jamais 0.
- **Espace.** `modeHeberge() ? await espaceDe(u) : ESPACE_ORIGINE`, comme `src/lib/sites/mise-en-ligne.ts`. La nuit lit `espaceAppel()`.
- **Échec d'une confirmation** : la tâche proposée est annulée (`annulerTache`), comme `lancerMiseEnLigne`.
- **Téléphone 390** : la liste des pages passe en une colonne (page, puis chiffres), et les blocs se suivent.
- **Avant tout push** : `npx next build`, puis `npx next typegen`. Après un rebase, relancer tsc, vitest et le build, et regarder `ls supabase/migrations`.

## Review Focus

1. **Réponse Clarity d'une autre forme** (`metricName` inconnu, champ manquant, nombre en texte, URL non http, 1 000 lignes, 401, 429). La métrique touchée est « inconnu », jamais 0. Une réponse sans aucune métrique connue n'écrit rien. 429 : rien n'est écrit, la connexion dit `limite_jour`, aucun second appel. Tests aux tâches 2 et 3.
2. **Deux passages de nuit le même jour** (cron relancé, bail rendu). Un seul appel Clarity par store et par jour relevé, deux niches sur le même store comprises. Test à la tâche 3.
3. **`?page=` forgé** (`//evil.com`, `javascript:1`, 2 000 caractères, chemin absent des pages lues) : la première page lue, aucun lien construit avec la valeur. Tests aux tâches 5 et 7.
4. **« Publier la retouche » ou « Remettre l'ancien » forgés ou trop tôt** : niche pas en ligne, code d'origine (pas une retouche), 4 sur 5, publication en cours, Claude Code hors ligne, ancien illisible. Refus avec la phrase, aucune tâche. Test à la tâche 9.
5. **Conversion sans dénominateur** : ShopifyQL refusé (sessions « inconnu », aucune conversion, aucune proposition) ; page à 0 session (pas de division) ; store sans achat (aucune page « sous la moyenne »). Tests aux tâches 5 et 6.

---

### Task 0: Worktree Cortex

- [ ] **Step 1 : créer le worktree et l'installer**

```bash
git -C ~/Documents/ecom-cockpit fetch origin
git -C ~/Documents/ecom-cockpit worktree add ~/Dev/cortex-chantiers/sites-v2-lot5 -b sites-v2-lot5 origin/main
cd ~/Dev/cortex-chantiers/sites-v2-lot5 && npm ci && cp ~/Documents/ecom-cockpit/.env.local . && npx next typegen
```
Expected : `npx vitest run src/lib/sites src/lib/relais src/lib/integrations` passe.

---

### Task 1: Recette build, Retouche et Clarity (vault)

**Files :**
- Modify : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md` (deux sections après « Mise en ligne (tâche Cortex) »)

**Interfaces :**
- Produces : les sections « Retouche (tâche Cortex) » et « Microsoft Clarity », que citent les consignes de la tâche 8.

- [ ] **Step 1 : vérifier les noms de la Customer Privacy API** dans la doc Shopify (`mcp__claude_ai_Shopify__search_docs_chunks`, requête « customerPrivacy analyticsProcessingAllowed visitorConsentCollected loadFeatures »).
  - Attendus : `window.Shopify.loadFeatures([{name: "consent-tracking-api", version: "0.1"}], cb)` ; `window.Shopify.customerPrivacy.analyticsProcessingAllowed()` ; l'événement `visitorConsentCollected` avec `event.detail.analyticsAllowed`.
  - Un nom qui diffère : prendre celui de la doc, et le ledger.
- [ ] **Step 2 : section « Retouche (tâche Cortex) »**, une ligne par règle :
  - le store est en ligne : jamais d'écriture dans le thème MAIN, ni sur les produits, ni sur le mot de passe ;
  - avant toute écriture : `themes(first: 50) { nodes { id role } }`. À 19 thèmes ou plus, arrêter avec « Le store a déjà N thèmes, Shopify en garde 20 : supprime un thème non publié dans Shopify avant la retouche. » ;
  - `themeDuplicate` du MAIN, nommé « Retouche v<version> » (champ de retour `newTheme`) ;
  - relire `theme(id) { processing }` jusqu'à `false` avant de pousser : la copie continue après la réponse et écraserait les fichiers ;
  - pousser, puis relire la taille distante des fichiers poussés ;
  - l'aperçu, la Perf et `perf.json` comme le build ;
  - ne rien publier : la publication est la tâche `publier_theme`, avec sa carte ;
  - `publier_theme` : lire l'id du MAIN, publier le thème demandé, relire jusqu'à MAIN, écrire « Ancien thème : <id> » sur sa propre ligne, ne jamais supprimer l'ancien.
- [ ] **Step 3 : section « Microsoft Clarity »** :
  - un projet Clarity par store ;
  - jeton : Clarity, Paramètres, Exportation de données, « Générer un jeton ». Raji le colle dans Cortex, Réglages, ligne Microsoft Clarity, avec l'ID du projet ;
  - Clarity, Paramètres, Configuration : cookies désactivés par défaut ;
  - jamais l'app Clarity de l'App Store : sa doc ne gère pas le bandeau Shopify ;
  - réglage de thème `cx_clarity` (texte, « Clarity : ID du projet ») dans `config/settings_schema.json`, que Raji colle dans Personnaliser ;
  - le snippet `snippets/cx-clarity.liquid`, rendu dans `layout/theme.liquid` avant `</body>`, avec les noms vérifiés au step 1 :

```liquid
{%- if settings.cx_clarity != blank -%}
<script>
(function () {
  var id = {{ settings.cx_clarity | json }}, fait = false;
  function charger() {
    if (fait) return; fait = true;
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, "clarity", "script", id);
    window.clarity("consentv2", { ad_Storage: "denied", analytics_Storage: "granted" });
  }
  function verifier() { var p = window.Shopify && window.Shopify.customerPrivacy; if (p && p.analyticsProcessingAllowed()) charger(); }
  document.addEventListener("visitorConsentCollected", function (e) { if (e.detail && e.detail.analyticsAllowed) charger(); });
  if (window.Shopify && window.Shopify.loadFeatures) window.Shopify.loadFeatures([{ name: "consent-tracking-api", version: "0.1" }], function (err) { if (!err) verifier(); });
})();
</script>
{%- endif -%}
```
  - Vérification : refuser le bandeau puis recharger. Aucune requête vers `clarity.ms` dans le réseau. Accepter : `clarity.ms/tag/` part.
  - Un store déjà en ligne reçoit le snippet à sa prochaine retouche.
- [ ] **Step 4 : commit (vault)**

```bash
cd ~/Documents/Ecom\ Brain && git add "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP).md" && git commit -m "docs(recette): retouche on a duplicated theme, publier_theme, Clarity loaded only after consent"
```

---

### Task 2: Lecture Clarity et connexion

**Files :**
- Create : `src/lib/integrations/clarityLecture.ts` (pur), `src/lib/integrations/clarityLecture.test.ts`
- Create : `src/lib/integrations/clarity.ts` (server-only), `src/lib/integrations/clarity.test.ts`
- Modify : `src/lib/integrations/connexions.ts` (service `clarity` dans `SERVICES`)

**Interfaces :**
- Produces :
  - `type PageClarity = { chemin: string; sessions: number | null; defilement: number | null; morts: number | null; rage: number | null; retours: number | null }` ;
  - `cheminDe(url: string): string | null` ;
  - `lireReponseClarity(brut: unknown): { pages: PageClarity[]; tronquee: boolean } | null` ;
  - `appelerClarity(jeton: string, avecUrl: boolean, f?: typeof fetch): Promise<unknown>`, qui lève `ErreurConnecteur("jeton_refuse" | "clarity_indisponible")` ou `ErreurLimite("10/10")` ;
  - `verifierClarity(compte: string, s: Secret): Promise<void>` ;
  - `PROJET_CLARITY`, `JETON_CLARITY` (RegExp), `LIGNES_MAX_CLARITY = 1000`.

- [ ] **Step 1 : une vraie réponse, si un jeton existe.** Chercher `~/.clarity-*.env` (`CLARITY_JETON`). S'il y en a un : un seul appel `curl` avec `numOfDays=1&dimension1=URL`, puis noter les `metricName` et les clés des entrées. Il coûte 1 des 10 appels du jour.
  - Sans jeton : ledger « champs non validés en vrai », garder ceux de l'écart 2.
  - Un nom qui diffère : prendre le vrai, et le ledger.
- [ ] **Step 2 : tests du lecteur** (`clarityLecture.test.ts`) :
  - `cheminDe("https://calinuage.com/products/a/?variant=1#x")` vaut `"/products/a"` ; `cheminDe("https://calinuage.com/")` vaut `"/"` ; `cheminDe("javascript:1")` et `cheminDe("pas une url")` valent `null` ;
  - une réponse de 5 métriques (Traffic `"12"`, ScrollDepth `45.5`, DeadClickCount `8.3`, RageClickCount `0`, QuickbackClick `12.5`) sur deux URL donne deux pages, avec `sessions: 12` en nombre ;
  - `RageClickCount` absent : `rage: null` sur toutes les pages, les autres lues ;
  - une entrée `averageScrollDepth: "beaucoup"` ou `150` : `defilement: null` pour cette page seulement ;
  - deux URL de même chemin (`/p` 3 sessions, `/p?x=1` 9 sessions) : une page, valeurs de celle à 9 ;
  - `metricName` inconnu seul, `null`, `{}`, `[{"metricName":"Traffic"}]` : `null` ;
  - 1 000 entrées dans une métrique : `tronquee: true`.
- [ ] **Step 3 : lancer.** `npx vitest run src/lib/integrations/clarityLecture.test.ts`. Expected : FAIL (module absent).
- [ ] **Step 4 : écrire `clarityLecture.ts`.** Les valeurs sont des nombres ou des textes numériques finis, de 0 à 100 pour les pourcentages et entiers ≥ 0 pour les sessions. Toute autre valeur vaut `null`. Les métriques non listées sont ignorées.
- [ ] **Step 5 : tests du client** (`clarity.test.ts`, `fetch` injecté) :
  - l'URL et l'en-tête exacts ;
  - 401 et 403 lèvent `jeton_refuse`, 429 `limite_jour`, 500 et un délai dépassé `clarity_indisponible` ;
  - `verifierClarity` refuse un projet `"ABC"` ou un jeton de 5 caractères (`compte_invalide`) sans appeler `fetch`.
- [ ] **Step 6 : écrire `clarity.ts`, et le service dans `connexions.ts`.** `clarity: { champs: ["projet", "jeton"], longueurMax: 4096, normaliser: normaliserBoutique, verifier: verifierClarity, oublier: () => {} }`. La vérification fait un appel `numOfDays=1` sans dimension, et le dit dans un commentaire : 1 des 10 appels du jour.
- [ ] **Step 7 : lancer.** `npx vitest run src/lib/integrations/clarity src/lib/integrations/connexions`. Expected : PASS.
- [ ] **Step 8 : commit.** `git commit -m "feat(clarity): strict reader of the Data Export response and a per-store connection"`

---

### Task 3: Migration et étape de nuit Clarity

**Files :**
- Create : `supabase/migrations/20261224100000_cortex_clarity_jours.sql`
- Modify : `e2e/faux-supabase.mjs` (table), `src/lib/espaces/migration.test.ts` (`GLOBALES`)
- Create : `src/lib/sites/clarity.ts` (server-only), `src/lib/sites/clarity.test.ts`
- Modify : `src/lib/nuit/etapes.ts` (`ETAPES_NUIT`, après `ventes_propose`)

**Interfaces :**
- Consumes : `appelerClarity`, `lireReponseClarity` (tâche 2) ; `nichesAvecStore`, `boutiquePourNiche`, `listerConnexions`, `lireSecret`, `noterEtat`, `tables`, `espaceAppel`.
- Produces :
  - `type JourClarity = { jour: string; chemin: string; sessions: number | null; defilement: number | null; morts: number | null; rage: number | null; retours: number | null; tronquee: boolean }` ;
  - `releverClarity(echeance: number): Promise<EtatEtape>` ;
  - `joursClarity(espace: string, boutique: string, depuis: string): Promise<JourClarity[]>` ;
  - `lienCarteClarity(boutique: string): Promise<string | null>`, qui ne rend que le lien, jamais le jeton.

- [ ] **Step 1 : migration**, sur le modèle de `20261223100000_cortex_pages_concurrentes.sql` (RLS active, aucune policy, `service_role` seul) :
  - colonnes `espace_id uuid not null references cortex_espaces on delete cascade`, `boutique text not null`, `jour date not null`, `url text not null` (le chemin), `sessions integer`, `defilement real`, `clics_morts real`, `clics_rage real`, `retours_rapides real`, `tronquee boolean not null default false`, `releve_le timestamptz not null default now()` ;
  - `primary key (espace_id, boutique, jour, url)`.

  Puis la table dans `faux-supabase.mjs` (`unique: ["boutique", "jour", "url"]`) et dans `GLOBALES`.
- [ ] **Step 2 : tests** (`clarity.test.ts`, `fauxHeberge`, `appelerClarity` mocké par `vi.mock` comme `src/lib/sites/controles.test.ts`) :
  - un store relié avec une connexion `clarity` : un appel, une ligne par chemin pour la veille de Paris, `releve_le` posé, la connexion notée `ok` ;
  - un second passage le même jour : zéro appel ;
  - deux niches sur la même boutique : un appel ;
  - 429 : aucune ligne, connexion `erreur` / `limite_jour`, étape `partiel` ou `erreur`, aucun second appel ;
  - réponse illisible : aucune ligne, `reponse_invalide` ;
  - sans connexion `clarity` : aucun appel, étape `fait` avec « aucune boutique » ;
  - `joursClarity` ne rend que l'espace demandé et les jours ≥ `depuis` ;
  - `lienCarteClarity` vaut `https://clarity.microsoft.com/projects/view/abc123def/heatmaps` pour un projet valide, `null` sans connexion.
- [ ] **Step 3 : lancer.** `npx vitest run src/lib/sites/clarity.test.ts`. Expected : FAIL.
- [ ] **Step 4 : écrire `src/lib/sites/clarity.ts`**, et l'étape `{ nom: "clarity", executer: releverClarity }` après `ventes_propose` avec un commentaire : « un appel par store et par jour, 10 permis par projet ».
  - Upsert `onConflict: "espace_id,boutique,jour,url"`.
  - On s'arrête avant l'échéance (`reste: true`).
  - Le détail donne le slug et le nombre de pages, jamais un secret.
- [ ] **Step 5 : lancer.** `npx vitest run src/lib/sites/clarity.test.ts src/lib/nuit src/lib/espaces/migration.test.ts src/app/api/cron/nuit`. Expected : PASS.
- [ ] **Step 6 : commit.** `git commit -m "feat(clarity): cortex_clarity_jours and the nightly per-store read"`

---

### Task 4: Réglages, ligne Microsoft Clarity

**Files :**
- Create : `src/app/(app)/reglages/actionsClarity.ts` ("use server"), `actionsClarity.test.ts`
- Create : `src/app/(app)/reglages/ConnexionClarity.tsx`, `ConnexionClarity.test.tsx`
- Modify : `src/app/(app)/reglages/ConnexionsIlot.tsx` (la ligne, après Meta), et l'endroit qui traduit les codes d'erreur des lignes (`texteEtat` de `LigneConnexion.tsx` ou son équivalent), avec les 4 phrases Clarity

**Interfaces :**
- Consumes : `enregistrerConnexion`, `testerConnexion`, `retirerConnexion`, `listerConnexions` ; les stores Shopify reliés (`listerConnexions("shopify")`).
- Produces :
  - `type EtatClarity = { admin: boolean; boutiques: string[]; lignes: { id: string; boutique: string; statut: StatutConnexion; detail: string | null; verifie_le: string | null }[] }` ;
  - `etatClarity()`, `connecterClarity(form: { boutique: string; projet: string; jeton: string })`, `testerClarity(id: string)`, `retirerClarity(id: string)`, qui rendent `{ ok: true; etat: EtatClarity } | { ok: false; raison: string }` ;
  - `LigneClarity({ clarity, ici, onEtat })` et `clarityVisible(c: EtatClarity, ici: boolean)`, sur le modèle de `LigneMeta` et `metaVisible`.

- [ ] **Step 1 : tests.**
  - `actionsClarity.test.ts` (`fauxHeberge`) :
    - un non-admin ne peut pas connecter ;
    - une boutique absente des stores Shopify reliés est refusée ;
    - un projet ou un jeton hors motif est refusé avant tout appel ;
    - la connexion enregistre `compte` = boutique, et le secret n'apparaît dans aucun état rendu.
  - `ConnexionClarity.test.tsx` (`renderToStaticMarkup`) :
    - le libellé « Microsoft Clarity » ;
    - une sous-ligne par store connecté, avec son statut ;
    - « Connecter » ouvre la fenêtre (store choisi parmi `boutiques`, ID du projet, jeton) ;
    - le code `limite_jour` affiche sa phrase ;
    - aucun jeton dans le HTML.
- [ ] **Step 2 : lancer.** Expected : FAIL.
- [ ] **Step 3 : écrire** actions, composant et branchement. Même ton et mêmes gestes que Meta : Connecter, Tester, Déconnecter avec Oui / Non.
- [ ] **Step 4 : lancer.** `npx vitest run "src/app/(app)/reglages"`. Expected : PASS.
- [ ] **Step 5 : commit.** `git commit -m "feat(reglages): Microsoft Clarity line, one Data Export token per Shopify store"`

---

### Task 5: En ligne, règles pures

**Files :**
- Create : `src/lib/sites/en-ligne.ts` (pur), `src/lib/sites/en-ligne.test.ts`

**Interfaces :**
- Consumes : `PageVue` (`src/lib/propositions/ventesRegles.ts`), `JourClarity` (tâche 3, type seul).
- Produces :
  - `JOURS_EN_LIGNE = 28`, `MIN_SESSIONS_PAGE = 50`, `DEFILEMENT_FAIBLE = 40` ;
  - `type ResumeClarity = { jours: number; sessions: number | null; defilement: number | null; morts: number | null; rage: number | null; retours: number | null; tronquee: boolean }` ;
  - `resumeClarity(jours: JourClarity[]): ResumeClarity`. Chaque métrique est une moyenne pondérée par les sessions sur les jours où les deux sont connues, sinon `null`. `sessions` est la somme des jours connus, `null` si aucun ;
  - `type Proposition = { page: string; sessions: number; conversion: number; conversionStore: number; defilement: number }` ;
  - `proposer(pages: PageVue[] | null, clarity: Record<string, ResumeClarity> | null): Proposition | { raison: string }` ;
  - `raisonProposition(p: Proposition): string` ;
  - `cheminDemande(v: unknown, lues: string[]): string | null` ;
  - `plancheDePage(chemin: string, fichiers: string[]): string | null` : `/` vers le premier `Accueil*.dc.html`, `/products/…` vers `Produit*`, `/collections/…` vers `Collection*`, sans les fichiers `Mobile` ; sinon `null` ;
  - `pourcent(x: number): string` (`0,6`, `12`, une décimale au plus, sans le signe).

- [ ] **Step 1 : tests**, avec les valeurs exactes :
  - `proposer([{page:"/products/a",sessions:320,achats:2},{page:"/",sessions:500,achats:10}], {"/products/a": r({defilement:28})})` rend `{page:"/products/a", sessions:320, conversion:2/320, conversionStore:12/820, defilement:28}` ;
  - `raisonProposition` de ce résultat vaut « /products/a : 320 visites en 28 jours, 0,6 % de conversion contre 1,5 % pour le store, défilement moyen 28 %. » ;
  - 49 sessions, défilement 40, conversion égale à la moyenne : aucune proposition, « Rien à proposer : … » ;
  - store sans achat : « Rien à proposer : … » ;
  - `clarity` `null` ou sans défilement sur les pages ≥ 50 : « Cortex propose a besoin du défilement Clarity : connecte Clarity dans Réglages. » ;
  - `pages` `null` (repli) : « Cortex propose a besoin des sessions Shopify. » ;
  - deux candidates : la plus visitée ;
  - `resumeClarity` : deux jours (10 sessions à 20 %, 30 sessions à 60 %) donnent 50 ; un jour sans sessions est exclu des moyennes ; aucun jour donne des `null` et `jours: 0` ; `tronquee` vaut vrai si un jour l'est ;
  - `cheminDemande("//evil.com", ["/"])`, `cheminDemande("javascript:1", ["/"])`, `cheminDemande("/x".repeat(1000), ["/"])` et `cheminDemande("/absente", ["/"])` valent `"/"` ; `cheminDemande("/p", ["/", "/p"])` vaut `"/p"` ; `cheminDemande(undefined, [])` vaut `null` ;
  - `plancheDePage("/products/a", ["Accueil.dc.html","AccueilMobile.dc.html","Produit.dc.html"])` vaut `"Produit.dc.html"` ; `plancheDePage("/pages/contact", […])` vaut `null`.
- [ ] **Step 2 : lancer.** `npx vitest run src/lib/sites/en-ligne.test.ts`. Expected : FAIL.
- [ ] **Step 3 : écrire `en-ligne.ts`.** Aucune division par 0 : une page à 0 session n'est jamais candidate.
- [ ] **Step 4 : lancer.** Expected : PASS.
- [ ] **Step 5 : commit.** `git commit -m "feat(sites): pure rules of the En ligne tab, Cortex propose and the page parameter"`

---

### Task 6: Repli Shopify et chargement de l'onglet

**Files :**
- Modify : `src/lib/integrations/shopifyVentes.ts` (`lireCommandesParPage`), et le test qui couvre `lirePagesVisitees`
- Create : `src/lib/sites/en-ligne-serveur.ts` (server-only), `src/lib/sites/en-ligne-serveur.test.ts`

**Interfaces :**
- Consumes : `lirePagesVisitees`, `boutiquePourNiche`, `listerConnexions`, `joursClarity`, `lienCarteClarity`, `resumeClarity`, `proposer`, `cheminDemande`, `decaler`, `jourParis`.
- Produces :
  - `lireCommandesParPage(boutique: string): Promise<{ page: string; commandes: number }[]>`. Requête validée en vrai le 07/12 : `orders(first: 50, after: $apres, query: "created_at:>='<28 jours>'", sortKey: CREATED_AT) { nodes { test cancelledAt customerJourneySummary { lastVisit { landingPage } } } pageInfo { hasNextPage endCursor } }`, 4 pages au plus comme `lireCommandesOuvertes`. Les commandes de test et annulées sont exclues, une URL devient un chemin par `cheminDe`, et une commande sans parcours n'est comptée nulle part ;
  - `type PagesEnLigne = { genre: "sessions"; lignes: PageVue[] } | { genre: "commandes"; lignes: { page: string; commandes: number }[] } | { genre: "pas_relie" } | { genre: "panne" }` ;
  - `type ClarityEnLigne = { genre: "pas_connecte" } | { genre: "panne" } | { genre: "lu"; parPage: Record<string, ResumeClarity>; lien: string | null }` ;
  - `type DonneesEnLigne = { boutique: string | null; pages: PagesEnLigne; choisie: string | null; clarity: ClarityEnLigne; propose: Proposition | { raison: string } }` ;
  - `chargerEnLigne(espace: string, niche: string, pageDemandee: unknown): Promise<DonneesEnLigne>`.

- [ ] **Step 1 : tests.**
  - `lireCommandesParPage` (même faux Shopify que `lirePagesVisitees`) :
    - deux commandes sur `/products/a`, une de test, une annulée, une sans parcours : `[{page:"/products/a",commandes:2}]` ;
    - une réponse sans `nodes` lève `reponse_invalide`.
  - `chargerEnLigne` (`fauxHeberge`, Shopify et `src/lib/sites/clarity` mockés par `vi.mock`) :
    - sans boutique : `pas_relie`, aucun appel Shopify ;
    - `scope_read_reports` : `genre: "commandes"`, proposition « … besoin des sessions Shopify. » ;
    - une autre erreur : `panne` ;
    - pas de connexion `clarity` : `pas_connecte` ;
    - `joursClarity` qui lève : `clarity.genre === "panne"`, jamais `lu` à vide ;
    - `?page=//evil.com` : `choisie` = la première page lue.
- [ ] **Step 2 : lancer.** Expected : FAIL.
- [ ] **Step 3 : écrire** `lireCommandesParPage` et `chargerEnLigne`. Clarity lit `depuis = decaler(jourParis(Date.now()), -JOURS_EN_LIGNE)`, puis regroupe par `chemin`.
- [ ] **Step 4 : lancer.** `npx vitest run src/lib/sites/en-ligne-serveur.test.ts src/lib/integrations/shopifyVentes`. Expected : PASS.
- [ ] **Step 5 : vrai schéma.** Relancer la requête de `lireCommandesParPage`, exactement comme le code l'envoie, en lecture sur le store de doudou-peluche (`_Scripts/shopify_token.sh doudou-peluche`, puis `~/.shopify-doudou-peluche.env`). Expected : aucune erreur, `lastVisit.landingPage` en URL complète. Ledger.
- [ ] **Step 6 : commit.** `git commit -m "feat(sites): En ligne loader, Shopify landing pages with the orders fallback, Clarity per page"`

---

### Task 7: Onglet En ligne

**Files :**
- Create : `src/app/(app)/sites/[niche]/en-ligne/page.tsx`, `VueEnLigne.tsx`, `en-ligne.css`, `VueEnLigne.test.tsx`
- Modify : `src/app/(app)/sites/[niche]/OngletsAtelier.tsx` (5e onglet), ses appelants (`page.tsx`, `sections/page.tsx`, `marque/page.tsx`, `controles/page.tsx`), `OngletsAtelier.test.tsx`
- Modify : `src/app/(app)/sites/Sites.tsx` (`en_ligne`), `Sites.test.tsx`

**Interfaces :**
- Consumes : `chargerEnLigne`, `DonneesEnLigne` (tâche 6) ; `raisonProposition`, `plancheDePage`, `pourcent` (tâche 5) ; `chargerAtelier`, `enLigne`, `rangees`.
- Produces :
  - `ongletsAtelier(niche, tache, actif, enLigne = false)` ajoute « En ligne » (`/sites/<niche>/en-ligne?tache=`) en dernier si `enLigne`, et `OngletAtelier` gagne `"en_ligne"` ;
  - `VueEnLigne({ niche, d, tache, planches, theme })`. `theme` (type `BlocTheme | null`) est ajouté par la tâche 9 ; d'ici là, `null`.

- [ ] **Step 1 : tests** (`renderToStaticMarkup`) :
  - `OngletsAtelier.test` : 5 onglets si `enLigne`, 4 sinon ;
  - `Sites.test` : une carte `en_ligne` dit « Voir ce qui convertit » et mène à `/sites/<niche>/en-ligne` ;
  - `VueEnLigne.test` :
    - la liste des pages (page, sessions, achats, conversion) ;
    - en repli : « commandes » et la phrase read_reports, sans aucune conversion ;
    - `pas_relie` et `panne` : leur phrase seule ;
    - aucune page : « Aucune visite sur les 28 derniers jours. » ;
    - la page choisie : ses chiffres Clarity (défilement, clics morts, clics de rage, retours rapides, sur N jours), la phrase des cookies, le lien de la carte (`target="_blank"`, `rel="noreferrer"`) ;
    - Clarity `pas_connecte`, `panne`, ou page sans mesure : leur phrase, jamais « 0 % » ;
    - `tronquee` : la phrase des 1 000 lignes ;
    - la proposition et « Retoucher cette page » vers `/sites/<niche>?tache=<t>&planche=Produit.dc.html` ;
    - sans maquette : « Pas encore de maquette dans l'atelier : la retouche part d'une maquette. » ;
    - chaque ligne de page est un lien `?page=` encodé, sans autre hôte.
- [ ] **Step 2 : lancer.** Expected : FAIL.
- [ ] **Step 3 : écrire la page.**
  - Même squelette que `controles/page.tsx` : `Suspense`, puis `connection()`.
  - `notFound()` si la niche n'est pas en ligne (`enLigne(n)`), sur slug refusé ou niche absente.
  - La page ne passe pas par `chargerAtelier` : elle doit marcher sans maquette. Elle lit la dernière maquette (`etatSite(n, chantiersDe(u, { niche })).tache`) pour les onglets et « Retoucher ».
  - Onglets seulement s'il y a une maquette. Bouton principal de Mes sites : « Voir ce qui convertit ».
- [ ] **Step 4 : lancer.** `npx vitest run "src/app/(app)/sites"`. Expected : PASS.
- [ ] **Step 5 : commit.** `git commit -m "feat(sites): En ligne tab, landing pages, Clarity per page and Cortex propose"`

---

### Task 8: Retouche et métier `publier_theme` (relais)

**Files :**
- Modify : `src/lib/relais/chantiers.ts` (`Metier`, `Chantier`, `METIERS_LIBELLES`)
- Modify : `src/lib/relais/metiers.ts` (enfant de `maquette`, suppression du veto `auValider`, `publierTheme`)
- Modify : `src/lib/relais/maquette.ts` (`consigneCode` en retouche)
- Create : `src/lib/relais/publication.ts` (`consignePublication`), `src/lib/relais/publication.test.ts`
- Modify : `CarteMetier.tsx` (`publier_theme: null`), les tests de `metiers` et `maquette`

**Interfaces :**
- Produces :
  - `Metier` gagne `"publier_theme"` ;
  - `export type Publication = { theme: string; motif: "retouche" | "retour"; version: number | null }` ;
  - `Chantier` gagne `retouche?: true` et `publication?: Publication` ;
  - `consignePublication(c: Chantier): string`.

- [ ] **Step 1 : tests.**
  - `metiers` : valider une maquette d'une niche en ligne crée l'enfant `{ type: "code", niche, version, retouche: true }` au lieu de lever. Une niche pas en ligne : pas de `retouche`.
  - `maquette.test` : `consigneCode({…, retouche: true})` contient :
    - « 19 thèmes ou plus » et la phrase d'arrêt de la tâche 1 ;
    - `themeDuplicate`, « Retouche v<version> » et `processing` ;
    - « Ne touche jamais au thème publié » ;
    - la ligne Perf, et la recette § Retouche.

    Sans `retouche`, la consigne est inchangée (test d'égalité sur la sortie d'avant).
  - `publication.test` :
    - la consigne lit le MAIN avant tout ;
    - « déjà MAIN : déjà fait » ;
    - `theme_publish` et sa carte ;
    - « Ancien thème : <id> » sur sa propre ligne ;
    - « ne supprime jamais l'ancien thème » ;
    - « retour au thème d'avant » quand le motif est `retour`.
  - Le métier `publier_theme` refuse une niche inconnue ou sans store (comme `miseEnLigne.prete`). Son `nouveau` recopie `publication` tel quel.
- [ ] **Step 2 : lancer.** `npx vitest run src/lib/relais`. Expected : FAIL.
- [ ] **Step 3 : écrire.**
  - Dans `chantier`, l'enfant de `maquette` devient async et lit `getNiche` pour `enLigne`.
  - Le veto de `auValider` est retiré.
  - Les lignes de retouche de `consigneCode` remplacent « Livrables » par : « Livrables : la retouche poussée dans la copie non publiée, perf.json dans $CORTEX_RELAIS_SORTIE/toile/. Ne publie rien : la publication attend 5 sur 5 et le GO de Raji. »
  - `METIERS_LIBELLES.publier_theme` est sur le modèle de `mise_en_ligne`, avec le titre « Publier la retouche v<N> · <niche> » ou « Remettre l'ancien thème · <niche> ».
- [ ] **Step 4 : lancer.** `npx vitest run src/lib/relais "src/app/(app)/assistant"`. Expected : PASS.
- [ ] **Step 5 : commit.** `git commit -m "feat(relais): retouche codes on a duplicated live theme, publier_theme publishes one theme and reports the old one"`

---

### Task 9: Publier la retouche, remettre l'ancien

**Files :**
- Create : `src/lib/sites/publication.ts` (server-only), `src/lib/sites/publication.test.ts`
- Modify : `src/app/(app)/sites/[niche]/controles/page.tsx`, `VueControles.tsx`, `actions.ts`, `VueControles.test.tsx` (panneau de retouche si la niche est en ligne)
- Modify : `src/app/(app)/sites/[niche]/en-ligne/page.tsx`, `VueEnLigne.tsx`, et un `actions.ts` dans `en-ligne/` (bloc Thème)

**Interfaces :**
- Consumes : `Publication` (tâche 8) ; `etatSite`, `chantiersDe`, `lireTache`, `apercuStore`, `themeDeLApercu`, `controlesDeVersion`, `bonnes`, `lireVoyantMac`, `proposerChantier`, `confirmerTache`, `annulerTache`, `TERMINAUX`.
- Produces :
  - `type EtatPublication = { genre: "aucune" } | { genre: "en_cours"; id: string } | { genre: "arretee"; id: string } | { genre: "finie"; id: string; theme: string }`, sur la plus haute version de `publier_theme` de la niche ;
  - `etatPublication(lignes: LigneChaine[], niche: string): EtatPublication` ;
  - `codeRetouche(e: EtatSite, lignes: LigneChaine[]): LigneChaine | null`, le code fini de `e.tache` qui porte `retouche: true` ;
  - `ancienDuResultat(resultat: string | null): string | null` ;
  - `type PanneauRetouche = { bonnes: number; codee: boolean; publiee: boolean; etat: EtatPublication; horsLigne: string | null }` ;
  - `type BlocTheme = { etat: EtatPublication; ancien: string | null; horsLigne: string | null }` ;
  - `lancerPublication(u: string, niche: string, quoi: "retouche" | "ancien"): Promise<{ id: string }>`.

- [ ] **Step 1 : tests** (`fauxHeberge`, comme `src/lib/sites/mise-en-ligne.test.ts`).
  - `quoi: "retouche"`, vérifications dans cet ordre, chacune avec sa phrase et sans tâche créée :
    1. niche inconnue ;
    2. niche pas en ligne ;
    3. aucun code fini de la dernière version, ou code d'origine sans `retouche` ;
    4. publication en cours (`accord_demande` compris) ;
    5. aperçu sans `preview_theme_id` ;
    6. 4 sur 5 ;
    7. Claude Code hors ligne.

    Tout bon : une tâche `publier_theme` `{ theme, motif: "retouche", version }` confirmée. Une confirmation qui lève : tâche annulée.
  - `quoi: "ancien"` :
    - sans publication finie, ou avec un résultat sans ligne « Ancien thème » : « Ancien thème introuvable : rien à remettre. » ;
    - avec : une tâche `{ theme: <ancien>, motif: "retour", version: null }` ;
    - en cours : refus.
  - `ancienDuResultat` : « fait\nAncien thème : 123456789 » vaut `"123456789"` ; « Ancien thème : 12 » et « Ancien thème : 123456789 ; et » valent `null`.
  - `VueControles.test` : pour une niche en ligne, le panneau « Publier la retouche » et ses 6 états, avec leurs phrases fixées. « Mettre en ligne » est absent.
  - `VueEnLigne.test` : le bloc Thème, avec « Remettre l'ancien » et sa phrase si `ancien`, « Claude Code publie le thème. » si en cours, rien sinon.
- [ ] **Step 2 : lancer.** Expected : FAIL.
- [ ] **Step 3 : écrire.**
  - Le fil vient de la ligne de maquette `e.tache`, sinon de la ligne de la dernière publication, sinon « Maquette introuvable. ».
  - Le panneau de Contrôles ne s'affiche que sur la dernière version, comme au lot 4.
  - L'ancien se lit dans le résultat de la dernière publication finie (`lireTache(u, id, 0)`), côté serveur.
  - Les actions revalident tout par `lancerPublication`, puis `revalidatePath`.
- [ ] **Step 4 : lancer.** `npx vitest run src/lib/sites "src/app/(app)/sites"`. Expected : PASS.
- [ ] **Step 5 : commit.** `git commit -m "feat(sites): publish the retouche at 5 of 5, put the old theme back, each through its card"`

---

### Task 10: Vérification, relecture, mise en ligne

- [ ] **Step 1 : tout lancer.**
  - Run : `npx tsc --noEmit && npx vitest run && npx eslint "src/app/(app)/sites" "src/app/(app)/reglages" src/lib/sites src/lib/relais src/lib/integrations src/lib/nuit && npx next build`.
  - Expected : tout passe. Une erreur eslint dans un fichier que la branche ne touche pas se note, sans se corriger.
  - `gardefous.ts` n'est pas modifié : `scripts/classement-relais.mjs` ne bouge pas. S'il bouge : `npm run build:classement`, puis commit.
- [ ] **Step 2 : e2e hébergé.** Ajouter à `e2e/heberge/sites.spec.ts` :
  - un compte neuf ouvre `/sites/plaid/en-ligne` et `/sites/plaid/en-ligne?page=//evil.com` : page introuvable (plaid n'est pas en ligne), sans erreur ;
  - `/reglages` montre « Microsoft Clarity » au propriétaire de l'espace ;
  - `/sites` tient en 390 px.

  Puis : `NEXT_PUBLIC_SUPABASE_URL=http://127.0.0.1:3230 NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=sb_publishable_faux_cortex npx next build && npx playwright test --project=heberge e2e/heberge/sites.spec.ts`. Expected : PASS. Puis `npx next typegen`.
  - Si le port 3211 est pris par une autre session, attendre la fin de son processus, sans le tuer.
- [ ] **Step 3 : relecture de branche** par un relecteur neuf, sur Sonnet (règle de budget de Raji). Lui donner :
  - le paquet `review-package` de `origin/main...sites-v2-lot5` ;
  - la spec ;
  - ce plan et sa Review Focus ;
  - les lignes `Ruling:` du ledger.
- [ ] **Step 4 : sur GO de Raji** (push, déploiement et migration) :
  1. `git fetch`, puis rebase sur `origin/main` si main a bougé, puis tsc, vitest et `next build`. `ls supabase/migrations` : la migration du lot est la seule neuve, et son numéro est libre ;
  2. migration : copier `~/Documents/ecom-cockpit/supabase/.temp/` dans le worktree, puis `supabase migration list`. Seule celle du lot doit être en attente. Ensuite `supabase db push` ;
  3. la chaîne toute en `&&` : ancêtre, push sur main, `git archive origin/main`, copie de `~/Documents/ecom-cockpit-cerveau/.vercel/project.json`, `vercel deploy --prod --yes --archive=tgz` (mémoire « deploy »). Si l'ancêtre échoue, rebase puis retester, et recommencer.
- [ ] **Step 5 : contrôle de Raji en prod**, sur le store de doudou-peluche (en ligne) :
  - Réglages : connecter Clarity pour ce store (projet et jeton). « Tester » passe ;
  - le lendemain, l'onglet En ligne montre les pages Shopify et les chiffres Clarity de la veille. Le lien de la carte s'ouvre sur le projet ;
  - « Cortex propose » donne une page avec sa raison, ou dit pourquoi pas ;
  - une retouche : valider une version, le code tourne sur une copie (« Retouche vN »), Contrôles se refait, « Publier la retouche » à 5 sur 5 passe par la carte. Ensuite, « Remettre l'ancien » ;
  - le snippet Clarity : bandeau refusé, aucune requête `clarity.ms`.
- [ ] **Step 6 : fermer.**
  - `pgrep -fl ~/Dev/cortex-chantiers/sites-v2-lot5` doit être vide ;
  - puis `git worktree remove --force` et `git branch -D sites-v2-lot5`, une fois vérifié qu'elle est dans `origin/main` ;
  - noter le commit en prod dans la mémoire `cortex-sites-v2-maquette` et sa ligne d'index.
