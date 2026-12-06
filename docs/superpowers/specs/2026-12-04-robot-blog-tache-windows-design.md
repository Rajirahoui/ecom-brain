# Robot blog tabouret en tâche planifiée Windows — design (2026-12-04)

## Intention

Raji, 04/12 : « fais en sorte qu'il ne dépende pas d'une conversation VS Code ; si le PC redémarre, la tâche continue quand le PC se rallume ». Jusqu'ici le robot (recette `Niches/tabouret-de-bar/blog/Recette robot blog.md`, étapes 1 à 13) tournait par un `CronCreate` de session : session fermée ou PC redémarré = plus d'article, sans alerte (02/12 perdu). L'indexation partait à 10 h 47 alors que la fournée suivante n'est permise que 24 h après la précédente : un jour sur deux sauté (01/12, 02/12).

## Buts / non-buts

- But : article + produit du jour chaque jour, et une fournée d'indexation dès que les 24 h sont passées, sans session VS Code ouverte, y compris après un redémarrage.
- Non-but : faire tourner le robot PC éteint ou session Windows fermée (Chrome a besoin de la session de Raji) ; le Mac ne porte pas le robot.
- Anti-buts : deux robots en même temps sur le Chrome 9282 (un seul onglet chatgpt.com) ; Claude relancé en boucle toute la journée sur une panne (ChatGPT déconnecté) ; permissions grandes ouvertes (`--dangerously-skip-permissions`) alors que le robot lit des pages de concurrents.

## Approches

1. **Tâche planifiée Windows + `claude -p` en mode `auto`** (retenue, validée par Raji le 04/12). Tourne sans VS Code, survit au redémarrage (déclencheur à l'ouverture de session + « exécuter dès que possible si manqué »).
2. Routine cloud (`/schedule`) : écartée, elle n'a ni les fichiers du vault en local, ni les Chrome connectés (ChatGPT 9282, Search Console 9260).
3. Robot Python pur sans Claude (API Anthropic) : écarté, il faudrait réécrire la rédaction, les devinettes et le contrôle d'image, et une clé API payante.

## Design

- `_Scripts/robot_blog_tabouret.py passe` : une passe, appelée par la tâche.
  1. Verrou `~/.claude/robot-blog/verrou.json` (PID vivant et moins de 4 h = une passe tourne déjà : on sort).
  2. Partie Claude (étapes 1 à 12) : `tb_blog.py etat` et `tb_produit_du_jour.py etat`. Les deux faits → rien. Sinon, à partir de 10 h 47 et au plus 3 essais par jour (`~/.claude/robot-blog/essais.json`), relance du Chrome 9282 s'il est fermé, puis `claude -p <prompt> --permission-mode auto` depuis la racine du vault (le prompt du cron du 03/12, limité aux étapes 1 à 12, sans question possible).
  3. Partie indexation (étape 13), sans IA : jeton Shopify, `tb_indexation.py liste` ; code 4 ou 0 page → rien ; `gsc_indexer.mjs` déjà en route → rien ; sinon Chrome 9260 relancé s'il le faut, onglet Search Console ouvert s'il manque, `gsc_indexer.mjs … --demander`, puis `bilan`.
  4. Journal du jour `~/.claude/robot-blog/AAAA-MM-JJ.log` (hors vault : pas de bruit dans la synchro git).
- Tâche planifiée « Robot blog tabouret » (utilisateur courant, session ouverte) : chaque jour 10 h 47 répété toutes les heures pendant 12 h, + à l'ouverture de session (5 min après), « exécuter dès que possible si manqué », une seule instance, limite 4 h. Action : `pythonw.exe` (aucune fenêtre). Installée par `_Scripts/robot_blog_tabouret_installer.ps1`.
- Le cron de session `43ae6c5a` (session `7270d7a8`) est supprimé : sinon deux robots à 10 h 47.

## Laissé au constructeur

Timeouts (Claude 2 h, indexation 2 h), attente de démarrage de Chrome (30 s), fenêtres de console masquées (`CREATE_NO_WINDOW`).
