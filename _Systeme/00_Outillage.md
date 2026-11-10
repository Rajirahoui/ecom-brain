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

## Navigateur — profil isolé aujourd'hui, Chrome réel après l'ingest

Deux modes possibles pour le serveur Playwright, et le choix n'est pas neutre :

| Mode | Ce qu'il pilote | Ce qu'on y gagne, ce qu'on y perd |
|---|---|---|
| **Profil isolé** *(actif)* | un navigateur dédié, session persistante | **la session Skool y vit** (connectée le 2026-08-13, encore nécessaire aux modules 09 et 13). Trends, transparence publicitaire Google et bibliothèque Meta fonctionnent sans aucun login. |
| **Extension** | le Chrome réel de Raji, avec ses sessions ouvertes | accès aux services qui exigent un compte. Exige l'extension Playwright MCP installée, et fait perdre l'accès à la session Skool du profil isolé tant qu'on est dessus. |

> [!note] Décision du 2026-08-15 — bascule différée, avec déclencheur
> On reste sur le profil isolé **jusqu'à la fin de l'ingest de La Meute** (modules 09 et 13), pour ne pas perdre la session Skool en cours d'exploitation. On bascule ensuite, pour la phase de recherche produit.
> **Pour basculer** : ajouter `--extension` aux `args` du serveur `playwright` dans `.mcp.json`, puis redémarrer la session. Le jeton est déjà en place et n'a pas à être retouché.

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
