---
type: livrable
title: "Audit GSC : chute des impressions du 08/10"
niche: arbre-a-chat
etape: 10
releve: 2026-10-13
source: Search Console API, sc-domain:chateliers.com
tags: [ecom, seo, gsc, blog, arbre-a-chat]
---

# Audit GSC : chute des impressions du 08/10

## Symptôme

Impressions web par jour : 55 à 97 du 16 au 30/09, pic de 151 à 227 du 02 au 07/10, retour à 58-99 depuis le 08/10.

## Cause

Le pic venait des articles « arbre à chat + enseigne ». Chacun entre en position 6 à 9 à sa sortie, tient 3 à 7 jours, puis tombe à **0 impression** d'un jour à l'autre.

| Article | Publié | Fenêtre visible | Imp./jour pendant | Après |
|---|---|---|---|---|
| arbre-a-chat-b-m | 24/09 | jusqu'au 07/10 | 22 à 51, pos. 8-9 | 0 |
| arbre-a-chat-ikea | 01/10 | 02 au 05/10 | 7 à 35, pos. 7-8 | 0 |
| arbre-a-chat-la-foir-fouille | 30/09 | 01 au 03/10 | 4 à 40, pos. 8-9 | 0 |
| arbre-a-chat-noz | 04/10 | 05 au 07/10 | 11 à 16, pos. 5-6 | 0 |

Temu, Action et Leclerc avaient suivi le même chemin plus tôt. Animalis, Zooplus et Gifi tiennent encore (pos. 8-10).

## Ce qui a été écarté

- Pages en 200, `index, follow`, inspection d'URL « Envoyée et indexée » sur les quatre.
- Aucun article modifié dans Shopify avant sa chute (updatedAt relevé par Admin API).
- Aucun commit thème entre le 03 et le 09/10.
- Ni Discover ni Actualités : 0 impression. Images : 557 sur trois semaines, stable.

## Conséquence

- La base réelle est autour de 60 à 90 impressions par jour ; le pic était un test de fraîcheur de Google, pas un acquis perdu.
- Un nouvel article d'enseigne achète une semaine de visibilité au mieux. On laisse sortir les quatre déjà programmés (14 au 17/10), on n'en écrit plus.
- Le levier est sur les pages qui vendent : `arbres-a-chat` pos. ~42, `arbres-muraux` ~79, `griffoirs` ~62, fiches entre 40 et 90.

## Suite

- Teardown concurrents et trous de collection : `SEO — teardown concurrents et trous de collection (2026-10-13)`.
- Audit des pages money et canonical : `SEO — audit pages money et canonical (2026-10-13)`.

## Relevé du 14/10

- Données finales arrêtées au 11/10 (79 impressions). Le 12/10 (53) et le 13/10 (33) sont provisoires, la vue « 24 heures » de l'interface encore plus.
- Positions stables : Animalis 7-8, Gifi 8-10, Zooplus 8-10, herbe à chat 6-11. Aucun signe de pénalité.
- Robots `index, follow` et code 200 revérifiés sur l'accueil, deux articles, `griffoirs` et une fiche.
- Ce qui baisse vraiment : les articles d'enseigne sortis de leur fenêtre, et le volume minuscule des requêtes restantes (2 à 20 impressions par page et par jour), donc un bruit fort d'un jour à l'autre.
- Juger le 12 et le 13/10 seulement une fois passés en final (vers le 15-16/10).
- Interface GSC lue le 14/10 : aucune action manuelle, aucun problème de sécurité, 64 pages indexées (environ 60 avant le 04/10), sitemap lu le 13/10 sans erreur.
- Inspection des 91 URL du sitemap : 62 indexées, 4 « détectées, non indexées », 25 inconnues de Google (fiches et collection sol-plafond du 13/10, pages légales, articles récents ou programmés). Aucune de ces 29 n'a jamais eu d'impression : elles n'expliquent pas la baisse.
- B&M, Noz, IKEA, La Foir'Fouille, Action, Leclerc : toujours indexés. Ils ne sont pas sortis de l'index, ils ont perdu leur position.
