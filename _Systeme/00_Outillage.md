---
type: hub
title: Outillage — ce qui ne sert aucun cerveau en particulier
updated: 2026-08-11
tags: [outillage, systeme, recettes, skills]
aliases:
  - Outillage
  - Systeme
---

# 🧰 Outillage

> **Ce que c'est.** Les recettes et cartes transverses : elles servent le vault entier, donc aucun cerveau ne peut les revendiquer. Elles vivent ici pour cette seule raison.
> **Ce que ce n'est pas.** Un fourre-tout. Un fichier qui sert *un* cerveau appartient à ce cerveau, pas ici.

---

## Test d'appartenance

Avant de poser un fichier dans `_Systeme/`, une seule question : **quel cerveau s'en sert ?**

| Réponse | Destination |
|---|---|
| un seul cerveau | le dossier de ce cerveau |
| deux cerveaux, pour un même livrable | le cerveau qui produit le livrable |
| aucun en particulier — c'est de l'outillage | ici |
| c'est de la connaissance cumulative | `wiki/` |
| c'est un gabarit d'artefact de niche | le cerveau qui remplit cet artefact |

Exemple d'application : `Niche — index (template)` a quitté ce dossier le 2026-08-11 pour `04_CERVEAU_NICHE_ET_SOURCING/` — c'est le cerveau qui ouvre les niches qui s'en sert, donc il lui appartient.

## Carte

| Fichier | Type | Ce qu'il sert | Quand l'ouvrir |
|---|---|---|---|
| [[_Systeme/Skills — carte d'intégration]] | carte | quel skill / MCP à quelle étape du pipeline, invoqué comment, produit quoi | dès qu'une étape demande un outil externe |
| [[_Systeme/Recette transcription vidéo]] | recette | couche 1 du mode INTELLIGENCE : vidéo → transcript horodaté → page source avec claims | à chaque dépôt de vidéo ou de formation |
| [[_Systeme/Synchro multi-PC (GitHub)]] | recette | Ecom Brain synchronisé entre le Mac et le PC Windows par GitHub : hooks, protections, mise en route du PC Windows | à l'installation d'un PC, ou quand la synchro affiche « CONFLIT » |
| [[_Systeme/Recette Knowledge Brain]] | recette | couche 2 : claims → concepts et entités durables, résolus contre l'existant, tracés jusqu'à la source | après une ingestion, quand les claims doivent devenir de la connaissance |

Les deux recettes s'enchaînent : transcription d'abord, Knowledge Brain ensuite. Ne jamais lancer l'une au milieu d'un build de store — c'est un mode différent.

## Scripts

Le code vit dans `_Scripts/`, pas ici. Les recettes ci-dessus s'y adossent :

| Script | Rôle |
|---|---|
| `_Scripts/route.py` | lit les tables de routage de `00_CERVEAU_MERE/00_Orchestrateur` § 3 et rend la ligne qui matche une demande — `--lint`, `--test "phrase"`, `--hook` |
| `_Scripts/test_route.py` | tests du routeur (20 assertions, zéro dépendance) — à relancer après toute modification des tables § 3 |
| `_Scripts/skool_pipeline.py` | téléchargement HLS → Whisper → transcript daté + images clés ; idempotent |
| `_Scripts/transcribe.sh` | vidéo (URL ou fichier) → transcript horodaté dans `raw/transcripts/` |
| `_Scripts/srt2md.py` | sous-titres → markdown horodaté |
| `_Scripts/graph_audit.py` | mesure la santé du graph et le respect de la discipline de liens |
| `_Scripts/delink.py` | applique la discipline : dégrade en chemin code-inline tout wikilink qui la viole |
| `_Scripts/relink.py` | réécrit les wikilinks après un déplacement de fichiers |
| `_Scripts/chrome_invisible.sh` | lance un Chrome pilotable par CDP sans aucune fenêtre (headless, sessions gardées) · tests : `_Scripts/test_chrome_invisible.py` |
| `_Scripts/playwright_mcp_invisible.sh` | serveur MCP `playwright` branché sur ce Chrome invisible (portée locale) · tests : `_Scripts/test_playwright_mcp_invisible.py` |

## Zéro fenêtre — ordre de Raji du 2026-11-11

> [!important] Rien de ce qu'un robot ou une session ouvre ne doit apparaître à l'écran
> « Elle tourne, mais moi je ne dois pas la voir. » Ni Chrome, ni VS Code, ni Terminal, ni l'app ChatGPT. La seule exception est une page que Raji demande lui-même à voir.

| Besoin | Comment, sans fenêtre |
|---|---|
| Un Chrome pilotable par CDP | `sh _Scripts/chrome_invisible.sh <port> <dossier-profil>` : Chrome en mode headless, qui garde les sessions du profil. Jamais lancer le binaire Chrome à la main, jamais `open -a`. |
| Un site où Raji doit se connecter | `chrome_invisible.sh --visible <port> <profil>` le relance en fenêtre, **sur sa demande seulement**. Le robot le repasse invisible à son réveil suivant. |
| Naviguer avec le MCP | le serveur `playwright` passe par `_Scripts/playwright_mcp_invisible.sh` : Chrome invisible du lanceur commun, port 9450, profil `~/.claude/pw-mcp-invisible`. Sur un profil neuf, Google peut répondre par sa page de vérification : on ne la contourne pas. `chrome-raji` pilote le vrai Chrome de Raji par l'extension et ouvre un onglet devant lui : seulement s'il le demande. Il est déclaré en portée locale (`claude mcp add -s local`, dans `~/.claude.json`), jeton compris, donc hors git. |
| Une image | `_Scripts/codex_image_cli.sh`. Jamais piloter l'app ChatGPT (activate, clic, cmd+V). |
| La conversation du robot Google | elle tourne dans `screen robot-claude` (la voir : `screen -r robot-claude`). Mécanique et historique : `Obsidian Google/_Scripts/robot-google.sh`, bloc « ZERO FENETRE ». |

> [!warning] Le robot Google se modifie à la source, jamais sur la copie
> La source est `Obsidian Google/_Scripts/robot-google.sh`. `~/.claude/lesacchat/robot-google.sh` n'en est qu'une copie : `sync-git.sh` du vault Google l'écrase à chaque synchro. Le 2026-11-08, le correctif « zéro fenêtre » avait été posé sur la copie. Le 09-11, la synchro l'a effacé, et VS Code, Terminal et l'app ChatGPT sont revenus pendant deux jours.

Filet de sécurité : le démon `rendre-la-main` (source `_Scripts/rendre_la_main.swift`) cache encore tout Chrome robot ou l'app ChatGPT qui prendrait le focus sans un clic de Raji.

> [!danger] Le jeton d'extension ne va jamais dans un fichier suivi par git
> `.mcp.json` et `.claude/settings.json` sont **tous les deux versionnés**. Le jeton vit dans `.claude/settings.local.json` — ignoré par git, `chmod 600` — et le fichier versionné ne porte que la référence `${PLAYWRIGHT_MCP_EXTENSION_TOKEN}`, résolue à l'exécution. Un secret commité ne s'efface qu'en réécrivant l'historique.

## Hook de routage — actif depuis le 2026-08-14

`.claude/settings.json` déclare :

```json
"hooks": {
  "UserPromptSubmit": [
    { "hooks": [ { "type": "command",
        "command": "python3 \"$CLAUDE_PROJECT_DIR/_Scripts/route.py\" --hook" } ] }
  ]
}
```

Effet : à chaque prompt de Raji, la ligne de route correspondante — mode, étape, pilote, skills exacts, gate — est injectée dans le contexte **avant** que Claude réponde. Le routage ne dépend plus de la discipline de lecture de l'agent. Sans le hook tout fonctionne encore, le routage redevient simplement manuel (`python3 _Scripts/route.py --test "…"`).

> [!warning] Ce que le classifieur autorise vraiment
> Il refuse par défaut toute écriture de l'agent dans `.claude/settings.json`. Il **passe si Raji l'autorise explicitement dans le tour courant** — c'est ainsi que ce hook a été posé. Deux conséquences : un agent ne s'accorde jamais ses propres permissions de sa propre initiative, et l'autorisation ne se reporte pas au tour suivant. Le refus reste le défaut, pas l'exception.

Le hook se tait quand aucun mot-clé ne matche, et sur JSON malformé — un hook qui plante bloquerait chaque prompt. Après toute modification des tables § 3 de `00_CERVEAU_MERE/00_Orchestrateur` : `python3 _Scripts/test_route.py` puis `python3 _Scripts/route.py --lint`.
