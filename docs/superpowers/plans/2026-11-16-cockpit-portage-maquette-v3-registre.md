# SDD ledger — plan: /Users/rajirahoui/Documents/Ecom Brain/docs/superpowers/plans/2026-11-16-cockpit-portage-maquette-v3.md

Worktree: ~/Documents/ecom-cockpit-design (branche design-v3, base main bcdc537)
Spec: maquette canvas https://claude.ai/artifact/4ZP1p6xsGnLcy3kpnX6F6F v17, copie design/maquette-v3/

Task 0: complete (commit 02765ed, fait par le contrôleur : copie de fichiers, aucune logique)
Ruling: Task 0 exécutée par le contrôleur, pas d'agent — pure copie + npm i — coût si faux : nul, vérifié (28 planches, 17 icônes).
Ruling: main a reçu bcdc537 (Netlify, Supabase, storage.ts, proxy.ts) avant le worktree — API vault inchangée (listNiches, getNiche, listCampagnes, getCampagne, getBrief, libelleEtape) — si faux : signatures à réajuster tâche par tâche.

## Pré-vol
| Tâches | Partagé | Constat |
|---|---|---|
| T1 / T2 | ui.css, noms de composants, vitest.config | T2 lit ui.css produit par T1 ; ordre correct |
| T2 / T3 | CLI --sortie --scope pour Sidebar | interface ajoutée au plan ; la forme page (Suspense/vals) est à adapter en composant par T3 |
| T2 / T4-T12 | dossiers de route | Ruling ci-dessous : le convertisseur écrit sous src/app/(app)/ |
| T3 / T4 | test fixme du style qui fuit | T3 le pose, T4 l'active : cohérent |
| T3 / T4-T12 | groupe (app), layout Shell | T3 crée le groupe avant toute page : cohérent |
| T4 / T5 | TacheLigne, TacheListe | T4 crée TacheLigne, T5 supprime TacheListe : cohérent |
| T3 / T6 | e2e/lecture.spec.ts campagnes | T3 passe au Set de href ; ancienne page encore là en T3 : 3 liens, tient |
| T12 / reglages | contrôle Supabase réécrit par bcdc537 | T12 doit lire la version courante de reglages/page.tsx |
| T13 / tous | PAGES, captures, merge | merge sur main = arrêt pour accord de Raji |
| T1 | tests vs code | cohérent (renderToStaticMarkup, esbuild jsx automatic à configurer) |
| T2 | tests vs règles | cohérent |
| T3 | fichiers créés vs touchés | cohérent ; imports @/app/ à recâbler après git mv |
| T4-T12 | e2e visiter() + assertions propres | aucun test vide |

Ruling: le convertisseur écrit dans src/app/(app)/<route>/ pour toutes les routes sauf /connexion (src/app/connexion/) — le groupe (app) porte le Shell (T3) — si faux : déplacer les fichiers générés.
Ruling: Task 13 Step 5 (merge sur main) attend l'accord explicite de Raji — main est partagé avec une autre session (bcdc537) — coût si faux : aucun, simple attente.
Task 1: dispatched (BASE 02765ed, implementer af0fbb6fe027eab65, sonnet)
Task 1: implementer DONE_WITH_CONCERNS (09b2dbf)
Ruling: tsc exige `npx next typegen` avant `npx tsc --noEmit` dans le worktree (types PageProps générés) — vérifié, exit 0 — à dire à chaque implémenteur.
Ruling: .btn-sm = min-height 40px, padding 0 16px, font 500 13px (3 écrans Compte/Equipe/Reglages contre 2 Assistant à 14px) — majorité — si faux : Assistant garde 14px en variante locale, aucun écart visuel.
Ruling: option vitest esbuild.jsx à retirer si la JSX marche sans (sortie de test propre) — exigence du plan inutile — coût nul.
Ruling: convertisseur (T2) : la règle .btn d'une planche de la table Taille est supprimée seulement si elle égale .btn fusionnée avec .btn-sm/.btn-lg, sinon variante locale gardée — sinon Assistant (14px) et Connexion (48px, rayon 14, 15px, pleine largeur) perdraient leurs valeurs.
Task 1: review 1 : spec ❌ (2 Important) — .btn-sm sans font 13px ; option vitest esbuild ignorée (sortie bruitée)
Ruling: finding vitest (contredit le plan qui imposait esbuild.jsx) — retenu : remplacer par l'option que la version installée honore ou retirer si inutile — sortie propre exigée — coût nul.
Task 1: ⚠️ relevé par sélecteur : présent dans task-1-report.md (vérifié par le contrôleur, lignes 31-111) — pas un trou.
Task 1: minor (deferred): Seg md = 38px, Niches veut 36px + boutons transparents (variante locale au portage de Niches)
Task 1: minor (deferred): EnTete sans actions = ligne flex au lieu de colonne (Recherche), visuellement équivalent
Task 1: minor (deferred): Kpi valeur en mono non confirmée sur Contenu (placeholders)
Task 1: minor (deferred): Fenetre sans piège de focus ni retour du focus ; pas de tests Interrupteur/Fenetre/Kpi/Tableau/Onglets/Card
Task 1: fix round 1/5 (2 addressed, 0 open — btn-sm 13px ; vitest config .mts sans option esbuild ; commits 09b2dbf..98c6382)
Task 1: minor (deferred): vitest.config.mts utilise import.meta.dirname (Node >= 20.11) ; Node local v22 et Netlify NODE_VERSION 22, pas de risque actuel
Task 1: complete (commits 02765ed..98c6382, review clean)
Task 2: dispatched (BASE 98c6382, implementer a50b6c03b501b33f9, opus)
Task 2: implementer DONE_WITH_CONCERNS (2701bea)
Ruling: CSS de page imbriqué sous :where(.<scope>) au lieu de .<scope> — reproduit la cascade de la maquette (a{color} sous .btn-p) tout en cloisonnant ; une variante locale gagne par ordre (CSS de page après ui.css) — si faux : variante locale battue par la bibliothèque, visible en capture.
Ruling: cadre = tout ce qui suit la colonne Sidebar (pas seulement main + frères) — Assistant imbrique main — même sortie ailleurs.
Ruling (correction T2): Card accepte href (rend Link avec .card) et as="button" ; le convertisseur émet <Card href> pour un a et <Card as="button"> — 7 cartes cliquables sinon hors type.
Ruling (correction T2): Icone accepte style et className — 9 icônes stylées.
Ruling (correction T2): planche sans Sidebar (Connexion) : le div de scope porte le style complet de la racine, sans display: contents — sinon la mise en page flex de Connexion est perdue.
Ruling (correction T2): pas de {" "} quand le parent déclare en style inline display flex/inline-flex/grid/inline-grid (les blancs n'y sont pas rendus) — ~700 lignes de bruit en moins, rendu identique.
Task 2: review 1 : spec ✅, 2 Important — blancs dans table/thead/tbody/tr (erreur React, 27 sites, 8 écrans) ; &nbsp; réduit en espace (\s JS)
Ruling: Important 1 en partie imposé par le plan (règle des blancs sans exception tableau) — corrigé : aucun nœud blanc dans table/thead/tbody/tfoot/tr/colgroup — la norme HTML l'interdit.
Ruling: Minor 3 (attributs numériques en chaîne, TS2322 sur 5 écrans) promu en correction — chaque tâche d'écran le paierait.
Ruling: Minor 6 (CLI écrase sans prévenir) promu en correction : refus si le fichier existe, sauf --force — protège le travail de portage.
Ruling: remplace l'arbitrage Connexion : planche sans Sidebar → on garde l'élément racine lui-même (style, classe, aria) dans le div de scope en display: contents — couvre aussi Sidebar (nav.sb-root, aria-label, focus) ; props typés sans unknown.
Task 2: minor (deferred): cas latents non présents dans les 22 planches (&amp;copy; décodé, pre réduit, blanc tête/queue d'un élément en ligne, href planche avec #/?, @import, :root sous :where, trous dans le style racine, style/script dans le corps)
Task 2: ⚠️ ordre CSS : ui.css doit précéder les feuilles de page (variante locale gagne par l'ordre avec :where) — à vérifier en e2e à la tâche 4 (premier écran porté).
Task 2: fix round 1/5 (8 addressed, 0 open — blancs tableau, nbsp, Card href/button, Icone style, racine sans Sidebar, blancs flex/grid, attributs numériques, CLI --force ; commits 2701bea..90de919)
Task 2: minor (deferred): Card href passe toujours par next/link, même externe (maquette : liens internes seulement)
Task 2: minor (deferred): ~159 {" "} restent sous des parents rendus flex par une classe (inoffensif)
Task 2: complete (commits 98c6382..90de919, review clean)
Task 3: dispatched (BASE 90de919, implementer a7a330e79ee7af4fa, sonnet)
Ruling: T3 ajoute un <main> minimal aux anciennes pages (commentaire « remplacé au portage de l écran ») pour que visiter() reste vert ; le Shell ne porte pas de main — retiré écran par écran.
Task 3: implementer DONE (d61ed06) ; capture socle-1440 vérifiée par le contrôleur : barre conforme
Task 3: review 1 : spec ✅, quality Approved, 0 Important
Task 3: minor (deferred): listbox/menu sans flèches ni retour du focus, aria-controls absent (hérité de la maquette)
Task 3: minor (deferred): menu compte sans prefetch={false} vers /compte /equipe /connexion (404 de préchargement jusqu'à T12)
Task 3: minor (deferred): fragments et {" "} morts dans Sidebar.tsx ; Suspense fallback={null} de la colonne (saut possible)
Task 3: complete (commits 90de919..d61ed06, review clean)
Task 4: dispatched (BASE d61ed06, implementer afb3639a7de05b2bf, sonnet)
Task 4: implementer DONE_WITH_CONCERNS (b87b650) ; capture p-accueil-1440 vue par le contrôleur : conforme à la maquette
Ruling: la carte « Reprendre là où on s'est arrêté » (64,90 €, contenu de maquette) porte <Exemple /> — contrainte globale « aucun chiffre de maquette sans étiquette » > « cinq étiquettes » de la tâche (oubli du plan) ; le test e2e compte 6.
Ruling: prop prefetch ajoutée à Btn et Card (liens vers routes pas encore portées) — retirée au portage de chaque route.
Ruling: tâches faites visibles barrées si datées des 7 derniers jours ou plus tard, faites sans date masquées — choix de l'implémenteur, documenté dans groupesTaches — sans incidence sur la donnée.
Task 4: review 1 : spec ❌ — carte Reprendre sans Exemple (compte e2e à 6) ; grille Niches à 2 colonnes à 390 px coupe les noms
Task 4: ⚠️ course e2e sur le vault : résolu, playwright.config workers: 1 (exécution séquentielle) — pas un trou
Ruling: grille Niches de l Accueil : 2 colonnes sous 900 px comme la maquette, 1 colonne sous 560 px (téléphone) en plus — règle mobile d abord (80 % du trafic) — retouche commentée.
Task 4: minor (deferred): pas de test aux bornes -7/-8 j ni de passage d'année dans groupesTaches
Task 4: minor (deferred): tachesDues devenu inutile (à retirer avec TacheListe en T5)
Task 4: minor (deferred): champ de recherche et ⌘K inertes sans Exemple ; boutons À trancher 40 px sans flèches ; test d'ordre CSS textuel
Task 4: fix round 1/5 (2 addressed, 0 open — Exemple sur Reprendre, grille Niches téléphone ; commits b87b650..ffa6ed9)
Task 4: minor (deferred): boundingBox()! sans toBeVisible avant ; seuil 300 px à ~10 px de marge
Task 4: complete (commits d61ed06..ffa6ed9, review clean)
Task 5: dispatched (BASE ffa6ed9, implementer a8d05e87ea3e50fda, sonnet)
Task 5: implementer DONE (96e8e6a) ; capture fiche chat vue par le contrôleur : barre Pipeline sans libellés, lignes de tâches à 74 px au lieu de 52
Ruling: la barre Pipeline libellée de la fiche (11 étapes, 8 px, libellés 11 px, Niche.dc.html) est restaurée via une variante de la bibliothèque : Etapes reçoit `libelles?: boolean` (noms Anti-doublon … Feedback) — un motif, un composant ; la remplacer par la barre simple perd du contenu de maquette.
Ruling: la légende statique « Pipeline : 0 anti-doublon, 2 brief, 4 design, 7 SEO, 8 ship gate, 9 lancement » (Niches.dc.html:53) est remise : texte statique, rien ne justifie de la retirer ; seules les puces faits partent (aucune source).
Ruling: le bouton « Ajouter » de l'en-tête du bloc Tâches (maquette) ouvre le formulaire d'ajout (îlot NicheIlot) au lieu d'un formulaire toujours affiché en bas.
Ruling: tolérance de 1 px sur la largeur de la barre latérale (248,6 px réels, flex de la maquette) — acceptée.
Task 5: review 1 : spec ❌ — barre Pipeline sans libellés, légende retirée, Ajouter absent de l'en-tête, espacement des tâches non corrigé, cartes Ship gate sans Exemple
Ruling: TacheLigne reçoit une variante `serree` (padding 4px 10px, Niche.dc.html:82) ; défaut 6px 10px (Main.dc.html:97) — les deux planches diffèrent, une valeur unique fausserait l'un des écrans.
Ruling: onglet Ship gate : chaque carte de porte porte <Exemple /> (chiffres de maquette : 27 sur 27, position 62 à 79).
Ruling: test p-accueil « cartes niche » : attente de visibilité avant count/boundingBox (instable sous Suspense) — corrigé dans ce tour.
Task 5: minor (deferred): classes locales etage/rond/ligne de NouvelleIlot (un seul écran, acceptable)
Task 5: fix round 1/5 (6 traités, commit 59f0c7c) — mais min-height serree réduite à 48 pour tenir un plafond de 56 px fixé à tort par le contrôleur
Ruling (correction du contrôleur): la planche donne 60 px par ligne (min-height 52 + padding 4+4, content-box) ; serree garde min-height 52 et le test e2e tolère jusqu'à 62 px — mon plafond de 56 était une erreur de calcul.
Task 5: fix round 2/5 (1 traité : serree à 52 px, commit 6bd040c) ; capture fiche vue : conforme
Task 5: fix rounds 1-2/5 (7 addressed, 0 open ; commits 96e8e6a..6bd040c) ; mobile vu : libellés masqués sous 900 px comme la maquette
Task 5: minor (deferred): la règle .lbl{display:none} sous 900 px vit dans p-niche.css alors que la variante libelles est dans la bibliothèque (à remonter dans ui.css si un 2e écran l'utilise)
Task 5: minor (deferred): le formulaire d'ajout reste ouvert après un ajout réussi
Task 5: complete (commits ffa6ed9..6bd040c, review clean)
Task 6: dispatched (BASE 6bd040c, implementer a5a748b0e17be4744, sonnet)
Ruling: captures rangées dans .superpowers/captures/ (ignoré par git) — Playwright vide test-results/ à chaque lancement, les captures de T6 ont été effacées par la suite e2e finale.
Task 6: implementer DONE (1128474) ; captures Recherche et Campagne vues : conformes, classeur réel rendu
Ruling: étiquettes de l'en-tête propres à la campagne 28 (Early et Proof, Prix plancher 40 €) retirées — en-tête lié aux vraies données, des étiquettes fictives y tromperaient.
Ruling: classe .md de Markdown renommée md-doc (collision avec .md de Fenetre dans ui.css) — accepté.
Ruling: ton du canal par inclusion (contient « Meta » → b, contient « Google » → ok, les deux → n) — les vrais canaux portent un complément (« Meta (interruption) »).
Task 6: review 1 : spec ❌ 1 Important — ton du canal par égalité stricte ; fix 151179f (tonCanal + test)
Task 6: minor (deferred): pastille ajoutée au type partagé ItemNav (Seg l'ignore) ; boutons Excel inertes sans Exemple ; ligne de pied « Marge calculée » sur données réelles ; classe span2 avec span 3 ; commentaires prefetch à retirer
Ruling: maquette mobile v21 publiée par la session parallèle (ecom-brain-d3, au repos) qui a écrit dans le plan une note à la tâche 4 (« recopier les 22 planches, reprendre Sidebar/Shell ») ; la tâche 4 était déjà finie — insertion d'une tâche 6b de synchronisation après la tâche 6, avant T7 ; T7-T12 portent directement les planches v21.
Ruling: pastille « 2 » d'Actions retirée aussi dans la barre d'onglets mobile — même règle « aucun chiffre de maquette sans étiquette » que le bureau.
Task 6: fix round 1/5 (1 addressed, 0 open — tonCanal par inclusion ; commits 1128474..151179f)
Task 6: complete (commits 6bd040c..151179f, review clean)
Task 6b: dispatched (BASE 151179f, implementer a1eca0eefc582b6a0, sonnet) — synchronisation maquette mobile v21
GO de Raji (16/11, « tu peux ») pour fusionner design-v3 sur main. Ruling: fusion après revue validée de 6b (mobile complet), puis fusions successives au fil des écrans et une dernière en T13 ; à chaque fusion : arbre de main propre, curl 3210 = 200, arrêt si conflit.
Task 6b: implementer DONE (471b548, a656f18) ; captures mobiles vues par le contrôleur (Accueil, feuille Menu, Campagne) : conformes à la spec mobile
Ruling: ajouts acceptés — sélecteur .sbw ~ * > main (main sous un div display: contents), aria-label « Compte de Raji » sur l'avatar, convertisseur accepte liste[$index].champ (planche Equipe v21), props EnTete classeActions et Tableau classeBoite.
Task 6b: review 1 : spec ❌ 1 Important — la feuille Menu se rouvre au retour sur la route d'ouverture (menuPour jamais remis à zéro)
Ruling: Minor 1 promu — p-campagne.css a perdu des règles .seg hors media query : bureau à vérifier au pixel (capture 1440 avant/après), règles rendues si écart — contrainte « bureau inchangé ».
Ruling: Minor 3 promu — le test « bas de main » doit prendre l'élément visible au bord bas le plus grand, pas le dernier du DOM ; ce garde-fou sert à toutes les tâches suivantes.
Task 6b: minor (deferred): aria-modal sans piège de focus ; test /recherche/[id] dupliqué hors de ROUTES
Task 6b: fix round 1 livré (af045eb) : feuille Menu, segments campagne bureau (bbox None), basLibre
Task 6b: fix round 1/5 (2 addressed : feuille Menu, basLibre ; 1 open : p-campagne.css revenu à l'état d'avant 6b, bloc mobile v21 perdu — vérifié par le contrôleur sur le diff)
Ruling: p-campagne.css = deux règles .seg hors media query (identité bureau) + bloc @media 900 v21 complet ; la règle locale .cr à 560 px part (v21 couvre .cr).
Task 6b: fix round 2/5 (1 addressed, 0 open — p-campagne.css = v21 + 2 règles bureau, vérifié par le contrôleur sur git diff a656f18..8d31e28, bbox 1440 None ; commits af045eb..8d31e28)
Task 6b: complete (commits 151179f..8d31e28, review clean)
Fusion 1 sur main : 514c508 (design-v3 jusqu'à 8d31e28), suite complète verte avant fusion (lint 0, tsc 0, vitest 164, e2e 77). Copie de travail de main : modifications non commitées de la session parallèle (proxy.ts, hosted-access.ts, storage.ts, README, src/app/connexion/route.ts) intactes, aucun fichier commun.
Incident: le next dev de Raji (PID 25484) sert un graphe périmé après la fusion (RSC référence src/components/Nav.tsx supprimé ; /recherche et /reglages en 404). Redémarrage refusé au contrôleur (processus de Raji) : demandé à Raji (Ctrl+C, npm run dev).
Ruling (T12): src/app/connexion/route.ts (POST, session parallèle, non commité) occupe le segment /connexion ; un page.tsx ne peut pas cohabiter avec route.ts — à la tâche 12, relire l'état de main et porter l'écran Connexion sans casser cette authentification (piste : page.tsx GET qui reprend la maquette + action de formulaire vers le POST existant, ou habiller pageConnexionCortex) ; jamais écraser le travail non commité de l'autre session.
Task 7: dispatched (BASE 8d31e28, implementer a5256d1fb4a384212, sonnet)
Netlify (16/11) : https://cortex-ecom-cockpit.netlify.app/ = verrou mot de passe (401) du commit 7c763af poussé par ChatGPT sur origin/main ; main local diverge (514c508 local, 7c763af distant, mêmes changements non commités dans la copie de main). Décision de Raji : mise en ligne à la fin du portage (réconcilier main avec origin/main puis push, GO donné pour ce push final). T12 habille le verrou avec l'écran Connexion de la maquette, sans retirer l'authentification.
Task 7: implementer DONE (8c248b7) avec 3 écarts de rendu signalés, traités avant revue :
Ruling: EnTete reçoit une prop d'alignement (centre) pour Contenu — variante de planche = prop de bibliothèque.
Ruling: la bordure de la dernière ligne de tableau de Contenu est rétablie par une règle locale commentée (ui.css .tbl tr:last-child l'efface, la planche la garde).
Ruling: couleur des liens de Seg et Onglets fixée dans ui.css, survol compris, avec une spécificité qui bat :where(.p-x) a:hover — corrige tous les écrans d'un coup (la maquette utilise des button, sans couleur de lien).
Ruling: prefetch={false} sur /assistant et /assistant/nouveau accepté (404 en console), à retirer en T11 ; lienAvec (src/lib/url.ts) et Seg mono acceptés sous réserve de revue.
Task 7: corrections avant revue livrées (9aaa5dc) ; captures Contenu et Ventes vues : conformes ; étiquette Exemple de page placée devant les segments, pas au titre (à juger en revue)
Task 7: review 1 : spec ✅, quality Approved
Task 7: minor (deferred): alias redondant off = brut dans contenu/page.tsx ; règles de couleur forcées qui dupliquent les couleurs de base (commentées)
Task 7: complete (commits 8d31e28..9aaa5dc, review clean)
Fusion 2 sur main : 03ff5ae (design-v3 jusqu'à 9aaa5dc)
Serveur 3210 : plus aucun next dev au moment de la fusion 2 ; relancé par le contrôleur en arrière-plan (npm run dev dans ~/Documents/ecom-cockpit) ; 8 routes en 200 avec la barre latérale.
Task 8: dispatched (BASE 9aaa5dc, implementer a3a0e38dec119f8e1, sonnet)
Task 8: implementer DONE (ea29a03) ; captures Google 1440, Google et Meta 390 vues : conformes
Task 8: review 1 : spec ✅, 1 Important — Kpi impose 28 px au chiffre, cartes 3 à 6 px trop hautes (planches à 26 et 24 px)
Ruling: Kpi reçoit `taille?: number` (défaut 28, inchangé ailleurs) qui pilote la taille du chiffre ; plus de span de taille dans les pages.
Ruling: Minor 1 promu — barre d'onglets Google à 390 px : l'onglet Explorateur doit être atteignable (défilement horizontal de .tabs) ; test e2e mobile qui le rend visible et le clique.
Task 8: minor (deferred): indentation du convertisseur décalée dans Tableau (google/page.tsx:183, 256)
Task 8: fix round 1/5 (2 addressed, 0 open — Kpi taille, onglets Google atteignables ; commits ea29a03..34ca0af)
Task 8: minor (deferred): le test mobile des onglets n'affirme pas le défilement lui-même (click() fait défiler) ; titre « se atteint » ; table Bibliothèque du plan sans Kpi taille
Task 8: complete (commits 9aaa5dc..34ca0af, review clean)
Fusion 3 sur main : 7811673 (design-v3 jusqu'à 34ca0af)
Task 9: dispatched (BASE 34ca0af, implementer a3a2e74c38a1de85d, sonnet)
Task 9: implementer DONE (44fd51c) ; captures Créas et Série 1440 vues : conformes
Task 9: review 1 : spec ✅, quality Approved
Task 9: minor (deferred): EnTete 6 px entre titre et étiquettes contre 8 px sur Serie (prop ou commentaire à trancher en revue finale) ; îlot SerieIlot plus gros que nécessaire (EnTete, cartes) ; Exemple sur sa propre ligne entre les deux boutons sur mobile Serie ; enveloppe Contenu inutile dans serie/page.tsx
Task 9: complete (commits 34ca0af..44fd51c, review clean)
Fusion 4 sur main : 3d4cd5d (design-v3 jusqu'à 44fd51c)
Task 10: dispatched (BASE 44fd51c, implementer a13baecbb7b4434b2, sonnet)
Task 10: implementer DONE (b6e4b4b) ; capture Actions articles 1440 vue : conforme
Task 10: review 1 : spec ✅, quality Approved ; store de module sûr en SSR (instantané serveur null, écriture au clic seulement)
Task 10: minor (deferred): la décision Approuver/Refuser persiste à travers la navigation client jusqu'au rechargement (fournisseur + contexte plus propre) ; RUNS[1].etat/ton morts ; pas de role="status" sur le résultat ; pas de test du chemin Refuser
Task 10: complete (commits 44fd51c..b6e4b4b, review clean)
Fusion 5 sur main : b4acde5 (design-v3 jusqu'à b6e4b4b)
Task 11: dispatched (BASE b6e4b4b, implementer aee414c8ebb571fc5, sonnet)
Task 11: implementer DONE_WITH_CONCERNS (a82559a) — e2e 22,5 min avec 3 échecs mobiles ; contrôleur : p-recherche seul 10 s, suite complète 133 passés 0 échec en 3,4 min sur a82559a → charge machine (Codex Computer Use, load 7,9), pas une régression
Task 11: captures Assistant et Nouveau 1440 vues : conformes
Constat : la copie de travail non commitée de main = exactement origin/main 7c763af (7 fichiers identiques : README, hosted-access.ts + test, storage.ts + test, proxy.ts, connexion/route.ts). Réconciliation finale sans perte : rétablir ces fichiers puis fusionner origin/main.
Ruling: T12 découpée — 12a Réglages, Compte, Équipe (sonnet) ; 12b Connexion sur le vrai verrou (opus), après fusion d'origin/main (7c763af) dans design-v3 pour travailler sur l'authentification réelle.
Ruling (12b): primitives de sécurité de ChatGPT intactes (motDePasseValide, creerSessionCortex, accesCortex, attributs du cookie, durée) ; seul le transport change : page Next /connexion à la maquette (GET), POST déplacé vers /connexion/session (route.ts), erreur par 303 vers /connexion?erreur=1 ; proxy en mode hébergé : GET HTML sans session → redirection /connexion ; laissent passer sans session seulement /connexion (GET), /connexion/session (POST) et les fichiers statiques nécessaires à la page ; tests unitaires du proxy. Champs factices de la maquette (Google, e-mail, inscription) non rendus sur la vraie page : faux contrôles sur une page de sécurité — écart assumé, signalé à Raji.
Task 11: review 1 : spec ✅, quality Approved
Task 11: minor (deferred): deux Composeur presque identiques (AssistantIlot, AssistantNouveauIlot) ; h1 direct au lieu d'EnTete sur /assistant/nouveau (héros centré, non commenté) ; règles .btn/.tbl/.seg mortes dans les CSS des deux pages
Task 11: complete (commits b6e4b4b..a82559a, review clean)
Fusion 6 sur main : 7b6958f (design-v3 jusqu'à a82559a)
Task 12a: dispatched (BASE a82559a, implementer a5375c05b2237441c, sonnet)
Task 12a: implementer DONE_WITH_CONCERNS (396b0db) ; captures Réglages 1440 et fenêtre 390 vues : conformes ; test socle « style ne fuit pas » modifié (à juger en revue)
Task 12a: review 1 : spec ❌ — motifs recopiés entre écrans (.lbl, .row, .plus, .av, feuille mobile de Fenetre, titre de carte h2 + Exemple ~8 fois), .inp/.md redéclarés, CompteIlot = page entière client, style de Seg onChoisir dans la page
Ruling: titre de carte avec Exemple → composant de bibliothèque (TitreCarte : taille, exemple, children) utilisé sur les 3 écrans ; les écrans plus anciens qui portent le même motif → balayage en T13 (revue finale).
Ruling: compteurs des onglets Réglages gardés sans Exemple — calculés sur les lignes réellement affichées dessous (déjà étiquetées) ; à vérifier que le compte égale les lignes rendues.
Ruling: test socle de fuite refait sur une vraie variante locale (/assistant garde un .btn local 40 px → / doit rester à 44 px) ; l'actuel ne peut rien détecter (44 = 44).
Ruling (T13): balayage de dédoublonnage sur tous les écrans — motifs identiques sur 2+ écrans (titre de carte + Exemple → TitreCarte, règles CSS de page identiques entre écrans → ui.css, règles mortes .btn/.tbl/.seg dans les CSS de page) ; mesuré par un script qui liste les règles CSS identiques entre fichiers p-*.css et les sous-arbres JSX répétés.
Task 12a: fix round 1 livré (118b870) : TitreCarte, Ligne, ui.css (.lbl .plus .ov/.md mobile), SessionsIlot, Seg union, test de fuite sur /assistant, compteurs vérifiés
Task 12a: fix round 1/5 (5 addressed ; 1 nouvelle casse Important : .ligne globale entre en collision avec .ligne locale de /niches/nouvelle, flex-wrap fuit ; .lbl globale touche le span .lbl d'Etapes)
Ruling: les classes ajoutées à ui.css par cette tâche prennent un nom de bibliothèque (ui-ligne, ui-lbl) ; les usages des 3 écrans suivent ; les classes locales des planches (ligne de NouvelleNiche, lbl d'Etapes/p-niche) restent intactes.
Task 12a: fix round 2/5 (1 addressed — classes de bibliothèque préfixées ui-, commit bc4d9bb) ; vérifié par le contrôleur : audit des classes de ui.css partagées avec les CSS de page = seulement les variantes locales voulues (btn, seg, tag…) et les ui-* sur leurs écrans
Task 12a: complete (commits a82559a..bc4d9bb, review clean)
Fusion 7 sur main : 14f8bb5 (design-v3 jusqu'à bc4d9bb)
Task 12b: dispatched (BASE bc4d9bb, implementer a0544ed13438569c8, opus)
Task 12b: implementer DONE_WITH_CONCERNS (74cd844 fusion origin/main sans conflit, 0266924 page de connexion) ; capture connexion erreur 1440 vue : conforme
Ruling: « Se déconnecter » qui ne supprime pas le cookie = faux contrôle de sécurité → vraie déconnexion (POST qui supprime le cookie, bouton de formulaire dans la barre latérale et la feuille Menu) à faire dans ce tour.
Ruling: limitation des tentatives de mot de passe et révocation de session = failles d'avant (ChatGPT), hors périmètre du portage ; signalées à Raji avec la parade (mot de passe long).
Ruling: CSP réduite à form-action 'self' et frame-ancestors 'none' sur la page Next — default-src 'none' bloquerait les scripts et styles de Next ; accepté.
Ruling: ligne conditions/confidentialité retirée (liens vers # sans document) — accepté, pas de faux lien sur une page de sécurité.
Task 12b: review 1 (opus, sécurité) : spec ✅ ; primitives intactes ; liste d'accès exacte ; cheminInterne fuzzé 600k, 0 fuite d'origine ; aucun écran porté n'a perdu son bloc mobile (bug du convertisseur sans effet sur le livré). 1 Important : GET /connexion avec session valide affiche un formulaire crédible → « Se déconnecter » devient une fausse déconnexion convaincante.
Ruling: vraie déconnexion — POST /connexion/deconnexion (403 si cross-site, supprime le cookie avec les mêmes attributs et maxAge 0, 303 vers /connexion ; hors mode hébergé 303 vers /connexion) ; « Se déconnecter » devient un bouton de formulaire (barre latérale bureau, menu compte, feuille Menu mobile) ; proxy laisse passer ce POST ; GET /connexion avec session valide → 303 vers suite filtrée ou /. aria-describedby sur l'erreur (Minor promu, une ligne).
Task 12b: minor (deferred): pas de frame-ancestors sur les pages authentifiées (d'avant) ; e2e de /connexion seulement hors mode hébergé
Task 12b: fix round 1 livré (511f80e) : vraie déconnexion, 303 pour un connecté, aria-describedby ; redirection ouverte trouvée et corrigée (Next relativise un Location même hôte : /.//evil.com → //evil.com) : cheminInterne n'accepte plus qu'un chemin déjà canonique.
Ruling: logos /logos/*.png en 401 en mode hébergé (l'optimiseur /_next/image les demande sans cookie) → `unoptimized` sur les Image des logos (2 Ko, l'optimisation n'apporte rien) ; aucune ouverture de la liste d'accès.
Task 12b: fix round 2 livré (64e8043) : logos unoptimized (6 Image), convertisseur émet unoptimized ; build hébergé vérifié (logos 200 connecté, /logos 401 sans session, /connexion 14 requêtes 200).
Retour de Raji (proportions) : « sur Claude Design c'est plus grand, ça remplit mieux ». Mesures contrôleur à 1440 : textes, titres, cartes identiques au pixel (titre Niches lignes 48 à 76 des deux côtés) ; seul écart structurel : contenu de la barre latérale 12 px plus large dans la maquette (l'enveloppe dc-import prend la largeur min-content ~260 px, coupée par la colonne de 248) ; écran de Raji 1470×956 points → un agrandissement à la largeur de fenêtre n'expliquerait pas l'écart ; hypothèse restante : zoom Chrome < 100 % sur 127.0.0.1:3210 (préférences Chrome illisibles, accès macOS refusé).
Ruling: tâche 12c (proportions) : reproduire l'enveloppe de la barre latérale (largeur min-content, coupée par la colonne) ; libellés d'étape capitalisés comme la maquette (SEO, Design, Brief) ; sous-titre de Niches avec le vrai compte (« N en usine ») ; audit automatique maquette contre app à 1440 sur les 20 écrans (texte par texte : taille, graisse, interligne, largeur) pour prouver qu'aucun autre écart n'existe. Pas de mise à l'échelle globale tant que Raji n'a pas testé Cmd+0.
Task 12c: dispatched (BASE 64e8043, implementer acc0758310107b220, sonnet)
Task 12b: fix rounds 1-2/5 (2 addressed + cheminInterne canonique confirmé : fuzz ~745k entrées via NextURL/getRelativeURL, 0 sortie d'origine ; commits 0266924..64e8043)
Task 12b: minor (deferred): sec-fetch-site ne refuse que cross-site (same-site ou en-tête absent passent : déconnexion forcée possible sur domaine partagé) ; form display:contents entre role=menu et menuitem ; pas de limite de tentatives ; pas de révocation serveur (jeton volé valide 7 j)
Task 12b: complete (commits bc4d9bb..64e8043, review clean)
Ruling: 12b non fusionnée sur main maintenant — la copie de travail de main porte les copies non commitées de 7c763af sur les mêmes fichiers (proxy.ts, hosted-access.ts, connexion/route.ts) ; fusion à la réconciliation finale (rétablir ces fichiers vérifiés identiques à origin/main, puis fusionner).
Task 12c: implementer DONE (743f276) : barre latérale 16→244,5 sur 20 écrans, 0 écart texte sur 17, résidus expliqués ; e2e complet non relancé après correction du test socle → relancé par le contrôleur
Task 12c: review 1 : spec ✅, quality Approved
Task 12c: minor (deferred): « 1 candidate » en dur dans le sous-titre de Niches (à lier à la carte candidate ou à l'Exemple) ; largeur de la barre dépend du min-content (garde e2e à 260,5)
Task 12c: minor (deferred): rendu mobile de la maquette à 390 donne une barre de 346 px (même cause min-content), non reproduit dans l'app
Task 12c: e2e complet par le contrôleur : 151 passés, 0 échec, 3,9 min
Task 12c: complete (commits 64e8043..743f276, review clean)
Task 13a: dispatched (BASE 743f276, implementer a14fdc0f59203a4a0, sonnet)
Task 13a: DONE_WITH_CONCERNS (70f110d, 8c88dea, dd351d4) : règles CSS dupliquées 69→10, Ecran/Racine/Corps, TitreCarte, p-assistant-commun.css, règles mortes retirées ; 49/50 captures identiques (1 bruit 5/255) ; e2e 151/0
Task 13a: complete (commits 743f276..dd351d4)
Revue finale: dispatched (opus)
Revue finale (opus) : prêt « avec corrections » ; 0 Critical ; Important : (1) Date.now synchrone en étape de pré-rendu (partialPrefetching) via requete()/accesCortex en mode hébergé → await connection() ; (2) Chargement en fallback casse le Shell (barre étirée) ; (3) pas d'e2e en mode hébergé, pas de frame-ancestors sur les pages authentifiées.
Ruling: une seule vague de correctifs (opus) : les 3 Important + mineurs bloquants (recherche de l'Accueil sans Exemple, libellés de démonstration qui promettent une action réelle sur Accueil et Compte, Composeur unique pour les deux écrans Assistant, CSS mortes, ?store sur les liens canal et menu compte, état vide de Recherche, error.tsx pour session expirée en pleine action, retour du focus à la fermeture de la feuille Menu et de Fenetre). Le reste du tri « attendre » est noté pour Raji.
Ruling: e2e en mode hébergé = projet Playwright avec NEXT_PUBLIC_CORTEX_HOSTED=true, mot de passe de test, stockage fichier sur le vault de test (pas de Supabase).
Vague finale: DONE (dd351d4..36b2a06, 10 commits) : 11 points traités ; e2e 163/0 avec projet heberge ; Date.now 7→0 ; nouveau CORTEX_VAULT_BACKEND=fichiers (à contrôler) ; incident stash rétabli par l implémenteur
Re-revue de la vague finale (opus) : 11/11 ADDRESSED, 0 casse Critical/Important ; CORTEX_VAULT_BACKEND=fichiers ne coupe pas le verrou (modeHeberge identique à 7c763af) mais retire la vérification de session en profondeur ; interrupteur Double facteur de Compte encore actionnable.
Ruling: micro-correctif (pas une 2e vague) : vérification de session (connection + accesCortex) dès que modeHeberge(), quel que soit le stockage (lecture, liste, écriture des tâches) ; Interrupteur gagne `disabled`, Double facteur inerte avec le même title — conformes à des arbitrages déjà pris (pas de faux contrôle de sécurité ; sécurité en profondeur).
Vague finale: minor (deferred): error.tsx sonde HEAD relance le rendu et perd la query dans suite ; la recherche de l'Accueil ne garde pas ?store ; ?demande ignoré en navigation client sur /assistant/nouveau ; retour de focus Safari ; stash@{0} « WIP on design-v3: a82559a » à examiner par Raji.
Mise en ligne : main f7b282c poussé (origin ebe75a0..f7b282c) ; Netlify : nouvelle page de connexion servie, / → 303 /connexion, logo sans session 401
