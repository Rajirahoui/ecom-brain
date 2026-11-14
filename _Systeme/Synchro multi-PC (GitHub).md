---
type: recette
title: Synchro multi-PC — Ecom Brain entre le Mac et le PC Windows
updated: 2026-11-10
tags: [outillage, git, synchro, multi-pc]
---

# Synchro multi-PC (GitHub)

> Ecom Brain vit sur deux ordinateurs : le Mac et le PC Windows. Les deux travaillent dans le même vault, et chaque modification passe de l'un à l'autre par un dépôt GitHub privé.
> Mis en place le 2026-11-10, en même temps que la fusion du vault « Obsidian Meta » dans le cerveau 05 ([[05_CERVEAU_META_ADS/00_Cerveau META|Cerveau META]]). Hub de rattachement : [[_Systeme/00_Outillage]].

## Le dépôt

- **URL** : `https://github.com/Rajirahoui/ecom-brain`. Les deux PC y accèdent avec le compte GitHub **`gvyjijjj`** (compte de Reda), qui a déjà accès au dépôt.
- **Visibilité : privé**, non négociable. Le vault contient des formations payantes (Qamar, La Meute), des données de boutiques et des jetons d'outils.
- L'ancien dépôt `gvyjijjj/Obsidian-Meta` n'est plus utilisé depuis la fusion. Il reste en ligne comme sauvegarde, comme le dossier `Obsidian Meta` sur le Bureau du Mac.

## Comment ça marche (automatique)

Trois hooks Claude Code dans `.claude/settings.json` appellent `_Scripts/sync-git.sh` :

| Quand | Action |
|---|---|
| Ouverture d'une session Claude | `pull` : récupère le travail fait sur l'autre PC |
| Fin de chaque réponse (en arrière-plan) | `push` : commite tout et envoie sur GitHub |
| Fermeture de session | `push` de secours |

Le script est repris de celui d'Obsidian Meta, avec trois protections en plus, parce que les deux PC peuvent maintenant tourner en même temps (robots compris) :

| Situation | Ce que fait le script |
|---|---|
| Git est déjà occupé (autre session, robot) | il passe son tour, la synchro se fera à la réponse suivante |
| Le même passage d'un fichier a été modifié sur les deux PC | il annule la fusion, garde le travail du PC en local (commité, non envoyé) et affiche « CONFLIT » |
| Un fichier fait plus de 50 Mo (vidéo, zip) | il le garde sur ce PC seulement (`.git/info/exclude`), car GitHub refuse les gros fichiers |

Les journaux et les logs du wiki (`*Journal*.md`, `log.md`) sont réglés dans `.gitattributes` pour que les lignes ajoutées sur les deux PC soient toutes gardées, sans conflit.

Le script ne bloque jamais une session. Tests : `python3 _Scripts/test_sync_git.py`.

Lancement à la main :

```sh
sh "_Scripts/sync-git.sh" pull     # récupérer l'autre PC
sh "_Scripts/sync-git.sh" push     # envoyer ce PC
```

## Règles

- **Pas deux fois le même fichier en même temps.** Deux PC qui travaillent sur des fichiers différents, c'est prévu. Deux PC qui modifient le même paragraphe du même fichier, c'est un conflit à régler à la main.
- **La mémoire Claude ne se synchronise pas.** Elle est rangée par PC, hors du vault. Ce qui doit servir sur les deux PC s'écrit dans le vault.
- **En cas de « CONFLIT »** : `git pull --rebase`, garder la bonne version de chaque passage, `git rebase --continue`, puis `sh "_Scripts/sync-git.sh" push`.

## Mettre en route le PC Windows (une seule fois)

À faire par Claude Code sur le PC Windows, dans l'ordre. La recherche Early Market doit être arrêtée pendant ces étapes.

1. **Accès au dépôt.** Rien à faire : le PC Windows est connecté à GitHub avec `gvyjijjj`, qui a déjà accès au dépôt (vérifié le 2026-11-10 : le Mac envoie avec ce même compte).
2. **Cloner Ecom Brain** à côté de l'ancien vault :
   ```sh
   git clone https://github.com/Rajirahoui/ecom-brain.git "C:\Users\redle\OneDrive\Bureau\Ecom Brain"
   ```
   Le dépôt pèse plusieurs Go : le premier téléchargement est long.
3. **Ouvrir Claude Code dans ce dossier** une première fois (le hook `pull` doit passer sans erreur). Le hook de routage appelle `python3` : si Windows ne le trouve pas, installer Python ou faire pointer la commande vers `python`.
4. **Récupérer la mémoire Claude d'Obsidian Meta.** Copier les fichiers de `%USERPROFILE%\.claude\projects\C--Users-redle-OneDrive-Bureau-Obsidian-Meta-1-Obsidian-Meta-1\memory\` vers le dossier mémoire du nouveau projet (`%USERPROFILE%\.claude\projects\C--Users-redle-OneDrive-Bureau-Ecom-Brain\memory\`), en fusionnant les deux `MEMORY.md` s'il en existe déjà un. Le robot Early Market s'appuie sur ces souvenirs (reprise de session, règles de validation, filtres TrendTrack).
5. **Navigateur `playwright-meta`.** Vérifier avec `claude mcp list` qu'il est disponible dans le nouveau projet. S'il était déclaré seulement pour l'ancien dossier, le redéclarer pour celui-ci, avec le même profil Chrome (`pw-meta-profile`) : la connexion Meta et TrendTrack est gardée.
6. **Relancer la recherche Early Market** depuis le nouveau dossier, avec le prompt `05_CERVEAU_META_ADS/Campagnes/_Recherche-produit/_outils-early/cron-recherche-early.txt`. Ses chemins sont maintenant relatifs à la racine d'Ecom Brain.
7. **Ne plus travailler dans l'ancien dossier `Obsidian Meta 1`.** Le renommer en « Obsidian Meta (ancien) » pour éviter de s'y tromper.
8. **Installer les skills (plugins).** Les plugins Claude Code (superpowers, marketing-skills, claude-seo, ui-ux-pro-max, Shopify, etc.) s'installent par PC, dans `%USERPROFILE%\.claude`, hors du vault. La synchro ne les transporte donc pas. Depuis le 2026-11-10, la liste est déclarée dans `.claude/settings.json` du vault (`extraKnownMarketplaces` + `enabledPlugins`). Fermer puis rouvrir Claude Code dans Ecom Brain : il propose d'installer les marketplaces puis les plugins, accepter tout. S'il ne propose rien, taper `/plugin`, ajouter chaque marketplace de la liste et installer chaque plugin à la main. Contrôle : `/plugin` doit lister les 10 plugins.
9. **Équipe Ads (omar, hamid, ziad, yassine).** Depuis le 2026-11-14, les 4 agents (`.claude/agents/`), leurs 10 skills (`.claude/skills/`) et leur dossier de travail (`05_CERVEAU_META_ADS/Equipe_Ads/`) sont dans le vault : la synchro les apporte. Ne pas lancer `install.ps1` du pack, qui recréerait des copies en double hors du vault. Sur le PC, il reste seulement :
   - **ffmpeg** (`winget install Gyan.FFmpeg`), pour le contrôle des vidéos ;
   - les 3 clés en variables d'environnement utilisateur, tapées par Raji dans PowerShell, jamais dans le chat ni dans un fichier du vault : `setx KIE_API_KEY "..."`, `setx ELEVENLABS_API_KEY "..."`, `setx GEMINI_API_KEY "..."`. Fermer puis rouvrir Claude Code pour qu'il les voie.
   - Contrôle : `cd "05_CERVEAU_META_ADS/Equipe_Ads"` puis `python outils/kie.py solde` affiche le solde Kie.

## Ajouter un plugin

Un plugin installé sur un seul PC n'existe pas pour l'autre. Après une installation, recopier sa ligne dans `.claude/settings.json` du vault (`enabledPlugins`, et la marketplace dans `extraKnownMarketplaces` si elle est nouvelle). L'autre PC le proposera à sa prochaine ouverture.

Les skills du vault (`.claude/skills/`) sont des dossiers réels, jamais des liens symboliques : Git pour Windows remplace un lien par un petit fichier texte, et le skill disparaît.
