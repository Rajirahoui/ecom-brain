# Reprise : connexion e-mail de Cortex

À coller dans une nouvelle conversation : « Reprends l'exécution du plan `docs/superpowers/plans/2026-11-17-cortex-connexion-email.md` avec superpowers:subagent-driven-development. Lis d'abord la note `docs/superpowers/plans/2026-11-17-cortex-connexion-email-REPRISE.md`. »

## État au 17/11
- Portage de la maquette V3 : FINI, en ligne (main f7b282c, Netlify). Registre : `docs/superpowers/plans/2026-11-16-cockpit-portage-maquette-v3-registre.md`.
- Nouveau chantier : remplacer le mot de passe unique de Cortex en ligne par des comptes Supabase (e-mail + mot de passe, inscription sur code d'invitation, mot de passe oublié). Spec approuvée par Raji : `docs/superpowers/specs/2026-11-17-cortex-connexion-email-design.md`. Plan : `docs/superpowers/plans/2026-11-17-cortex-connexion-email.md`.
- Worktree : `~/Documents/ecom-cockpit-auth`, branche `auth-email`, base `f7b282c`.
- Registre d'exécution (source de vérité pour reprendre) : `~/Documents/ecom-cockpit-auth/.superpowers/sdd/2026-11-17-cortex-connexion-email/progress.md`. Lire aussi `git -C ~/Documents/ecom-cockpit-auth log --oneline f7b282c..HEAD`.
- Tâche 1 (faux Supabase local) lancée dans l'ancienne conversation ; si elle n'a pas de commit `test: local fake of the Supabase Auth API`, la relancer depuis son brief (`task-1-brief.md` du même dossier).

## Règles du chantier
- Ne jamais toucher `~/Documents/ecom-cockpit` (main) pendant le travail : le `next dev` de Raji tourne sur 3210.
- Le site en ligne garde l'ancien verrou jusqu'à la fusion finale ; jamais de version en ligne sans verrou.
- Mise en ligne seulement après que Raji a fait les étapes 1 à 4 du pas-à-pas (`docs/bascule-connexion-email.md`, produit par la tâche 5).
- Raji : réponses par options (AskUserQuestion), décisions tranchées, zéro tiret cadratin, pas de redites.
