# Cortex, connexion par e-mail et mot de passe : design

Date : 2026-11-17. Demande de Raji : « enlève cette authentification et remets mail mdp comme sur la maquette ». Dépôt : `~/Documents/ecom-cockpit` (main `f7b282c`, en ligne sur https://cortex-ecom-cockpit.netlify.app/). Planche : `design/maquette-v3/Connexion.dc.html`.

## Intention

Aujourd'hui, Cortex en ligne est fermé par un mot de passe unique partagé (`CORTEX_ACCESS_PASSWORD`, cookie signé HMAC, posé par ChatGPT puis habillé à la maquette). Raji veut la connexion de la maquette : un compte par personne, e-mail et mot de passe, et un onglet « Créer un compte » pour son équipe. Cortex lit son vault business : il ne doit jamais être ouvert, même une minute, pendant la bascule.

## Objectifs, non-objectifs, anti-objectifs

- Objectifs : connexion e-mail + mot de passe ; inscription sur code d'invitation (prénom, e-mail, mot de passe, code) ; « Mot de passe oublié » par e-mail ; vraie déconnexion ; rendu de la planche Connexion à l'identique hors bouton Google ; même protection qu'aujourd'hui sur toutes les autres routes.
- Non-objectifs : bouton « Continuer avec Google » (retiré, branché plus tard) ; rôles et droits par membre (la page Équipe reste un Exemple) ; changer le stockage du vault.
- Anti-objectifs : une inscription ouverte à tous ; un instant où le site en ligne n'a plus de verrou ; un faux contrôle (champ ou lien sans mécanisme) ; un mot de passe stocké ou comparé par nous.

## Décisions de Raji (17/11)

- Inscription : sur code d'invitation uniquement.
- Google : plus tard, bouton retiré.
- « Mot de passe oublié » : oui, e-mail envoyé par Supabase.

## Approches

1. **Retenue : Supabase Auth.** Le projet Supabase existe déjà (stockage du vault en ligne, clés `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY`). Il hache et vérifie les mots de passe, émet des sessions JWT avec rafraîchissement, envoie les e-mails de réinitialisation, et pourra porter Google plus tard sans refonte.
2. Écartée : comptes maison (table d'utilisateurs, hachage, jetons, e-mails). Plus de code de sécurité à écrire et à maintenir, aucun gain.
3. Écartée : Netlify Identity (déprécié, lie Cortex à Netlify).

## Le design

- **Bibliothèques** (choix du contrôleur) : `@supabase/ssr` et `@supabase/supabase-js`, la voie documentée par Supabase pour Next.js App Router (cookies de session côté serveur, rafraîchissement dans le proxy). Écrire le protocole à la main serait plus risqué que ces deux dépendances.
- **Proxy** (`src/proxy.ts`), en mode hébergé : rafraîchit la session Supabase et vérifie l'utilisateur ; sans session valide, mêmes règles qu'aujourd'hui (GET HTML → 303 vers `/connexion?suite=…` filtré par `cheminInterne`, le reste 401) ; laissent passer sans session uniquement les pages et routes du parcours de connexion (connexion, inscription, oubli, nouveau mot de passe, déconnexion) ; `Cache-Control: private, no-store` et `frame-ancestors 'none'` gardés. Hors mode hébergé : rien ne change (pas de verrou en local).
- **Défense en profondeur** : la garde `exigerSession()` des lectures et écritures du vault vérifie la session Supabase au lieu du cookie HMAC.
- **Connexion** : formulaire de la planche (onglet « Se connecter » : e-mail, mot de passe, lien « Mot de passe oublié »), action serveur ou route POST qui appelle `signInWithPassword`, erreur générique « E-mail ou mot de passe incorrect » (pas d'indication sur l'existence du compte), redirection vers `suite`.
- **Inscription** (onglet « Créer un compte ») : prénom, e-mail, mot de passe, code d'invitation. Le serveur compare le code à `CORTEX_CODE_INVITATION` (variable d'environnement, comparaison en temps constant) ; si valide, il crée l'utilisateur par l'API admin (clé secrète, e-mail confirmé, prénom en métadonnée), puis ouvre la session. Les inscriptions publiques sont désactivées dans Supabase, donc personne ne peut créer de compte sans passer par ce contrôle. Changer la variable arrête les invitations.
- **Mot de passe oublié** : page qui demande l'e-mail, appelle la réinitialisation Supabase avec un lien de retour vers `/connexion/nouveau-mot-de-passe`, et répond toujours le même message (ne révèle pas si le compte existe) ; la page de retour échange le code de Supabase contre une session et fait saisir le nouveau mot de passe.
- **Déconnexion** : la route POST actuelle ferme la session Supabase et efface ses cookies.
- **Retrait de l'ancien verrou** : `CORTEX_ACCESS_PASSWORD`, `motDePasseValide`, `creerSessionCortex`, `accesCortex` et le cookie `__Host-cortex-session` disparaissent, dans le même déploiement que la nouvelle connexion.
- **Rendu** : la planche Connexion telle quelle (deux onglets en URL, `?mode=inscription`), sans le bouton Google ni le séparateur « ou avec ton e-mail » ; mobile v21 compris. Hors mode hébergé, la page garde `<Exemple />`.

## Bascule sans trou de protection

1. Avant le déploiement, Raji (avec un pas-à-pas fourni) : dans Supabase, désactive les inscriptions publiques, règle l'URL du site et l'URL de retour autorisée ; dans Netlify, ajoute `CORTEX_CODE_INVITATION`.
2. Le déploiement remplace l'ancien verrou par le nouveau d'un coup : il n'existe aucune version en ligne sans verrou.
3. Raji crée son compte sur la page « Créer un compte » avec le code. Personne d'autre n'y entre sans code.
4. Raji retire `CORTEX_ACCESS_PASSWORD` de Netlify.

## Tests

- Unitaires : règles du proxy (toutes les routes du parcours sans session, le reste fermé), code d'invitation (bon, mauvais, absent, variable vide = inscription fermée), filtre `suite`, garde du vault.
- e2e en mode hébergé contre un faux Supabase local (pas le vrai projet) : inscription avec code, refus sans code, connexion, mauvais mot de passe, tâche cochée, déconnexion, demande de réinitialisation (message identique pour un e-mail inconnu).

## Réponses après la relecture du constructeur (17/11)

- **E-mails de réinitialisation (Raji)** : envoyeur gratuit de Supabase, qui n'écrit qu'aux membres de l'organisation Supabase : la réinitialisation marche pour Raji seul. Un service d'envoi (OVH ou Brevo) sera branché le jour où l'équipe arrive. Le lien du modèle d'e-mail Supabase pointe vers `/connexion/nouveau-mot-de-passe` (réglage inclus dans le pas-à-pas).
- **Seuls les comptes Cortex (choix du contrôleur)** : l'inscription par invitation pose `app_metadata.cortex = true` par l'API admin ; le proxy et `exigerSession()` exigent cette marque. Un autre utilisateur du même projet Supabase n'entre pas.
- **Code d'invitation (choix du contrôleur)** : au moins 20 caractères ; plus court ou vide = inscription fermée ; comparaison en temps constant ; code aléatoire généré pour Raji.
- **Ancien verrou (choix du contrôleur)** : le nouveau code ignore `CORTEX_ACCESS_PASSWORD` ; retour arrière = redéployer le commit précédent, pas de mode double.
- **Sessions (choix du contrôleur)** : réglages par défaut de Supabase (jeton court rafraîchi) ; la déconnexion ferme la session côté Supabase.

## Laissé au constructeur

Action serveur ou route POST pour chaque formulaire ; forme exacte du faux Supabase pour l'e2e ; découpage des fichiers ; libellés d'erreur dans le ton de la maquette.

## Amendement du 17/11 : lien de réinitialisation par défaut
Supabase gratuit interdit de modifier les modèles d'e-mail sans SMTP. Le lien par défaut de Supabase est gardé : il renvoie vers `/connexion/nouveau-mot-de-passe?code=…`, échangé côté serveur (`exchangeCodeForSession`). Conséquence : le lien ne marche que dans le navigateur qui l'a demandé. Le réglage du modèle d'e-mail sort du pas-à-pas ; il reviendra avec le SMTP de l'équipe.
