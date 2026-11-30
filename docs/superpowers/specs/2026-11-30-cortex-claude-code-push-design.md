# Cortex : Claude Code (Mac) en push, comme les meilleurs clients open source (design)

Date : 30/11/2026. Choix de Raji le même jour, après la recherche sur OpenCode, MonoCode, Happy, CloudCLI et la doc Anthropic : les quatre chantiers.

## Intention

Raji veut que Claude Code (Mac) réponde dans Cortex aussi vite que dans son IDE, et que rien n'interroge un serveur en boucle.

La recherche montre la recette commune aux meilleurs clients :
- un processus Claude vivant par conversation ;
- le texte au fil de l'eau ;
- du push partout, la machine locale ouvrant elle-même la connexion.

Cortex a déjà les deux premiers. Il reste trois allers-retours vers Vercel et un serveur MCP de plus qu'eux.

## Cadre Anthropic (ne pas franchir)

- Seul le binaire `claude` non modifié tourne, sur le Mac de la personne, avec son propre login (`claude auth login`).
- Cortex ne lit, ne stocke et ne relaie aucun jeton Claude, et ne se fait jamais passer pour Claude Code.
- Source : code.claude.com/docs/en/legal-and-compliance, relue le 30/11.

## Objectifs

1. **Message poussé au Mac.** Le message part sur le canal du Mac, sans le trajet « réveil, puis battement HTTP, puis prise ». La prise est confirmée en parallèle, et le battement reste le secours.
2. **Texte direct Mac vers page.** Le relais publie lui-même les morceaux de texte sur Realtime, sans passer par Vercel. La base garde seulement les étapes et le message final, comme aujourd'hui.
3. **Accords en stdio.**
   - `--permission-prompt-tool stdio` : Claude envoie `control_request` `can_use_tool` sur sa sortie, et le relais répond `control_response`.
   - Le classement (`classement-relais.mjs`) et les cartes Accord restent les mêmes.
   - Le serveur MCP d'accord n'est plus lancé pour les sessions chaudes.
4. **Premier message plus rapide.**
   - Au préchauffage, le relais envoie `initialize` et attend la fin de l'initialisation.
   - Les serveurs MCP ne bloquent plus le premier tour : réglage officiel à vérifier dans la version de Claude Code installée.
5. **Mesure avant et après.** `scripts/premier-mot.sh` mesure la ligne de base avant tout changement, puis le gain.

## Non-objectifs

- Tout chemin qui toucherait aux jetons Claude, ou un harnais qui appellerait l'API à la place de `claude`.
- Remote Control d'Anthropic : il ne marche qu'avec claude.ai.
- Une nouvelle infrastructure (Cloudflare, Fly).

## Anti-objectifs

- Du texte de conversation lisible par quelqu'un d'autre que le compte, en transit ou au repos.
- Un garde-fou affaibli : classement, cartes Accord, contexte hors de portée de l'agent.
- Une tâche prise par deux Mac.
- Un message perdu si Realtime tombe : le battement le rattrape.

## Approches pour le canal (le choix qui décide du reste)

| | A. Chiffré sur sujets secrets (recommandée) | B. Canaux privés Supabase avec jeton par appareil | C. Relais maison (WebSocket dédié) |
|---|---|---|---|
| Comment | Le serveur dérive une clé par appareil et une clé par fil (HMAC de `CORTEX_SECRET_REVEIL`). Il les donne au relais par le battement authentifié, et à la page par une route à session. Messages et morceaux sont chiffrés en AES-GCM, sur des sujets secrets. | Le serveur signe un jeton Supabase court par appareil, et la politique RLS de `realtime.messages` filtre les sujets. | Un serveur WebSocket à nous. |
| Ce qu'il faut | Rien de nouveau : Web Crypto dans Node 22 et le navigateur, le secret existe déjà. | Le secret JWT Supabase : absent de Vercel, l'ancien type de clé est en retrait, et il faut une étape de Raji dans Supabase. | Un hébergement de plus. |
| Sécurité | Contenu illisible sans la clé, et clé jamais sur le canal. Les sujets restent secrets. | Supabase filtre l'accès, le contenu est en clair dans Realtime. | À construire. |
| Coût | Moyen : chiffrer et déchiffrer des deux côtés. | Moyen, plus la dépendance au secret JWT. | Élevé. |

**Recommandation : A.** C'est le modèle de Happy (relais chiffré de bout en bout). Il ne dépend d'aucun réglage Supabase et garde la clé de service sur le serveur. Il respecte l'esprit de l'anti-objectif : un canal public ne voit passer que du chiffré.

## Le design (approche A)

- **Clés :**
  - `Kapp = HMAC(secret, "appareil:" + id)`, donnée au relais dans la réponse de son battement authentifié, comme le sujet aujourd'hui ;
  - `Kfil = HMAC(secret, "fil:" + fil)`, donnée au relais dans le message poussé, et à la page par une route qui vérifie que la session possède le fil.
- **Sujets :**
  - `relais:<HMAC appareil>`, existant ;
  - `flux:<HMAC fil>`, neuf : la page s'y abonne en public et déchiffre.
- **Format :** `{ iv, data }`, AES-GCM 256, avec un IV aléatoire par message. Un message qui ne se déchiffre pas est ignoré, jamais affiché.
- **Push du message :**
  - le serveur publie la `TacheAPrendre` chiffrée en plus du réveil ;
  - le relais démarre la session chaude tout de suite et confirme la prise en parallèle (`/api/relais/prendre`) ;
  - si la prise est refusée (tâche déjà prise ailleurs ou arrêtée), il interrompt avant toute action, car les outils attendent la confirmation.
- **Texte direct :** le relais publie des lots de 80 ms environ sur `flux:` par WebSocket. La page fusionne comme aujourd'hui, et le texte final vient de la base.
- **Accords en stdio :** le relais traite `can_use_tool` avec le même classement. Une demande qui mérite une carte passe par `/api/relais/accord`, comme aujourd'hui avec accord-mcp. Le pointeur et le contexte hors de portée restent.
- **Repli :** sans Realtime, tout repart par le battement (60 s chaque fois, 20 s sans canal) et la relecture actuelle.

## Décisions après la relecture du constructeur (30/11, mes choix, approche A validée par Raji)

- **Affichage.**
  - La page s'abonne directement au sujet `flux:` par WebSocket et déchiffre dans le navigateur.
  - L'URL Supabase et la clé publishable y sont déjà publiques (`NEXT_PUBLIC_*`).
  - `Kfil` vient d'une route à session qui vérifie que le fil appartient au compte.
  - Le SSE serveur actuel (`/api/assistant/flux`) reste le repli, et le texte final vient toujours de la base.
- **Clés versionnées.**
  - Le libellé de dérivation porte une version (`v1:appareil:<id>`, `v1:fil:<id>`), et chaque message chiffré porte `v`.
  - Changer `CORTEX_SECRET_REVEIL` change toutes les clés : le relais reçoit les nouvelles au battement suivant et la page à la relecture.
- **Sûreté du push.**
  - À la réception, le relais allume la session chaude et envoie `initialize`.
  - Le premier tour n'est écrit sur l'entrée de Claude qu'après la confirmation de la prise (`/api/relais/prendre`). On gagne le lancement et l'initialisation, et rien n'agit avant la prise.
  - Prise refusée : la session reste chaude sans tour, ou s'éteint au délai. Aucune dépense de modèle.
- **Deux Mac.** La prise côté serveur décide, comme aujourd'hui. Le perdant a seulement lancé un processus.
- **Accords en stdio.**
  - Le relais connaît la tâche du tour en cours : il fait le lien entre `can_use_tool` et la tâche, garde le pointeur et le contexte hors de portée, et crée la même carte Accord.
  - Les tâches froides (maquette, chantiers) gardent accord-mcp ; les sessions chaudes passent en stdio.
- **Critère de réussite** (ceux de la spec « instantané ») :
  - premier mot d'un message de suite, en session chaude : 2 s en médiane ou moins ;
  - premier mot d'un premier message : 4 s ou moins ;
  - mesuré par `premier-mot` avant et après.
- **Réglage MCP.** `CLAUDE_CODE_MCP_STARTUP_WAIT_MS` existe dans la 2.1.308 mais n'est pas documenté. Il n'est gardé que si la mesure montre un gain.

## Connecter mon compte Claude (ajout de Raji, 30/11)

Dans l'app Cortex pour Mac, une ligne « Compte Claude » :
- **Claude Code absent** : « Installer Claude Code », avec le lien officiel.
- **Pas connecté** : « Connecter mon compte Claude », qui lance `claude auth login --claudeai`. La page de connexion d'Anthropic s'ouvre dans le navigateur.
- **Connecté** : l'e-mail du compte, lu par `claude auth status`.

Cortex ne lit, ne copie et n'envoie jamais le jeton : il reste dans le trousseau du Mac. Le statut (connecté ou non, sans e-mail) remonte dans le battement, pour que Cortex dise pourquoi Claude Code · Mac ne peut pas répondre.

## Contraintes

- Le relais reste sans dépendance (Node 22 natif, Web Crypto).
- La clé de service ne quitte jamais le serveur.
- Tests du relais dans un HOME temporaire.
- Push et déploiement sur GO de Raji ; le relais se met à jour par le passage.
- Aucune migration prévue : les sujets et les clés sont dérivés.

## Laissé au constructeur

La taille exacte des lots, le format interne des messages chiffrés, et l'ordre d'arrivée des quatre chantiers dans le plan (la mesure d'abord).
