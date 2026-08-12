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
| [[_Systeme/Recette Knowledge Brain]] | recette | couche 2 : claims → concepts et entités durables, résolus contre l'existant, tracés jusqu'à la source | après une ingestion, quand les claims doivent devenir de la connaissance |

Les deux recettes s'enchaînent : transcription d'abord, Knowledge Brain ensuite. Ne jamais lancer l'une au milieu d'un build de store — c'est un mode différent.

## Scripts

Le code vit dans `_Scripts/`, pas ici. Les recettes ci-dessus s'y adossent :

| Script | Rôle |
|---|---|
| `_Scripts/transcribe.sh` | vidéo (URL ou fichier) → transcript horodaté dans `raw/transcripts/` |
| `_Scripts/srt2md.py` | sous-titres → markdown horodaté |
| `_Scripts/graph_audit.py` | mesure la santé du graph et le respect de la discipline de liens |
| `_Scripts/delink.py` | applique la discipline : dégrade en chemin code-inline tout wikilink qui la viole |
| `_Scripts/relink.py` | réécrit les wikilinks après un déplacement de fichiers |
