---
type: methode
title: "Chasse aux sites de niche Google Shopping"
cerveau: NICHE
updated: 2026-10-27
tags: [methode, chasse-niche, google-shopping, transparency, concurrents]
---

# Chasse aux sites de niche Google Shopping

Hub : [[00_Cerveau NICHE]].

Méthode de Raji, posée le 2026-10-27. Claude cherche des sites de niche qui vendent sur Google Shopping en France et rend la liste avec la preuve de chaque site. Raji vérifie la demande en France et décide de relancer la niche. Le skill `chasse-sites-niche` déroule une passe. Les scripts sont dans `_Scripts/chasse_niche/`, et le design dans `docs/superpowers/specs/2026-10-27-chasse-sites-niche-google-ads-design.md`.

## La règle de Raji

Un site est validé quand **une même annonce** :
- est diffusée en France, au format Shopping ;
- a commencé en France il y a au moins 90 jours (« 3 à 4 mois minimum ») ;
- est encore diffusée cette semaine (dernière diffusion il y a 7 jours au plus) ;
- a au moins 20 000 affichages (impressions) en France. C'est la borne basse de la fourchette de Transparency qui compte : « 15 000 à 20 000 » ne passe pas. Raji a fixé ce minimum le 2026-10-27.

La preuve tient sur une seule annonce. On ne combine jamais la date d'une annonce avec celle d'une autre. Le 2026-10-27, thomaskent.co.uk avait été validé à tort de cette façon : une vieille annonce arrêtée, plus une jeune annonce active.

`2023-03-01` est la date la plus ancienne que Transparency affiche pour la France. Elle se lit « au moins depuis 03-2023 ».

La règle ne se vérifie que dans l'Union européenne. Au Royaume-Uni et aux États-Unis, Transparency ne donne ni la date de début par pays ni les affichages.

## Le site de niche

Un site de niche vend une seule famille de produits, qu'on dit en un mot : miroirs, horloges murales, poufs, carillons. Il propose plusieurs modèles de la même chose. C'est un petit vendeur, pas une grande enseigne, une place de marché ou une marque connue. Une boutique de 1 à 3 produits reste dans la liste, avec la mention « mono-produit ». La niche doit être licite et pouvoir se montrer sans femme (gate HALAL), sinon elle sort dès la recherche.

## Les deux sources, en appels API

- **Barre de recherche de Transparency** : un mot (« miroir ») donne les sites dont le nom le contient (lumiroir.fr, decomiroirs.fr, beaumiroir.fr…). Avant de regarder ses campagnes, Claude regarde sur son nom si c'est un site de niche et écarte les autres : sites étrangers, services locaux, enseignes, mot pris dans un autre mot (« arrangement » pour « rangement »). C'est la règle de Raji du 2026-10-27, pour ne pas perdre de temps. Chaque site gardé passe ensuite la règle, annonce par annonce. Cette source trouve les boutiques qui portent le nom du produit.
- **Base publique de Google** : 5 000 fichiers mis à jour chaque jour, où la règle est déjà lisible annonce par annonce (pays, dates, affichages Shopping). Elle donne les annonceurs, mais pas leur site. Le site se retrouve par le nom de l'annonceur, puis se vérifie : le domaine proposé doit porter des annonces de cet annonceur. Cette source trouve aussi les boutiques à nom de marque.

Google Search n'est pas une source. Il demande un navigateur, et il a bloqué l'adresse du VPN de Raji après quelques recherches.

## Les pièges

- **Annonces mélangées** : c'est l'erreur thomaskent. La preuve vient d'une seule annonce.
- **Extensions étrangères** : la barre de recherche renvoie aussi des .nl, .de ou .hu. Elles sont écartées.
- **Marques** : les montres et les bijoux ramènent surtout des marques (Yema, Chopard, Fred). Claude juge au cas par cas, sur le nom de l'annonceur, le site et le volume d'affichages.
- **Freins** : Transparency et Shopify répondent 429 si on va trop vite. Le rythme est de 5 s entre deux appels Transparency et de 10 s entre deux boutiques. Une coupure de connexion est réessayée trois fois, à 30 s d'intervalle, puis la passe s'arrête comme sur un frein. Une passe arrêtée reprend là où elle s'était arrêtée.
- **Aucun clic sur une publicité** : un clic fait payer le concurrent, et des clics automatiques comptent comme de la fraude.

## Ce que Claude rend, et ce qu'il ne fait pas

Claude rend un tableau avec, pour chaque site : le site, la niche, le vendeur, la date de début des pubs Shopping en France, les affichages en France, le lien de l'annonce et la mention « déjà vu ». Raji a validé ce format le 2026-10-27.

La rentabilité, le volume de recherche en France et le sourcing restent à Raji. Le registre `Recherches/_registre-chasse-niche.json` garde ce qui a été cherché, vérifié et rendu, ainsi que les réponses de Raji.
