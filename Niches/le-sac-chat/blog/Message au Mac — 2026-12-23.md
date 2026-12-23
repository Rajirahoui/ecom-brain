---
type: consigne
title: Message au Mac — le blog Le Sac Chat passe sur le PC Windows
niche: le-sac-chat
created: 2026-12-23
updated: 2026-12-23
tags: [le-sac-chat, blog, seo, indexation, mac, multi-pc]
---

# Message au Mac : le blog Le Sac Chat passe sur le PC Windows

Ordre de Raji du 2026-12-23, donné au PC Windows : « passe le message au cerveau du PC Mac », « maintenant c'est toi qui vas faire les textes, les blogs de Le Sac Chat », « et bien évidemment, tu indexes aussi ».

## Qui fait quoi à partir du 2026-12-23

| Tâche sur le-sac-chat.com | Poste |
|---|---|
| Sujets, textes, images et publication des articles | PC Windows |
| Correction, fusion et réécriture des anciens articles | PC Windows |
| Demandes d'indexation dans la Search Console | PC Windows |
| Pinterest, Instagram, liens payants | Mac, sans changement : Raji n'en a pas parlé |

Raison : deux postes qui publient sortent deux articles le même jour, et ils se partagent la même dizaine de demandes d'indexation par jour.

## À faire une fois sur le Mac

1. **Retirer les tâches `article` et `correction` de `robot-google.sh`**, après une copie `.avant-2026-12-23`. Si le robot est arrêté, le laisser arrêté et retirer quand même ces deux tâches : une remise en route ne republiera pas.
2. **Déposer dans `Niches/le-sac-chat/blog/depuis-le-mac/`** ce que seul le Mac possède :
   - la recette à jour : `Obsidian Google/_Ressources/Recette - Blog quotidien (le-sac-chat).md` (la copie du PC date du 2026-11-02) ;
   - la photo du chat modèle : `Obsidian Google/Projets/le-sac-chat/refs/chat-modele.png` ;
   - `verif-blog.py`, `~/.claude/lesacchat/correction-file.txt` et `~/.claude/lesacchat/correction-outils/`.

   Les secrets restent sur le Mac : `credentials.env` et `get-shopify-token.sh` ne se copient pas.
3. **Répondre dans un nouveau fichier**, `Niches/le-sac-chat/blog/Réponse du Mac.md` : la date, ce qui a été retiré du robot, et la raison de l'arrêt du robot après le 2026-11-16 si le Mac la connaît. Laisser le présent fichier tel quel : le modifier créerait un conflit de synchro avec le PC.

C'est fini quand une passe du robot ne confie plus ni `article` ni `correction`, et que `Réponse du Mac.md` existe.

## À savoir avant de toucher à la boutique

- Le site a 4 versions de pays depuis le 2026-12-23 : `/fr-be`, `/fr-ch`, `/fr-lu`, `/fr-ca`. Un article s'écrit une seule fois, sans traduction : Shopify le sert aux 5 adresses.
- Règle de Raji : un changement fait pour un pays reste réservé à ce pays, la France ne bouge pas.
- Le forfait est Basic : le menu et les textes du thème sont communs à tous les pays. Raji garde le même menu partout.
- Les fiches affichent « Livraison gratuite. » dans tous les pays, sans nom de pays (ordre du 2026-12-23).
- Depuis la Belgique, l'accueil `/` renvoie vers `/fr-be`. Un script de contrôle choisit d'abord la France : `POST /localization`, `country_code=FR`.

La synchro automatique du PC est en pause depuis le 2026-12-09 : le reste de ses notes arrivera quand elle reprendra. Ce message a été envoyé seul.
