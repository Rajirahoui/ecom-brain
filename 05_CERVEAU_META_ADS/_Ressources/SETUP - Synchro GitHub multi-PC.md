# SETUP — Synchro GitHub multi-PC (cerveau Meta)

> [!warning] Remplacé le 2026-11-10
> Ce cerveau a été fusionné dans Ecom Brain (cerveau 05). La synchro se fait maintenant pour tout Ecom Brain, dépôt `Rajirahoui/ecom-brain` : voir `_Systeme/Synchro multi-PC (GitHub)`. Cette page est gardée pour l'historique.


Mis en place le 2026-08-10. Objectif : le cerveau grandit à l'identique sur les deux PC.

## Le repo

- **URL** : https://github.com/gvyjijjj/Obsidian-Meta *(à confirmer après publication depuis VS Code)*
- **Visibilité : PRIVÉ** — non négociable. Le vault contient les transcripts de la formation Qamar Ecom (`raw/formation-qamar-ecom/`, contenu payant sous droits), les briefs de campagnes, les créas et les données business.
- Un repo par cerveau (Meta, Google, Vinted, Personal-AI-Wiki) : les cerveaux ne se mélangent jamais, y compris côté versionnement. Jamais de monorepo.

## Comment ça marche (automatique)

Trois hooks Claude Code dans `.claude/settings.json`, qui appellent `_Scripts/sync-git.sh` :

| Quand | Action |
|---|---|
| Ouverture d'une session Claude | `pull --rebase --autostash` — récupère le travail fait sur l'autre PC |
| Fin de chaque réponse (en arrière-plan) | `commit + push` — zéro latence ajoutée |
| Fermeture de session | `commit + push` de secours, si le hook précédent a été coupé |

Le script ne bloque jamais : s'il n'y a rien à commiter, pas de repo, pas de remote, pas d'upstream ou pas de réseau, il sort proprement en 0. Si le push échoue parce que l'autre PC a poussé entre-temps, il rebase et repousse tout seul. Au tout premier push après publication, il relie la branche au remote (`push -u origin HEAD`).

Lancement manuel possible à tout moment :

```sh
sh "_Scripts/sync-git.sh" pull     # avant de commencer
sh "_Scripts/sync-git.sh" push     # après avoir travaillé
```

## Mettre en route le 2ᵉ PC (une seule fois)

1. Installer git et VS Code, et connecter le compte GitHub `gvyjijjj` dans VS Code.
2. Cloner le repo à l'emplacement voulu :
   ```sh
   git clone https://github.com/gvyjijjj/Obsidian-Meta.git
   ```
3. Ouvrir Obsidian sur ce dossier (le `.obsidian/` de config arrive avec le clone ; seul le `workspace.json`, propre à chaque machine, est exclu).
4. Rien d'autre à configurer : `_Scripts/sync-git.sh` et les hooks sont dans le repo, donc déjà présents.

## Règles

- **Ne jamais travailler sur les deux PC en même temps** sur ce cerveau. Le rebase automatique gère le décalage dans le temps, pas la simultanéité.
- Si un doute au démarrage : `sh "_Scripts/sync-git.sh" pull` avant de toucher quoi que ce soit.
- **La mémoire Claude ne se synchronise pas** (elle est indexée par chemin absolu, différent sur Windows). Tout ce qui doit durer va dans le vault : `wiki/`, `📖 PLAYBOOK Meta.md`, `🗂️ DASHBOARD Meta.md`, `_Ressources/`.
- **Le profil Chrome `pw-meta-profile`** (MCP `playwright-meta`) ne se synchronise pas non plus : le login Meta/Facebook est à refaire une fois sur chaque PC.

## Exclu du versionnement

`scratchpad/`, `.DS_Store`, `.obsidian/workspace.json`, `.claude/settings.local.json` — fichiers de travail propres à chaque machine, sources de conflits inutiles. Voir `.gitignore`.

À surveiller : les créas vidéo de `Campagnes/` (le vault pèse 26 Mo au 2026-08-10, dont ~16 Mo de `.mp4`). GitHub bloque à 100 Mo par fichier. Si une campagne fait entrer des vidéos lourdes, les stocker hors vault plutôt que de gonfler l'historique git.

## En cas de conflit

Si deux versions du même fichier divergent, git s'arrête et laisse des marqueurs `<<<<<<<` dans le fichier. Ne pas paniquer : demander à Claude de résoudre, ou `git rebase --abort` pour revenir en arrière sans rien perdre.
