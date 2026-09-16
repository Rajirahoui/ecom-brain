---
type: exemple
title: Publication Instagram — la pluie (marche à blanc du robot)
niche: le-sac-chat
cerveau: CREATION
famille: meteo-et-saisons
created: 2026-09-11
updated: 2026-09-11
tags: [instagram, exemple, carrousel, chat, meteo]
---

# Publication — « la pluie »

> Produite en marche à blanc le 2026-09-11, dans les conditions du robot :
> tirage pondéré à la graine du jour, chat Codex neuf, recette lue par Codex
> lui-même, aucun réglage à la main.

## Le moment, et d'où il vient

Famille tirée : **meteo-et-saisons** (poids éditorial 11). Aucun sac.

> « Mikey est un chat d'extérieur, bien que récemment il préfère se prélasser
> dans le salon. Durant une de ses récentes sorties, **il a été surpris par la
> pluie**… »
> — r/chats, 938 points · https://www.reddit.com/r/chats/comments/1tbsrev/

## Les 3 temps

| | Le moment | Ce qui a bougé |
|---|---|---|
| 1 | Il tient la porte. Le chat est sur le seuil, queue haute, décidé. Ciel gris, jardin encore sec. | — |
| 2 | Dehors. Le chat au milieu du jardin, les premières grosses gouttes, oreilles aplaties, tête levée. | il pleut |
| 3 | Dedans. Le chat trempé, poil plaqué, flaque sous lui, vexé. Lui accroupi, une serviette à la main, il n'ose rien dire. | il est rentré |

Fil rouge imposé : la même porte, le même sol, la même lumière grise.

## La bulle

Sur la slide 3, et **c'est le chat qui parle** — la queue pointe sur lui, pas
sur l'humain. Premier cas où le locuteur n'est pas le personnage humain ; le
script suit le champ `tete` du `.meta.json`, il gère les deux sans changement.

```bash
python3 _Scripts/social_bulle.py \
  Niches/le-sac-chat/sorties/2026-09-11-pluie-v3.png \
  Niches/le-sac-chat/sorties/2026-09-11-pluie-v3-bulle.png "Pfff…"
```

## La légende

```text
J'avais un plan 🙄

Sortir. Faire trois pas. Regarder la haie. Revenir.

Un plan simple. Un plan de professionnel.

Il a ouvert la porte, il a regardé le ciel, il a fait cette tête... vous savez, la tête de celui qui sait quelque chose que vous ne savez pas.

Je suis sorti quand même. Évidemment.

Le jardin était très bien pendant environ quarante secondes.

Ensuite le ciel s'est ouvert. Pas une petite pluie de rien du tout... non non. La vraie.

Je suis rentré. Je n'ai regardé personne. Je me suis assis au milieu du salon avec toute ma dignité et la moitié de mon volume habituel 💧

Il est arrivé avec la serviette. Il n'a rien dit. C'est tout ce que je lui demandais.

Chez vous, il fait comment quand il rentre trempé ? 🐾
```

## Les hashtags

```text
#chat #chats #chatdefrance #monchat #amoureuxdeschats #viedechat #chatlover
#instachat #proprietairedechat #chatmignon #catsoffrance #ronron
#lesacchat #vieavecunchat
```
