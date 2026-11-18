# Cortex, invitations par personne et favicon : design court

Date : 2026-11-17. Demande de Raji : « comment je fais pour créer des codes d'invitation à chaque fois pour les gens que je veux ? » et « change le favicon, c'est un N de Next.js ». Choix de Raji : bouton « Inviter » sur la page Équipe, code à usage unique valable 7 jours, Raji seul invite. Dépôt `~/Documents/ecom-cockpit`, main `f4ddd05`.

## Approches
1. **Retenue : table d'invitations dans Supabase** (même projet, même modèle que `cortex_vault_files` : RLS active, accès par clé secrète seulement). Atomique, révocable, sans réglage Netlify par invité.
2. Écartée : un seul code partagé changé dans Netlify à chaque vague (pas d'usage unique, redéploiement à chaque fois).
3. Écartée : `inviteUserByEmail` de Supabase (l'envoyeur gratuit n'écrit qu'aux membres de l'organisation).

## Le design
- **Admin** : `app_metadata.cortex_admin === true`. Une inscription avec le code de la variable `CORTEX_CODE_INVITATION` (code amorce de Raji) crée un admin. Le compte existant de Raji reçoit la marque une fois, par un script local `scripts/admin-cortex.mjs <email>` (clé secrète de `.env.local`, aucun e-mail dans le dépôt).
- **Table** `cortex_invitations` : `id`, `email` (normalisé en minuscules), `empreinte` (SHA-256 du code, unique), `cree_par`, `cree_le`, `expire_le` (= création + 7 jours), `utilise_le`, `utilise_par`. Le code en clair n'est jamais stocké.
- **Créer** (page Équipe, admin seul) : la modale existante demande l'e-mail de la personne, sans rôle (les rôles restent hors périmètre). Le serveur génère un code aléatoire de 32 caractères et l'affiche une seule fois avec un bouton Copier, avec « Valable 7 jours, une seule fois, pour <email> ».
- **Invitations en attente** : la liste vient de la table (non utilisées, non expirées), avec « Annuler » (suppression). **Membres** : la vraie liste des comptes marqués `cortex` (prénom, e-mail, étiquette Admin). Les blocs Rôles et Droits restent des Exemples.
- **Inscription** : le code saisi est accepté s'il égale `CORTEX_CODE_INVITATION` (inchangé, comparaison en temps constant, crée un admin), ou si son empreinte correspond à une invitation non utilisée, non expirée, pour **cet e-mail**. La réclamation est atomique (une seule mise à jour conditionnelle) et elle est relâchée si la création du compte échoue. Les messages restent les mêmes (« Code d'invitation invalide. »).
- **Garde** : l'action serveur de création et d'annulation vérifie elle-même `utilisateurCortex` et `cortex_admin`. Un membre non admin voit la liste sans bouton ; un appel forcé est refusé.
- **Favicon** : `src/app/favicon.ico` remplacé par le cerveau `logo-cortex` (traits blancs sur une tuile #0f0f10 arrondie, 16, 32 et 48 px). Il reste servi sans session, car la page de connexion en a besoin.
- **Matcher du proxy** : exclusions exactes (`_next/static/` et `favicon.ico` seul), pour que `/favicon.ico…` ou `/_next/staticX` ne sortent plus du verrou.

## Mise en ligne
Migration appliquée au projet Supabase lié (`supabase db push`) et script admin lancé pour Raji, après son accord ; puis push sur main.
