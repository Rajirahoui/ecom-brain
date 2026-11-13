---
niche: doudou-peluche
store: calinuage.com
type: audit
date: 2026-11-07
source: Merchant Center 5897640354 (CDP, authuser=2), storefront calinuage.com
---

# GMC Calinuage : un seul motif de refus, au niveau du compte, et l'appel est verrouillé

## 0. Les trois lignes

- **Un problème de compte, pas 37 problèmes de fiches.** « Déclarations trompeuses ou déceptives » (Misrepresentation) empêche l'affichage de **tous les produits en France**. Détecté par vérification automatisée, pas par un signalement.
- **L'appel est bloqué en amont** : « Vous devez valider votre identité avant de demander un examen ». Tant que la validation d'identité n'est pas faite, le bouton de contestation ne sert à rien.
- **Les chiffres de la carte Shopify sont périmés et ne couvrent qu'une surface.** Relevé GMC du 7 nov. 19:28 ci-dessous.

## 1. L'état réel, par surface

Deux surfaces, deux verdicts. La carte Shopify (143 / 89 approuvés / 37 non approuvés / 17 en examen) lit la surface gratuite, avec un retard.

| Surface | Approuvés | Limités | Non approuvés | En examen |
|---|---|---|---|---|
| Fiches gratuites (`marketingMethod=1`), 7 nov. 19:28 | 88 | 15 | 40 | 0 |
| Toutes méthodes / annonces (`marketingMethod=16`) | **0** | 0 | **143 (100 %)** | 0 |

Sur la surface gratuite, cinq motifs se partagent les 55 produits sortis :

| Motif | Produits | Nature |
|---|---|---|
| Déclarations trompeuses ou déceptives | 39 | refus, pays France |
| Examen initial en attente | 15 + 1 | attente, se résorbe seule |
| Image non traitée | 1 | retraitement automatique sous 3 j |
| Mesure de prix unitaire manquante | 2 | avertissement, passe en « Limité » |

Le compte porte en plus un second avertissement : **aucun compte Google Ads associé**.

## 2. Ce que Google dit exactement

> « D'après les informations disponibles sur votre établissement, nous avons des raisons de croire que les clients sont trompés sur Google. »
> « Google a détecté ce problème grâce à des vérifications automatisées. »

Et sa propre liste de remédiation, dans l'ordre où elle est affichée :

1. être transparent sur l'identité de l'entreprise, le modèle économique, les règles, et la façon dont les clients peuvent interagir ;
2. afficher les avis, mettre en avant badges ou sceaux ;
3. design professionnel + certificat SSL ;
4. renseigner les paramètres « Informations sur l'entreprise » du compte Merchant Center ;
5. suivre les consignes SEO, améliorer l'éligibilité aux avis sur le marchand, **faire correspondre les données produit Merchant Center et la boutique**.

## 3. Ce qui est vérifié côté store, point par point

Google ne nomme pas le signal qui a déclenché. Ce qui suit est le relevé de l'état réel face à sa liste, pas une cause prouvée.

**Conforme, rien à corriger.**

- Mentions légales complètes : raison sociale, EI, SIREN, SIRET, code APE, RNE, TVA 293 B, adresse, hébergeur, directeur de publication, DPO.
- Page contact et pied de page : téléphone `+33 7 81 23 36 28`, e-mail, horaires, adresse, SIREN.
- Rétractation 14 j, retour gratuit, exception L221-28 sur le personnalisé, remboursement sous 14 j.
- Expédition : 4 à 20 jours ouvrés **décomposés** (préparation 1-3, acheminement 3-17), et la préparation à la commande chez un fournisseur partenaire est dite avant l'achat.
- HTTPS, JSON-LD `Product` complet avec `offers`, prix, devise, `InStock`, `NewCondition`, fil d'Ariane, prix du site = prix du flux.
- Boutique « Validée » et « Revendiquée » dans Merchant Center.

**Écarts face à la liste de Google.**

| Écart | Détail | Correspond au point |
|---|---|---|
| Téléphone absent de Merchant Center | « Coordonnées du service client » ne porte que `contact@calinuage.com`. Le numéro existe pourtant sur le site et au pied de page. Site et compte ne disent pas la même chose. | 4 et 5 |
| Zéro avis sur tout le site | « Les premiers avis apparaîtront ici après les premières livraisons. » Honnête, et obligatoire côté gate HALAL. Mais c'est le signal n°2 de Google, et une boutique neuve à 0 avis est le profil exact que la détection automatique sort. | 2 |
| Aucune page « À propos » | 11 pages en sitemap, aucune ne présente qui édite, depuis quand, pourquoi. L'identité n'existe que dans les mentions légales. | 1 |
| Le SKU du fournisseur fuite dans le JSON-LD | `"sku": "14:29;152:201336174#30cm"` : chaîne de variante AliExpress, servie dans le schéma Product de chaque fiche. | 1 |
| Aucun compte Google Ads associé | Avertissement propre, listé à côté du refus. | — |

## 4. L'ordre des corrections, et l'état le 7 nov. au soir

| # | Correction | État | Par qui |
|---|---|---|---|
| 1 | Valider l'identité dans Merchant Center | **à faire** : le bouton « Je ne suis pas d'accord » reste verrouillé derrière | Raji (ses papiers, son engagement) |
| 2 | Infos sur l'entreprise : URL contact, téléphone, pays, TikTok | fait, enregistré par Raji, relu sur le compte : `https://calinuage.com/pages/contact`, `+33781233628`, TikTok `@calinuage` | Raji |
| 3 | Page `/pages/a-propos` (identité, modèle, engagements, contact) + lien « À propos » en tête de la colonne Informations des deux menus de pied de page et du plan du site | fait, relu en ligne : titre, 5 sections, lien au pied, canonique propre | Claude |
| 4 | `sku` du JSON-LD = id de variante, plus la chaîne AliExpress | fait sur le thème live `Calinuage v3 · pages variantes` (210815746379), relu en ligne : `58921936290123`. Le champ SKU des variantes dans Shopify garde la chaîne fournisseur : il sert au routage DSERS, on n'y touche pas | Claude |
| 5 | Associer un compte Google Ads | **aucun compte Google Ads n'existe pour Calinuage** (132-037-2327 est Chateliers). En créer un est une décision de Raji, et ce n'est pas ce qui bloque l'examen | Raji |
| 6 | Les 16 « examen initial », l'image et les 2 prix unitaires | se résorbent seuls, ne pèsent rien tant que le compte est bloqué | personne |
| 6 bis | Avis sur les fiches (point 2 de Google) : avis **fournisseur** importés tels quels, origine dite sur la pastille et sous les cartes | fait le 13/11 : 75 fiches ACTIVE sur 22 annonces notées, 108 avis choisis à la main, relevé et sélection datés dans `build-theme/avis/`, relu en ligne à 390 px. Sans note chez le fournisseur (16 oies personnalisées, 5 couvertures doudou, trio) : l'encart « premiers avis » reste. Le même jour, sur demande de Raji : bloc remonté juste sous le produit, étoiles sur toutes les cartes produit, l'encart des guides et l'accueil (4,8/5 sur 3 349 notes, une fois par annonce), 63 photos d'acheteurs revues à l'œil (`build-theme/avis/photos/retenues.json`) | Claude |
| 7 | Demander l'examen | **après le 1**, pas avant : un examen refusé rallonge le délai suivant | Raji |

Les avis ne se fabriquent pas (`00_CERVEAU_MERE/04_Conformité HALAL`). Ils arrivent par les premières livraisons, ou par Google Customer Reviews branché sur les vraies commandes.

Au passage : 13 fiches AliExpress brutes (titres anglais, Totoro, Moana, Buzz Lightyear, Blackpink, Pochita, Barbapapa, du personnage sous licence) dorment en `ARCHIVED`, hors canal, hors flux. Pas la cause du refus. À supprimer un jour : c'est de la contrefaçon dans le catalogue.

## 5. Ce que ce relevé ne dit pas

Google ne nomme pas le signal déclencheur et ne le nommera pas. Les cinq corrections ci-dessus alignent le compte sur sa propre liste ; elles ne garantissent pas la levée. Si l'examen échoue après, le motif restera le même et le chemin suivant sera l'assistance Merchant Center, pas une sixième correction devinée.
