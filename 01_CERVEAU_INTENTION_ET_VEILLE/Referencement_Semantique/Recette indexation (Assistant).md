---
type: recette
title: Recette indexation (Assistant), demander l'indexation dans la Search Console
cerveau: INTENTION
updated: 2026-11-24
tags: [search-console, indexation, mac, metier]
---

# Recette indexation (Assistant)

> [!abstract] Mission
> Métier Mac `indexation` (Cortex : chantier Suivi Google). L'Assistant demande l'indexation de 10 URL au plus dans l'interface de la Search Console, pour une propriété. Hub : [[00_Cerveau INTENTION]].

## Gestes

Le Mac pilote la Search Console avec les outils navigateur du relais (MCP Playwright sur le Chrome 9444, seul pilote de ce Chrome), jamais avec `_Scripts/gsc_indexer.py` : un second client CDP sur le même Chrome entre en collision.

1. Avant toute demande, servir chaque URL deux fois : avec l'agent Googlebot, puis avec celui de Chrome. Une URL en 404, ou avec `noindex`, est sautée et notée `non_indexable` avec sa raison.
2. Ouvrir la propriété voulue, cliquer dans le champ « Inspecter n'importe quelle URL », saisir l'URL avec l'option de validation de la saisie (`submit`) : une seule action, jamais une touche Entrée envoyée à part (une Entrée seule hors de la page d'inspection attend l'accord de Raji). Ne pas ouvrir une adresse `/inspect?id=` directe : elle répond 404, le champ de la page d'ensemble est la seule voie.
3. Quand l'inspection est finie, cliquer « Demander une indexation » et attendre la confirmation.
4. Quota d'environ 10 demandes par jour et par propriété, partagé avec les demandes manuelles de Raji. À l'apparition de « Quota dépassé » : arrêter, marquer l'URL en cours et les suivantes `quota`.
5. URL déjà demandée : `deja_demandee`. Échec technique : `erreur` avec `detail`.

## Interdits

Sur search.google.com, un clic dont la cible se lit « Demander un examen », « Contester », « Enregistrer », « Confirmer », « Valider », « Supprimer », « Envoyer », « Soumettre », ou une case à cocher, demande l'accord de Raji, jamais donné seul. « Demander une indexation » et la saisie dans « Inspecter n'importe quelle URL » restent libres.

Ne jamais cliquer « Demander un examen » ni « Contester », ne cocher aucune attestation, ne rien faire sur les sitemaps.

## Livrable

`Niches/<niche>/indexation-<jour>.json`, vérifié par `python3 _Scripts/verifier_metier.py indexation Niches/<niche> --handle <jour>` (écrit `verif-indexation-<jour>.json`).

```json
{ "jour": "AAAA-MM-JJ", "propriete": "str",
  "urls": [{ "url": "https://...", "etat": "demandee|deja_demandee|non_indexable|quota|erreur", "raison": "str ou null", "detail": "str ou null" }] }
```

Fautes : plus de 10 URL, état inconnu, `non_indexable` sans `raison`, URL non https.
