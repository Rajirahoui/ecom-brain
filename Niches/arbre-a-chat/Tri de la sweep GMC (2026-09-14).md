---
type: livrable
niche: "Arbre à chat"
date: 2026-09-14
cerveau: INTENTION
tags: [ecom, gmc, arbre-a-chat, conformite, audit, tri]
---

# Tri des 100 trouvailles de la sweep

> **D'où ça vient.** Une sweep en lecture seule sur 8 angles, lancée le 14/09. Elle a rendu **100 trouvailles**, mais ses agents de vérification ont **tous échoué sur la limite de session** : le drapeau « retenue » ne valait rien, aucune n'avait été contrôlée.
> **Ce que fait ce fichier.** Dédoublonner, puis vérifier chaque famille contre l'Admin API et le site live. Les 8 angles ont trouvé les mêmes choses sous des angles différents : 100 trouvailles se réduisent à **31 sujets distincts**.
> **Verdict.** 5 déjà corrigées, **14 confirmées et ouvertes**, 6 fausses ou déjà réglées, 6 à arbitrer.

## 1. Confirmées et ouvertes, par gravité

### Bloquants

| # | Le défaut | Ce qui le prouve |
|---|---|---|
| **B1** | **Un catalogue fantôme est servi en public.** `chateliers.com/collections/arbres-a-chat?view=chatelier` rend 200 et 215 Ko, avec « Le Parcours · 3 éléments · **179,00 €** » et « Le Grand Parcours · 5 éléments · **249,00 €** », plus 5 blocs « Produit en sourcing, fiche à venir ». Les vrais prix sont **119 €** et **149 €**. Le paramètre `?view=` marche sur n'importe quelle collection. | Téléchargé : `http=200`, `2x Le Grand Parcours`, `2x 179,00`, `5x Produit en sourcing` |
| **B2** | **Un filigrane de marque tierce est servi depuis ton CDN.** Trois fichiers portent le logo et le mot-marque **« Passers-cat »** incrustés en haut à gauche, plus une infographie fournisseur en anglais. Nommage AliExpress `S<hash>.webp`. | Les 3 URL rendent 200. Image téléchargée et regardée : filigrane net, arbre gris en peluche absent du catalogue |
| **B3** | **L'arbre vendu « double niche » n'a qu'une seule niche.** Le packshot du produit à 139 € montre un perchoir haut, un plateau rond, **un seul caisson fermé** et une marche basse. Le titre, la description et trois bandes en promettent deux. | Packshot téléchargé et regardé. Les alt du même produit sont d'ailleurs au singulier |
| **B4** | **Un article publié vend un produit qui rend 404.** Lien `/products/duo-canape-griffoir-planches` dans un article en ligne, produit en DRAFT. | 12 liens produit testés, 1 en 404 |
| **B5** | **« Les promotions ont une fin » alors qu'aucune n'en a.** La page Notre histoire promet « une date de fin réelle » et refuse « la promotion qui ne finit jamais ». Les 4 remises automatiques actives ont toutes `endsAt = null`. | `CH-REMISE-ARBRES`, `-GRIFFOIRS`, `-MURAUX`, `-PIECES` : début 13/09, **fin `None`** |
| **B6** | **« CE QUE JE REFUSE DE VENDRE : du panneau de particules recouvert de moquette »** sur Notre histoire, et « Du bois véritable » sur l'accueil, alors qu'un produit ACTIVE **est** en panneau de particules et le dit sur sa propre fiche. | `specs.matieres` de l'arbre 184 : « Structure en panneau de particules, revêtement peluche » |

### Majeurs

| # | Le défaut | Ce qui le prouve |
|---|---|---|
| **M1** | **Klarna affiché parmi les moyens de paiement** alors que le site promet « Paiement sécurisé, **en une fois** ». Klarna est un paiement fractionné. | Icônes servies sur l'accueil : `american_express, apple_pay, cartes_bancaires, klarna, master, paypal, shopify_pay, visa` |
| **M2** | **La collection Pièces de rechange se contredit.** Sa description dit que les pièces « entrent au catalogue avec la commande test, pas avant », et elle en vend **4**. | `productsCount = 4` |
| **M3** | **7 produits ACTIVE sur 20 n'ont aucune catégorie de taxonomie Shopify**, seul champ que lirait l'application de flux native. | Requête `category` sur les 33 produits |
| **M4** | **« Un chiffre que je n'ai pas constaté ne s'affiche pas »** et « Mesurés avant d'être publiés », alors que toutes les cotes publiées sont **annoncées par le fabricant**, ce que les fiches disent elles-mêmes. | « Cotes annoncées par le fabricant », « Le fabricant ne publie ni la hauteur totale, ni les cotes des niches, ni le poids » |
| **M5** | **23 images de fiches portent du texte gravé** en plus des 20 déjà relevées, même gabarit typographique : `02-salon`, `02-ou-le-poser`, `02-mur-habite`, `02-cinq-minutes`, `03-taille`, `04-offert`. | Relevé de la sweep, gabarit cohérent avec les 20 vérifiées à l'œil |
| **M6** | **Les poteaux vert, brun et jute montrent la même corde écrue.** Cinq fichiers de noms différents, contenu identique, tous à 132 106 octets. La fiche verte dit juste au dessus : « Le sisal vert ne se cache pas ». | Relevé de la sweep, à confirmer à l'œil |
| **M7** | **L'image héros de l'accueil montre un arbre qui n'est pas au catalogue.** Meuble en chêne, caisson rond en bouclette, plateau en porte à faux : aucun des 7 arbres ACTIVE ne correspond. | Relevé de la sweep, à confirmer à l'œil |
| **M8** | **« Pièces d'usure vendues à l'unité »** promis sur tout le site, alors que le poteau de rechange n'est compatible qu'avec un arbre sur sept. Et la fiche du Massif dit que le griffoir se remplace à l'unité, la fiche du griffoir dit le contraire. | Relevé de la sweep, à confirmer |

## 2. Déjà corrigées aujourd'hui

Vingt trouvailles sur cent portaient sur ce qui a été traité dans la journée. Elles confirment le travail, elles n'ajoutent rien.

| Sujet | Trouvailles | État |
|---|---|---|
| Le jouet annoncé OFFERT sans remise qui le donne | 3, 36, 41, 60, 76, 85 | corrigé, contrôle 14 |
| Le guide et le jouet annoncés dans le carton | 2, 48, 86 | corrigé, contrôle 13 |
| Charge et diamètre annoncés sur chaque fiche | 4, 26, 44, 77, 89 | corrigé, contrôle 13 |
| « Bois massif » sur des arbres qui n'en sont pas | 24, 27, 51, 91 | corrigé, contrôle 8 |
| Titre SEO de la collection en « bois massif » | 27, 51 | corrigé |

## 3. Fausses, ou réglées avant la sweep

| Trouvaille | Pourquoi elle tombe |
|---|---|
| « La politique de confidentialité publie l'adresse Gmail et un téléphone vide » | **Faux.** 0 occurrence de `vini542378`, téléphone présent 3 fois. Corrigé le 10/09 |
| « Quatre images sans aucun texte alternatif » | **Faux.** 0 image sans alt sur les 20 fiches ACTIVE |
| « La même photo apparaît deux fois dans la même galerie » | **Faux.** 0 doublon, et 0 fichier partagé entre deux fiches |
| « Le titre et deux meta descriptions annoncent quatorze jours de rétractation » | **Faux.** Aucune meta ne contient 14 jours. Le pied de page a été corrigé ce matin |
| « Les 33 produits sont déclarés produit personnalisé à Google » | **Contresens.** `custom_product = true` veut dire `identifier_exists: false`, c'est à dire « pas de GTIN ». C'est exactement ce que le pilote demande |
| « En stock sur 6 produits dont l'inventaire est à zéro » | **Inexact.** Ces 6 là ne sont pas suivis en stock, donc légitimement disponibles. Deux fiches sont à 1 et 2 unités avec survente : c'est un autre sujet, mineur |

## 4. À arbitrer par Raji

| Sujet | Le point |
|---|---|
| **Visages d'homme** | La sweep signale deux visages masculins nets, dont un sur le héros d'accueil, au titre du gate HALAL. **L'amendement du 29/08 les autorise** (hommes réels, visage compris). Rien à faire, sauf si tu reviens sur l'amendement |
| **Plateforme ODR** | Les CGV renvoient vers `ec.europa.eu/consumers/odr`, que la sweep dit fermée depuis juillet 2025. À vérifier avant de retirer : le renvoi est une obligation d'information |
| **Le comparatif « Où Chateliers gagne »** | Il chiffre les concurrents sans source, sur la page même qui promet qu'un chiffre sans source ne s'affiche pas |
| **Le panier « Les plus choisis »** | Un classement affiché sur une boutique qui n'a jamais vendu |
| **Le guide des 7 premiers jours** | Trois statistiques sans source |
| **Dépôt de marque** | Le pied de page dit « nom en cours de dépôt » |

## 5. Mineurs, listés sans détail

Page 404 qui annonce six références et quatre filtres au lieu de vingt et cinq · blog Actualités vide mais au sitemap · collection technique `frontpage` publique et au sitemap · « LA MAISON CHATELIER » au singulier quand la marque est CHATELIERS · bouton de formulaire en anglais · mentions légales avec une définition vide et un Client défini comme pouvant être une personne morale, ce que les CGV excluent · Notre histoire qui compte trois chats dans son titre et deux dans son texte · JSON-LD des poteaux qui n'expose que l'offre à 14,90 € pour trois variantes · contenance de l'herbe à chat qui n'existe que dans une image · heure limite de préparation annoncée pour des colis expédiés par le fournisseur.

## 6. Ce que la sweep n'a pas couvert

L'angle **parcours d'achat réel** n'a rendu aucune trouvaille : son agent est mort sur la limite de session. Personne n'a donc vérifié que les remises calculent bien ce qu'elles annoncent sur un panier réel, ni que les totaux tombent juste. L'agent de critique de complétude est mort aussi, donc **rien ne dit ce qui n'a pas été regardé**.
