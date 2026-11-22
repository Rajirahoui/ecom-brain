---
type: campagne
produit: "Ardoise lumineuse LED + feutres (Magic Sketch / Lystavle)"
boutique: Tildane
concurrent: "Lekverk (lekverk.no), page Meta 1427476283774522"
created: 2026-11-22
tags: [meta-ads, analyse-concurrentielle, qamar-v2]
---

# Relevé du 22-11 : Lekverk six jours après, et les concurrents en France

Hub : [[05_CERVEAU_META_ADS/00_Cerveau META|META]] · relevé précédent : [[2026-11-16 - Relevé complet Lekverk (textes, tests, angles)]] · campagne : [[2026-11-22 - Brief campagne Ventes testing]].

Demande de Raji (22-11, soir) : « Est-ce qu'il continue, est-ce qu'il a changé quelque chose, est-ce que ça marche toujours ? », et regarder les autres concurrents.

## Comment le relevé a été fait

- Bibliothèque publicitaire Meta **sans compte Facebook**, dans le Chrome d'un second profil piloté par l'extension Playwright. Le navigateur `playwright-meta` était occupé par une autre session.
- Même méthode que le 16-11 : page Lekverk, tous pays, tri par impressions décroissantes, pubs actives puis inactives. Les données viennent de la réponse brute de la Bibliothèque.
- Fichiers dans `_donnees-2026-11-22/` :
  - `brut-lekverk-active.json` et `lekverk-active.json` : les 82 pubs actives, dans l'ordre du tri ;
  - `brut-mots-cles-fr.json` et `concurrents-fr.json` : la recherche par mots-clés en France, regroupée par annonceur ;
  - `concurrents.py` : le regroupement par annonceur. L'extraction des pubs reprend `_donnees-2026-11-16/extraire.py`.

## Lekverk : il continue, et il a changé une chose

### Les chiffres

- **82 pubs actives**, comme le 16-11. Une pub a disparu, une autre est arrivée.
- **Il dépense toujours** : 48 pubs ont diffusé aujourd'hui, contre 39 le 16-11. Le champ « fin » d'une pub active donne son dernier jour de diffusion.
- 34 pubs sont encore « actives » mais n'ont rien diffusé depuis 1 à 14 jours. Ce sont surtout des pubs du lot du 01-10 placées au milieu ou en bas du classement, et les pubs Halloween.
- **L'offre n'a pas changé** : 449 kr (barré 599), 2 pour 799 kr, 3 pour 1 099 kr, +49 kr pour 7 feutres en plus, Black Month. La fiche affiche 4,9/5 sur 25 avis.

⚠️ **Correction du relevé du 16-11.** « 0 pub inactive » ne voulait pas dire que Lekverk n'avait rien coupé. Lekverk ne diffuse qu'en Norvège, hors Union européenne : une pub coupée **disparaît** de la Bibliothèque au lieu de passer dans les inactives. La seule façon de voir ce qu'il coupe est de comparer deux relevés.

### Ce qui a changé depuis le 16-11

1. **La page article « 8 raisons » gagne.** C'est le test de tunnel lancé le 16-11 : la pub mène d'abord à un article, puis à la fiche produit. Le 16-11 il était trop tôt pour juger ; aujourd'hui, les pubs de ce tunnel montent :
   - l'image du **contenu de la boîte** (« Klar for neste tegneidé » : ardoise, feutres, câble USB, chiffon, avec le texte gagnant T02) passe du **rang 77 au rang 6** en 6 jours, et elle diffuse aujourd'hui. C'est exactement la même image que la pub du 12-11 vers la fiche produit, qui n'a diffusé qu'un jour. Lekverk a donc gardé l'image et changé la destination ;
   - la vidéo « problème » T16 (l'enfant se lasse de chaque activité en 5 minutes) passe du **rang 79 au rang 30** ;
   - la vidéo T18 (« les parents remplacent le temps d'écran par CECI ») passe du rang 81 au rang 63 ;
   - nouvelle vidéo du 16-11, même tunnel : « **Voilà comment mon enfant de 3 ans a fini par trouver ça amusant d'apprendre les lettres** ». Elle est au rang 76 et ne diffuse plus depuis le 20-11. C'est probablement un test perdu.
2. **Une pub du haut du classement a été coupée** : la vidéo **1079848934963556** (rang 2 le 16-11, lancée le 01-10, « dessin sur papier, pastille Black Friday »). Son dernier jour de diffusion était le 16-11 ; elle n'est plus dans la Bibliothèque. ⚠️ **C'est la source de notre B002.**
3. Le haut du classement ne bouge presque pas : la pub n°1 (T01, vidéo du 12-10) reste n°1, et le texte T02 occupe toujours la quasi-totalité du top 25.

### Nos 8 vidéos sources, une par une

| Notre créa | Pub Lekverk | Rang 16-11 | Rang 22-11 | Dernier jour de diffusion |
|---|---|---|---|---|
| B001 | 1092338343698191 | 1 | **1** | 22-11 ✅ |
| B002 | 1079848934963556 | 2 | **disparue** | 16-11 ❌ |
| B003 | 1820992266006842 | 3 | 2 | 22-11 ✅ |
| B004 | 2082712205711650 | 5 | 4 | 22-11 ✅ |
| B005 | 2373107846840581 | 7 | 7 | 22-11 ✅ |
| B006 | 1803990384275543 | 9 | 10 | 22-11 ✅ |
| B007 | 4575817132735418 | 11 | 11 | 20-11 ⚠️ plus de diffusion depuis 2 jours |
| B008 | 998841653226228 | 13 | 15 | 22-11 ✅ |

Six sources sur huit tournent encore normalement. B002 reste une pub qui a dépensé (rang 2 après 6 semaines), mais Lekverk l'a coupée ; ce peut être la pastille Black Friday plutôt que la pub elle-même. On ne connaît pas la raison.

## Les concurrents en France

_(section remplie à la fin de la recherche par mots-clés)_
