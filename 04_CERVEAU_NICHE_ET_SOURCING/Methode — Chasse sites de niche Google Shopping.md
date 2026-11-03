---
type: methode
title: "Chasse aux sites de niche Google Shopping"
cerveau: NICHE
updated: 2026-11-02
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

Le site vend un produit, un objet, et pas de la nourriture (Raji, 2026-11-01). Du 2026-10-31 au 2026-11-01, Raji avait demandé seulement des sites de drop, et Claude en avait tiré des exclusions : fournisseurs pour professionnels, fabricants et artisans, revendeurs de marques, pièces par référence, matière au mètre. Les passes 10 à 12 n'ont plus livré que 4 à 13 sites. Raji a retiré ces exclusions (« retire ta règle qui écarte des sites, je crois que tu le fais mal ; le site doit vendre un produit, pas de la nourriture ») et veut beaucoup plus de sites par passe, avec beaucoup plus de mots de produits.

## Les deux sources, en appels API

- **Barre de recherche de Transparency** : un mot (« miroir ») donne les sites dont le nom le contient (lumiroir.fr, decomiroirs.fr, beaumiroir.fr…). Elle lit le nom de domaine tel qu'il est écrit, et rend 50 domaines au plus par mot. Test du 2026-11-01 : « sac banane » trouve lesacbanane.com, mais « lasalopette » ne trouve pas la-salopette.fr. Un mot composé se cherche donc deux fois, attaché et avec des tirets (« lit-bebe » et « litbebe »). Pour un mot courant (lampe, sac, jouet), les 50 premiers domaines ne sont qu'une partie : ses mots composés (« lampe-chevet », « jouet-bois ») en trouvent d'autres. Règle de Raji (2026-11-01) : seul le même mot compte comme déjà cherché (« lampe » et « lampes ») ; « lampe de chevet » est un autre mot. Mesure du 2026-11-02 : en passes 14 et 15, les mots composés ont ramené 100 puis 19 domaines, les mots simples 1 716 puis 3 588. Une passe se fait donc surtout de noms simples de 6 lettres au moins, en plusieurs langues ; quelques mots composés trouvent des boutiques très ciblées (levelopliant.fr, butdefoot.fr). Raji veut des mots de la vie de tous les jours, toutes familles confondues (bébé, maison, déco, cuisine, vêtements). La liste officielle des catégories de Google Shopping en français (`https://www.google.com/basepages/producttype/taxonomy-with-ids.fr-FR.txt`, 5 596 catégories) sert de réserve de mots. Avant de regarder ses campagnes, Claude lit son plan du site (sitemap) et juge sur ses produits si c'est un site de niche. Il écarte les autres : généralistes, enseignes, services locaux, produits sans rapport avec le mot (« arrangement » pour « rangement »). Deux règles de Raji : regarder la niche avant les campagnes, pour ne pas perdre de temps (2026-10-27) ; la juger sur les produits, jamais sur le seul nom du site (2026-10-29). Les passes 2 à 4 avaient écarté 3 887 domaines sur leur seul nom ; la passe de rattrapage les rejuge sur leur plan du site. Chaque site gardé passe ensuite la règle, annonce par annonce. Cette source trouve les boutiques qui portent le nom du produit.
- **Base publique de Google** : 5 000 fichiers mis à jour chaque jour, où la règle est déjà lisible annonce par annonce (pays, dates, affichages Shopping). Elle donne les annonceurs, mais pas leur site. Le site se retrouve par le nom de l'annonceur, puis se vérifie : le domaine proposé doit porter des annonces de cet annonceur. Cette source trouve aussi les boutiques à nom de marque. Mesure du 2026-11-03 : seuls les fichiers 0 à 2 599 portent des annonces récentes (environ 65 000 lignes chacun). À partir du 2 600, les fichiers n'ont plus que des annonces dont la dernière diffusion date de 2025, et aucune ne passe la règle des 7 jours : le registre les marque lus. Comme Google refait la base chaque jour, relire un fichier déjà lu ramène 2 à 4 annonceurs neufs. Quand les fichiers 0 à 2 599 sont tous lus, on les remet à relire en retirant leurs numéros de `fichiers_base` dans le registre.

Google Search n'est pas une source. Il demande un navigateur, et il a bloqué l'adresse du VPN de Raji après quelques recherches.

## Les pièges

- **Annonces mélangées** : c'est l'erreur thomaskent. La preuve vient d'une seule annonce.
- **Annonces texte** : le filtre Shopping de Transparency renvoie aussi les annonces texte qui ont débordé sur l'onglet Shopping. Seule une annonce produit (format 2 dans la recherche, avec photo et prix) prouve une vente sur Google Shopping. Le 2026-10-28, my-housse.fr avait été validé par une annonce texte de 2021 : environ 1 000 affichages sur Shopping, le reste sur la recherche Google.
- **Sites étrangers** : la barre de recherche renvoie aussi des .nl, .de, .be ou des sites québécois. Ils sont gardés depuis le 2026-10-29 : Raji veut tout site qui a des campagnes Google Ads en France, où qu'il soit basé et quelle que soit sa langue. Seules ses campagnes en France comptent.
- **Marques** : les montres et les bijoux ramènent surtout des marques (Yema, Chopard, Fred). Claude juge au cas par cas, sur le nom de l'annonceur, le site et le volume d'affichages.
- **Freins** : Transparency et Shopify répondent 429 si on va trop vite. Le rythme est de 15 s entre deux appels Transparency et de 10 s entre deux boutiques Shopify. Depuis le 2026-10-31, deux Chrome se partagent chaque lot, chacun à 15 s, le second décalé de 7,5 s : Google voit un appel toutes les 7,5 s. Raji l'a testé avant : 28 min à ce rythme, environ 226 appels, aucun refus. Le 2026-11-01 au soir, à sa demande, la passe 14 essaie quatre Chrome : les départs s'étalent sur les 15 s, Google voit un appel toutes les 3,75 s. Au premier frein, la passe repasse d'elle-même à deux Chrome pour la suite (`CHROMES_APRES_FREIN`). Six, onze puis vingt Chrome ont suivi, sans frein. Le 2026-11-02, Raji a vu ces Chrome peser des dizaines de gigaoctets sur son Mac (« les fenêtres doivent se fermer quand t'en as plus besoin »). Depuis, une passe ouvre un seul Chrome et partage chaque lot entre vingt onglets séparés, chacun avec ses cookies et ses 15 s : Google voit le même rythme. Un Chrome à part pesait environ 490 Mo, dont 260 Mo de moteur et deux menus cachés de la barre d'adresse ; un onglet de plus pèse environ 110 Mo. Quand macOS signale que la mémoire manque, la passe ouvre moitié moins d'onglets, et deux seulement au niveau critique. Les boutiques Shopify se reconnaissent à leur adresse IP, sans requête ; les autres sites se lisent en parallèle. Une coupure de connexion est réessayée trois fois, à 30 s d'intervalle, puis compte comme un frein. Le 429 de Shopify n'arrête que la lecture des boutiques Shopify : les autres sites sont lus quand même, et les boutiques réessaient toutes les 30 min, trois fois au plus. Une boutique dont le plan n'est toujours pas lu arrive au tri notée « sans plan : non lu », et on la garde. S'il ne reste que 50 boutiques au plus, la passe ne les attend pas et les envoie tout de suite au tri ainsi : le 2026-11-01, la passe 10 avait attendu 1 h pour lire 18 catalogues. Le 2026-10-31, un frein de Shopify avait coupé la lecture de tous les sites : 1 999 domaines de la passe 8 étaient arrivés au tri sans plan. Le 429 d'un autre hébergeur (défi anti-robot de Vercel ou de Cloudflare) ne bloque que ce site, noté « bloque ». Le 2026-10-28, un site sur Vercel avait coupé les catalogues de 356 sites.
- **Page « sorry »** : Google renvoie vers sa page « sorry » une adresse qui l'appelle trop, et la lui ferme pendant des heures. Le 2026-10-28, le VPN de Strasbourg puis l'adresse belge de Raji y sont passés, la seconde après environ 220 appels espacés de 5 s : d'où les 15 s. Sur un frein, la passe avance d'abord ce qui ne passe pas par Transparency : les fichiers de la base publique qui lui manquent (servis par Cloud Storage) et les catalogues Shopify des sites déjà validés. Puis elle réessaie toutes les 30 min, 12 h au plus, avant de sortir en frein. On attend que Google rouvre l'adresse : changer d'adresse pour passer quand même (autre VPN, autre machine), ce serait contourner sa protection. On ne teste jamais l'accès avec curl : curl reçoit toujours la page « sorry ».
- **Mac endormi** : capot fermé, le Mac dort et rien ne tourne. La passe se lance sous `caffeinate -i`, qui empêche la veille tant que le capot reste ouvert, et ses attentes suivent l'horloge murale : au réveil, elle repart aussitôt. Le 2026-10-28, une pause de 30 min a duré 6 h, parce qu'elle suivait une horloge arrêtée pendant la veille.
- **Chrome fermé** : le Chrome sans fenêtre qui porte les appels peut mourir en cours de passe. Le 2026-10-30, un plantage de MTLCompilerService l'a fermé ; le 2026-10-31 à 21 h 46, Raji l'a fermé depuis la fenêtre « mémoire saturée » de macOS, où il porte le même nom que son propre Chrome. C'est un frein comme un autre : la passe garde ce qui est fait, attend 30 min sur place, puis reprend avec un Chrome neuf.
- **Aucun clic sur une publicité** : un clic fait payer le concurrent, et des clics automatiques comptent comme de la fraude.

## Ce que Claude rend, et ce qu'il ne fait pas

Claude rend un tableau avec, pour chaque site : le site, la niche, le vendeur, la date de début des pubs Shopping en France, les affichages en France, le lien de l'annonce et la mention « déjà vu ». Raji a validé ce format le 2026-10-27. À côté de la note, une page « liens à vérifier » s'ouvre dans le navigateur : le site et l'annonce, un clic chacun. Raji l'a demandée le 2026-10-28 pour vérifier plus vite.

Sur Transparency, une annonce produit porte le format « Image ». Selon l'endroit où elle passe, elle s'affiche en carte avec prix (résultats Google, onglet Shopping) ou en photo, titre et nom de la boutique (YouTube, Discover). Les deux sont la même annonce, tirée du flux de produits. Une bannière ne passe jamais dans la recherche Google ni dans l'onglet Shopping. L'essentiel des affichages d'une annonce produit se fait dans les résultats Google, au carrousel « produits sponsorisés ».

La rentabilité, le volume de recherche en France et le sourcing restent à Raji. Le registre `Recherches/_registre-chasse-niche.json` garde ce qui a été cherché, vérifié et rendu, ainsi que les réponses de Raji.
