---
type: livrable
title: "Annonces Google Ads : campagne Search muraux"
niche: arbre-a-chat
etape: 9 (lancement, acquisition Google payante)
created: 2026-10-04
updated: 2026-10-04
statut: campagne 24324164767 créée en veille le 04/10/2026, à activer par Raji après passage en Présence
tags: [ecom, google-ads, search, annonces, arbre-a-chat]
---

# Annonces Google Ads : campagne Search muraux

Sortie prévue par `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Redaction_Annonces_Search`. Elle complète [[Google Ads — Structure compte]] (la campagne Shopping) et se pilote dans [[Google Ads — Journal de pilotage]]. Racine : [[BRIEF NICHE]] § 0 (voix : vouvoiement, concret, jamais lyrique) et § 3 (objections).

> [!warning] Dérogation décidée par Raji le 04/10/2026
> La spec prévoyait le Search après 30 jours de Shopping, et aucune campagne Search en parallèle du test. Raji lance le Search mural à J1 pour acheter les requêtes que le flux Shopping ne capte pas (`arbre a chat mural` n'est dans aucun titre de flux). Les deux campagnes gardent chacune leur suffixe d'URL, pour que les ventes restent lisibles séparément.

> [!danger] La saisie se fait à la main
> Le garde-fou de permissions refuse à l'agent toute écriture qui engage de l'argent dans Google Ads. Raji saisit, l'agent relit ensuite chaque réglage dans le compte.

## Pourquoi cette campagne

Relevé du 04/10 à midi sur Shopping : 41 impressions, toutes sur des requêtes de traîne (`parcours mural pour chat`, `parcours pour chat`). Aucune sur `arbre a chat mural`. En Search, la requête se choisit, et l'outil de planification redevient le bon repère d'enchère (c'est bien l'enchère des annonces texte).

`arbre a chat` générique était exclu par la spec § 8 (acheteurs au prix, chezchat a coupé après 19 mois). **Raji l'ajoute le 04/10**, en exact, avec `design`, `bois` et `grand` : la formation demande de commencer par les collections à plus gros volume, et c'est le seul moyen de lire si le marché clique à nos prix. Le prix figure dans l'annonce pour écarter les acheteurs au prix. `xxl` et `geant` restent exclus.

## Réglages de la campagne

| Réglage | Valeur |
|---|---|
| Nom | `Search FR · Test 1 · Muraux` |
| Objectif | Ventes, objectif de conversion Achats seul |
| Type | Réseau de Recherche |
| Enchères | **Maximiser les clics, limite de CPC max. à 0,75 €** (décision de Raji du 04/10, comme la formation ; créée d'abord en CPC manuel) |
| Budget | **10 € par jour** pour quelques jours de test (décision de Raji du 04/10 ; créée à 5 €), en plus des 20 € du Shopping, dans la même enveloppe de 400 € HT |
| Réseaux | Recherche Google seule : décocher « Partenaires du Réseau de Recherche » **et** « Réseau Display » |
| Zones | France, option Présence |
| Langue | français |
| AI Max, correspondance large, composants créés automatiquement | tout désactivé |
| Annonces politiques UE | Non |
| Suffixe d'URL finale | `utm_source=google&utm_medium=cpc&utm_campaign=search_fr_test_1` |
| État à la création | en veille, activée par Raji après relecture |

Repère de budget : la règle du vault est 80 % Shopping, 20 % Search (`Structures_Campagnes_Google` § 1). À 0,60 € le clic, 5 € achètent environ 8 clics par jour.

## Groupe 1 : Arbre à chat mural

| Réglage | Valeur |
|---|---|
| Nom du groupe | `Arbre à chat mural` |
| CPC max. du groupe | **0,65 €** |
| Plafond de rentabilité | 0,66 € (moyenne des plafonds des 4 fiches murales : 0,85 · 0,68 · 0,57 · 0,57) |
| Marché | haut de page 0,10 à 0,84 € ; 4 400 recherches par mois (Ubersuggest), 1 k à 10 k (outil de planification) |
| URL finale | `https://chateliers.com/collections/arbres-muraux` |
| Chemins affichés | `arbre-a-chat` / `mural` |

Mots-clés, à coller tels quels (les crochets donnent la correspondance exacte) :

```
[arbre a chat mural]
[arbre a chat mur]
[arbre a chat mural bois]
```

| # | Titre | Car. | Axe | Épinglé |
|---|---|---|---|---|
| 1 | Arbre à chat mural | 18 | identification | position 1 |
| 2 | Arbre à chat mural en bois | 26 | identification | position 1 |
| 3 | Arbres à chat muraux | 20 | identification | position 1 |
| 4 | Rien au sol, tout au mur | 24 | levée d'objection |  |
| 5 | Livraison offerte | 17 | preuve |  |
| 6 | Satisfait ou remboursé 30 j | 27 | preuve |  |
| 7 | Retour gratuit sous 30 jours | 28 | preuve |  |
| 8 | Parcours, hamac et perchoirs | 28 | identification |  |
| 9 | Bois et sisal | 13 | preuve |  |
| 10 | Parcours mural dès 119 € | 24 | preuve |  |
| 11 | Voir la collection murale | 25 | appel à l'action |  |
| 12 | Chateliers, meubles pour chat | 29 | identification |  |

| # | Description | Car. |
|---|---|---|
| 1 | Parcours, étagères, hamac et perchoirs fixés au mur, en bois et sisal. Livraison offerte. | 89 |
| 2 | Votre chat gagne de la hauteur, vous ne perdez pas un centimètre au sol. | 72 |
| 3 | Satisfait ou remboursé pendant 30 jours. Le retour est gratuit, sans condition de montant. | 90 |
| 4 | À visser au mur : prévoyez un perçage. Rien n'est posé au sol, tout passe par le mur. | 85 |

## Groupe 2 : Parcours mural

| Réglage | Valeur |
|---|---|
| Nom du groupe | `Parcours mural` |
| CPC max. du groupe | **0,60 €** |
| Plafond de rentabilité | 0,85 € (parcours pin 5 éléments) |
| Marché | haut de page 0,07 à 0,55 € ; 1 300 recherches par mois (Ubersuggest), 1 k à 10 k (outil de planification) |
| URL finale | `https://chateliers.com/products/parcours-mural-5-elements` |
| Chemins affichés | `parcours-mural` / `pin-massif` |

Mots-clés, à coller tels quels (les crochets donnent la correspondance exacte) :

```
[parcours mural chat]
[parcours mural pour chat]
[parcours chat mural]
```

| # | Titre | Car. | Axe | Épinglé |
|---|---|---|---|---|
| 1 | Parcours mural pour chat | 24 | identification | position 1 |
| 2 | Parcours mural chat en pin | 26 | identification | position 1 |
| 3 | Parcours mural en pin massif | 28 | identification | position 1 |
| 4 | Rien au sol, tout au mur | 24 | levée d'objection |  |
| 5 | Livraison offerte | 17 | preuve |  |
| 6 | Satisfait ou remboursé 30 j | 27 | preuve |  |
| 7 | Retour gratuit sous 30 jours | 28 | preuve |  |
| 8 | Maisonnette, échelle et sisal | 29 | identification |  |
| 9 | Le parcours 5 éléments à 149 € | 30 | preuve |  |
| 10 | Un seul colis à monter | 22 | levée d'objection |  |
| 11 | Voir le parcours mural | 22 | appel à l'action |  |
| 12 | Chateliers, meubles pour chat | 29 | identification |  |

| # | Description | Car. |
|---|---|---|
| 1 | Parcours mural en pin massif : maisonnette, poteau en sisal, échelle et étagères. 149 €. | 88 |
| 2 | Votre chat gagne de la hauteur, vous ne perdez pas un centimètre au sol. | 72 |
| 3 | Satisfait ou remboursé pendant 30 jours. Le retour est gratuit, sans condition de montant. | 90 |
| 4 | Livraison offerte en France métropolitaine. À visser au mur : prévoyez un perçage. | 82 |

## Groupe 3 : Étagère murale chat

| Réglage | Valeur |
|---|---|
| Nom du groupe | `Étagère murale chat` |
| CPC max. du groupe | **0,55 €** |
| Plafond de rentabilité | 0,57 € (ensembles muraux, les fiches qui portent plateforme, perchoir et escalier) |
| Marché | haut de page 0,06 à 0,67 € ; 390 recherches par mois sur `etagere murale chat` (Ubersuggest) |
| URL finale | `https://chateliers.com/collections/arbres-muraux` |
| Chemins affichés | `etagere-murale` / `chat` |

Mots-clés, à coller tels quels (les crochets donnent la correspondance exacte) :

```
[etagere murale chat]
[meuble mural chat]
[escalier mural chat]
[plateforme murale chat]
```

| # | Titre | Car. | Axe | Épinglé |
|---|---|---|---|---|
| 1 | Étagère murale pour chat | 24 | identification | position 1 |
| 2 | Étagères murales pour chat | 26 | identification | position 1 |
| 3 | Meuble mural pour chat | 22 | identification | position 1 |
| 4 | Rien au sol, tout au mur | 24 | levée d'objection |  |
| 5 | Livraison offerte | 17 | preuve |  |
| 6 | Satisfait ou remboursé 30 j | 27 | preuve |  |
| 7 | Retour gratuit sous 30 jours | 28 | preuve |  |
| 8 | Escalier, perchoir, plateforme | 30 | identification |  |
| 9 | Plateforme murale de 84 cm | 26 | preuve |  |
| 10 | Bois et sisal | 13 | preuve |  |
| 11 | Voir la collection murale | 25 | appel à l'action |  |
| 12 | Chateliers, meubles pour chat | 29 | identification |  |

| # | Description | Car. |
|---|---|---|
| 1 | Étagères, escalier et perchoirs à fixer au mur, en bois et sisal. Livraison offerte. | 84 |
| 2 | Votre chat gagne de la hauteur, vous ne perdez pas un centimètre au sol. | 72 |
| 3 | Satisfait ou remboursé pendant 30 jours. Le retour est gratuit, sans condition de montant. | 90 |
| 4 | À visser au mur : prévoyez un perçage. Rien n'est posé au sol, tout passe par le mur. | 85 |

## Groupe 4 : Arbre à chat

| Réglage | Valeur |
|---|---|
| Nom du groupe | `Arbre à chat` |
| Marché | `arbre a chat` 10 k à 100 k recherches, haut de page 0,08 à 0,46 € ; `arbre a chat design` 1 k à 10 k, 0,14 à 0,74 € ; `grand arbre a chat` 100 à 1 k, 0,12 à 0,95 € |
| URL finale | `https://chateliers.com/collections/arbres-a-chat` |
| Chemins affichés | `arbres-a-chat` / `collection` |

Mots-clés :

```
[arbre a chat]
[arbre a chat design]
[grand arbre a chat]
```

| # | Titre | Car. | Axe | Épinglé |
|---|---|---|---|---|
| 1 | Arbre à chat | 12 | identification | position 1 |
| 2 | Arbre à chat design | 19 | identification | position 1 |
| 3 | Grand arbre à chat | 18 | identification | position 1 |
| 4 | Construits comme des meubles | 28 | levée d'objection |  |
| 5 | Arbres à chat de 99 à 240 € | 27 | preuve |  |
| 6 | Sisal naturel et bouclette | 26 | preuve |  |
| 7 | Jusqu'à 256 cm de hauteur | 25 | preuve |  |
| 8 | Les cotes sur chaque fiche | 26 | levée d'objection |  |
| 9 | Livraison offerte | 17 | preuve |  |
| 10 | Satisfait ou remboursé 30 j | 27 | preuve |  |
| 11 | Retour gratuit sous 30 jours | 28 | preuve |  |
| 12 | Voir les arbres à chat | 22 | appel à l'action |  |
| 13 | Chateliers, meubles pour chat | 29 | identification |  |

| # | Description | Car. |
|---|---|---|
| 1 | Des arbres à chat construits comme des meubles, sisal naturel et bouclette. De 99 à 240 €. | 90 |
| 2 | Chaque fiche publie les cotes données par le fournisseur. Livraison offerte en France. | 86 |
| 3 | Satisfait ou remboursé pendant 30 jours. Le retour est gratuit, sans condition de montant. | 90 |
| 4 | Du petit arbre compact au sol-plafond de 256 cm. Structure bois ou panneau selon modèle. | 88 |

## Groupe 5 : Arbre à chat bois

| Réglage | Valeur |
|---|---|
| Nom du groupe | `Arbre à chat bois` |
| Marché | `arbre a chat bois` 1 k à 10 k recherches, haut de page 0,10 à 0,53 € |
| URL finale | `https://chateliers.com/products/le-massif` |
| Chemins affichés | `arbre-a-chat` / `bois` |

Mots-clés :

```
[arbre a chat bois]
```

| # | Titre | Car. | Axe | Épinglé |
|---|---|---|---|---|
| 1 | Arbre à chat en bois | 20 | identification | position 1 |
| 2 | Arbre à chat structure bois | 27 | identification | position 1 |
| 3 | Le Massif, arbre à chat bois | 28 | identification | position 1 |
| 4 | Hauteur réglable 144 à 180 cm | 29 | preuve |  |
| 5 | Poteaux en sisal naturel | 24 | preuve |  |
| 6 | Le sisal se remplace à l'unité | 30 | levée d'objection |  |
| 7 | Le Massif à 229 € | 17 | preuve |  |
| 8 | Niche fermée et perchoirs | 25 | identification |  |
| 9 | Assez sobre pour le salon | 25 | levée d'objection |  |
| 10 | Livraison offerte | 17 | preuve |  |
| 11 | Satisfait ou remboursé 30 j | 27 | preuve |  |
| 12 | Retour gratuit sous 30 jours | 28 | preuve |  |
| 13 | Voir Le Massif | 14 | appel à l'action |  |
| 14 | Chateliers, meubles pour chat | 29 | identification |  |

| # | Description | Car. |
|---|---|---|
| 1 | Le Massif : structure bois, poteaux en sisal naturel, niche fermée et perchoirs. 229 €. | 87 |
| 2 | Hauteur réglable de 144 à 180 cm. À 180 cm, la sangle de fixation est fournie. | 78 |
| 3 | Satisfait ou remboursé pendant 30 jours. Le retour est gratuit, sans condition de montant. | 90 |
| 4 | Le sisal se remplace à l'unité, l'arbre reste. Livraison offerte en France métropolitaine. | 90 |

## Liens annexes et accroches, niveau campagne

Le fichier d'import ne les porte pas (aucun modèle de la régie). À saisir dans Composants.

| Lien annexe | Ligne 1 | Ligne 2 | URL |
|---|---|---|---|
| Arbres à chat | Du compact au sol-plafond | De 99 à 240 € | `https://chateliers.com/collections/arbres-a-chat` |
| Arbres muraux | Parcours, hamac et perchoirs | Rien au sol, tout au mur | `https://chateliers.com/collections/arbres-muraux` |
| Griffoirs | Griffoirs en sisal | Muraux ou sur pied | `https://chateliers.com/collections/griffoirs` |
| Livraison et retours | Livraison offerte en France | Retour gratuit sous 30 jours | `https://chateliers.com/pages/livraison` |
| Pièces de rechange | Poteaux en sisal de rechange | Le sisal se remplace, l'arbre reste | `https://chateliers.com/collections/pieces-de-rechange` |

Accroches : `Livraison offerte` · `Retour gratuit 30 jours` · `Satisfait ou remboursé` · `Sisal naturel` · `Pièces de rechange` · `Cotes publiées`.

Nom de l'entreprise : `Chateliers`. Logo : celui de la boutique, à charger par Raji.

## Mots-clés à exclure, niveau campagne

Les 70 termes de la spec § 4, plus quatre : `cadeau` (les deux seuls clics Shopping du 04/10 venaient de « cadeau pour chat »), `"sans percer"`, `"sans trou"` et `ventouse` (nos parcours se vissent au mur, voir [[SEO — Carte mots-clés]]). À coller tels quels, un terme par ligne :

```
fabriquer
fabrication
construire
construction
"fait maison"
"soi meme"
tuto
tutoriel
diy
patron
palette
bricolage
macrame
gratuit
gratuitement
occasion
leboncoin
vinted
"seconde main"
reconditionne
chien
chiens
lapin
rongeur
hamster
furet
oiseau
perroquet
notice
"mode d emploi"
"c est quoi"
pourquoi
coloriage
"mot fleche"
gifi
action
lidl
aldi
b&m
bm
noz
stokomani
centrakor
"foir fouille"
amazon
aliexpress
temu
cdiscount
wish
shein
carton
exterieur
xxl
geant
"sur mesure"
litiere
radiateur
velux
voiture
noel
sapin
sticker
"pas cher"
"pas chere"
destockage
discount
belgique
suisse
canada
quebec
cadeau
"sans percer"
"sans trou"
ventouse
```

## Voie rapide : import d'une feuille de calcul

Le fichier `import-google-ads-search-muraux.csv` (même dossier) porte toute la campagne : 1 campagne **en veille**, 3 groupes, 10 mots-clés en exact, 74 exclusions au niveau campagne, 3 annonces. Colonnes reprises des modèles officiels de la régie, relevés le 04/10/2026.

1. Google Ads, Outils, Actions groupées, Importations, bouton « + ».
2. Source : « Importer un fichier », choisir le CSV.
3. **Aperçu** d'abord : il n'applique rien et liste les erreurs. L'agent lit le résultat.
4. **Appliquer** si l'aperçu est propre.
5. Deux réglages que le fichier ne porte pas, à contrôler dans les paramètres de la campagne : zones en **Présence**, et AI Max désactivé.

Si l'aperçu refuse le fichier, la saisie à la main ci-dessous reste valable.

**Second fichier, 04/10 :** `import-google-ads-search-arbres.csv` (9 lignes) passe la campagne à 10 € par jour et en « Maximiser les clics », et ajoute les groupes 4 et 5 avec leurs mots-clés et leurs annonces. Après l'import, trois gestes à la main : la **limite de CPC max. à 0,75 €** (paramètres, Enchères), l'option **Présence**, et les liens annexes et accroches.

## Ordre de saisie à la main

1. Campagnes, nouvelle campagne, objectif Ventes, type Réseau de Recherche. Refuser Performance Max si la régie le propose.
2. Réglages du tableau ci-dessus. Vérifier deux fois les réseaux : partenaires et Display décochés.
3. Groupe 1 : nom, mots-clés collés, annonce (12 titres, 4 descriptions, URL finale, chemins). Épingler les titres 1, 2 et 3 en position 1, rien d'autre.
4. Ajouter les groupes 2 et 3 de la même façon.
5. CPC max. de chaque groupe : 0,65 € · 0,60 € · 0,55 €.
6. Mots-clés à exclure : coller le bloc au niveau campagne.
7. Publier, puis mettre en veille aussitôt. L'agent relit, Raji active.

## Écarts avec la formation

Leçon relue le 04/10 : `raw/transcripts/2026-08-14-la-meute-13-13-google-ads-09-9-campagne-search-acquisition`. Le premier jet de la campagne avait été monté sur la spec du vault, sans relire la leçon.

| Point | La formation | Cette campagne | État |
|---|---|---|---|
| Collections | commencer par celles à plus gros volume (01:06) | murale d'abord, Arbres à chat ajoutée le 04/10 | corrigé |
| Mots-clés | fort volume, intention d'achat (15:29) | `arbre a chat`, `design`, `bois`, `grand` ajoutés ; quelques muraux à faible volume gardés | corrigé |
| Enchères | Maximiser les clics (05:48) | Maximiser les clics, plafonné à 0,75 € | corrigé |
| Liens annexes, accroches, nom, logo | à remplir au maximum (18:16) | préparés ci-dessus, à saisir | à faire |
| Budget | une cinquantaine de clics par jour (19:51) | 10 € par jour, environ 17 clics | écart assumé : enveloppe de 400 € HT |
| Correspondance | crochets et guillemets | exact seul | écart assumé : l'expression vient après lecture des termes |
| Texte des annonces | preuve sociale, rareté, « stock limité », « n° 1 » | aucun de ces ressorts | écart voulu : gate HALAL, la boutique n'a ni avis propres ni rareté réelle |
| Zones | France, Belgique, Suisse | France seule | écart voulu : seul pays livré |

## Source de chaque affirmation

Toute affirmation d'une annonce figure sur la page d'arrivée ou dans une politique servie. Relevés du 04/10/2026.

| Affirmation | Source |
|---|---|
| Livraison offerte | politique de livraison servie : « offerte en France métropolitaine, quel que soit le montant de la commande » |
| Satisfait ou remboursé 30 jours, retour gratuit | politique de retour servie : délai étendu à 30 jours, frais de retour pris en charge, sans condition de montant |
| Parcours, étagères, hamac, perchoirs ; bois et sisal | description de la collection `arbres-muraux` |
| Parcours mural dès 119 € | prix servi de `parcours-mural-3-elements` : 119,00 € |
| Le parcours 5 éléments à 149 € | prix servi de `parcours-mural-5-elements` : 149,00 € |
| Pin massif ; maisonnette, échelle, poteau en sisal, étagères ; un seul colis | titre et description de la fiche `parcours-mural-5-elements` (matière annoncée par le fabricant, dit tel quel sur la page) |
| Plateforme de 84 cm ; escalier, perchoir | description des deux ensembles muraux 5 pièces |
| Arbres à chat de 99 à 240 € ; jusqu'à 256 cm | prix et titres servis des 10 fiches de la collection `arbres-a-chat` (99,00 € à 240,00 €, sol-plafond 256 cm) |
| Construits comme des meubles ; sisal naturel et bouclette ; structure bois ou panneau ; cotes publiées | description de la collection `arbres-a-chat` |
| Le Massif : structure bois, sisal naturel, niche fermée, perchoirs, 144 à 180 cm, sangle fournie, sisal remplaçable, 229 € | fiche `le-massif` (matière et cotes annoncées par le fabricant, dit tel quel sur la page) |
| À visser au mur, perçage à prévoir | fiches murales (visserie et chevilles) ; aucune fixation sans perçage au catalogue mural |

Ce que les annonces ne disent pas, et pourquoi :

- **Aucun délai de livraison.** Le délai servi est de 4 à 20 jours ouvrés. La méthode ne cite un délai que s'il est court et constaté.
- **Aucun avis, aucune note, aucun nombre de clients.** La boutique a une commande réelle.
- **Aucune promotion.** La remise de commande tourne chaque jour : une annonce fixe la contredirait.
- **Les prix cités se figent.** Si le prix d'une fiche change, les titres « dès 119 € » et « à 149 € » et la description 1 du groupe 2 se corrigent le même jour.

## Écarts connus à la définition de fini

| Écart | Motif | Quand on le ferme |
|---|---|---|
| Une seule annonce responsive par groupe (la méthode en demande deux, URL distinctes) | 5 € par jour, environ 8 clics : deux annonces par groupe se partageraient trop peu de données. La seconde URL naturelle est celle des ensembles muraux, dont la page a un défaut de prix (ci-dessous) | après correction du défaut, et dès qu'un groupe dépasse 100 clics |
| Pas de SHIP GATE 5/5 | dérogation de Raji du 29/09 (spec § 9) | inchangé |
| Efficacité des annonces non relevée | elle ne se lit qu'après création | à la relecture par l'agent |

> [!success] Défaut de prix corrigé le 04/10/2026
> Les deux ensembles muraux affichaient **149,00 €** dans « Votre formule » pour **153,00 €** encaissés : le métachamp `fiche.paliers`, écrit le 27/09, n'avait pas suivi la hausse du 01/10, et `ecrire_paliers.py` ne couvre pas ces deux fiches. Corrigé par `build-theme/aligner_paliers_mural5.py --appliquer`, qui lit le prix sur la variante. Page servie relue : 153,00 € sur les deux fiches. Après toute passe de prix, relancer ce script en plus de `ecrire_paliers.py`.
