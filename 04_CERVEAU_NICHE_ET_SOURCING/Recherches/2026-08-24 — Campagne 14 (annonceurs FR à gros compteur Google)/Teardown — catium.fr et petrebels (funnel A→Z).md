---
type: teardown
title: Teardown catium.fr + petrebels — funnel A→Z
cerveau: NICHE
date: 2026-08-24
tags: [teardown, funnel, arbre-a-chat, catium, petrebels]
---

# 🔍 Teardown — catium.fr et petrebels.com/fr

> Geste demandé par le DASHBOARD § Prochaine action : *« teardown de catium.fr puis de
> petrebels.com/fr, avant d'ouvrir `Niches/arbre-a-chat/` »*. Relevé au scrape (firecrawl),
> 2026-08-24. Bloc 2 de la recette de teardown (funnel A→Z) — les blocs 1 (concurrents) et 4
> (benchmark international) sont déjà couverts par `Concurrents Arbre à chat — carte mesurée`.
> Gate : on adapte des **structures**, jamais des contenus. Aucune copie de texte ni de visuel.

---

## 🚨 La découverte qui change le positionnement : « XXL » ne désigne pas le même objet

C'est le résultat le plus important de ce teardown, et il n'était visible qu'en ouvrant les fiches.

| | Notre sourcing validé (c11) | petrebels XXL |
|---|---|---|
| Poids | **15-20 kg** | **77 kg** |
| Hauteur | ~170 cm | 198-200 cm |
| Poteaux | standard | **15 à 20 cm de diamètre** |
| Prix | achat 59,39 € livré | **399 à 729 €** |
| Délai | drop Chine | **1-4 jours ouvrés** (stock EU) |

**Ce que ça veut dire.** Le mot « XXL » sur la SERP française est tenu par un objet qui pèse quatre
fois le nôtre et coûte de quatre à sept fois plus cher. Se poser en face de petrebels sur « arbre à
chat xxl » avec un 15-20 kg, c'est **promettre un objet qu'on ne livre pas** — et la description
vraie (état, matière, dimensions) est une condition du gate, pas une préférence de rédaction.
Deux conséquences, à trancher au BRIEF :
1. soit on prend la porte XXL **et** il faut un sourcing lourd (poteaux ≥ 15 cm, 40 kg+), ce qui
   change entièrement l'économie du port et sort du modèle drop ;
2. soit on prend une autre porte (design de salon, parcours mural) et **on n'emploie pas le mot XXL**
   pour un produit qui ne l'est pas.

La médiane Shopping FR à 101 € et la médiane catium à 195 € décrivent le **premier** marché
(15-25 kg). Les 399-729 € de petrebels décrivent le **second**. Les deux ne se comparent pas.

---

## 1. catium.fr — l'adversaire direct sur le créneau visé

**Modèle** : Shopify, 100 % trafic FR, 148 produits, ouvert le 31/10/2025, zéro publicité, 65 % de
trafic direct. Bande de prix relevée en page d'accueil : **125,90 € à 362,90 €** (médiane des mises
en avant ≈ 196 €). Domaine `myshopify` qui fuite dans un lien de politique — `laurejorandgroup` —
c'est une erreur de build de leur côté, pas une donnée d'identité à exploiter.

### Ce qu'on prend (structure)

**L'architecture de collections — c'est leur vrai actif et c'est un cas d'école de silo SEO.**
Six axes de navigation, chacun décliné en collections, toutes indexables :

| Axe | Collections |
|---|---|
| **Matières** | bois · bois flotté · osier |
| **Styles** | design · mural · extérieur · avec litière |
| **Tailles** | petit · grand · XXL · géant |
| **Thématiques** | Maine Coon · fleur · cactus · rigolo |
| **Couleurs** | rose · beige · blanc · noir · gris · vert · violet |
| **Accessoires** | griffoir · hamac |

C'est exactement ce que la grille appelle un arbre de silo : un nœud = une collection = une requête.
Chaque axe capte une intention distincte sans cannibaliser la page d'accueil. **À reprendre comme
méthode de construction**, en repesant chaque nœud au volume réel (règle : ≥ 1 000/mois, 500 toléré).

**Le nommage de gammes.** Chaque produit porte un nom inventé en suffixe : Néora, Beigeline,
Velarya, Sylvéria, Élégara. Effet : ça transforme un produit de catalogue en pièce de mobilier
nommée, et ça rend le produit non comparable au même modèle vendu ailleurs. C'est la manœuvre
centrale du positionnement meuble, et elle est gratuite.

**Le titre de fiche, très travaillé** : `Arbre à Chat Beige 104 cm avec Condos Spacieux et Griffoirs
en Sisal | Beigeline` — couleur + hauteur + bénéfice + matière + nom de gamme. Il sert la SERP et
la lisibilité en même temps.

**La fiche produit, ordre des blocs** : galerie (5 visuels : produit seul → mise en situation
intérieur → 3 « caractéristiques » annotées) · avis Judge.me · prix TTC · mention
« Prix TTC – Livraison offerte en France métropolitaine » · **date de livraison estimée affichée
juste au-dessus du bouton** · bouton `Ajouter au panier` avec le prix répété dessus · bandeau
image « Paiement sécurisé » · onglets `Description / Caractéristiques / Bénéfices / Livraison &
Retours` · rappel des 3 réassurances en pied de fiche.

Le **jeu de 5 visuels par produit** est directement transposable à notre recette carrousel
(produit seul, mise en situation, 3 caractéristiques annotées) et respecte le gate images : aucun
humain dans le cadre.

**Réassurance, bandeau haut** : `Livraison offerte • Expédition 48/72 h • Service client en France`.

### Ce qu'on ne prend PAS (et pourquoi)

| Pratique de catium | Statut chez nous |
|---|---|
| **`-20 %` avec « Prix régulier » barré** sur une partie du catalogue, en permanence | **Interdit** si le prix de référence n'a pas été réellement pratiqué avant. C'est la règle d'annonce de réduction FR/UE, et c'est aussi le gate. On vend au prix, sans barré fictif |
| **Bandeau « Expédition 48/72 h » alors que la fiche annonce « 5 à 10 jours ouvrés »** | Le bandeau annonce l'**expédition**, l'onglet la **livraison** — techniquement défendable, commercialement trompeur si on ne lit que le haut. Chez nous le délai s'annonce **décomposé et complet** (préparation + acheminement), au même endroit |
| Retours à **15 jours**, frais **à la charge du client** | Le droit de rétractation FR est de **14 jours minimum** — leurs 15 j sont donc conformes. On peut faire mieux et s'en servir comme argument, mais ce n'est pas une faute de leur part |

### Leur faiblesse, mesurée

Zéro publicité, zéro avis externe (Trustpilot absent), 7 à 8 avis Judge.me par produit phare,
10 mois d'existence. Ils construisent une marque proprement mais **ils n'ont ni preuve sociale de
volume, ni acquisition payante**. C'est précisément la brèche relevée par la carte c14 : personne
en France ne cumule premium + publicité + preuve sociale.

---

## 2. petrebels.com/fr — le n°1 organique sur la requête XXL

**Modèle** : WordPress/WooCommerce multi-pays (`/fr/` = sous-site traduit), 126 267 visites/mois
dont **13 % FR**, **193 annonces Google actives dont 21 % ciblées France**, Trustpilot **4,8 sur
441 avis**. Stock européen : **« Livré en 1-4 jours ouvrés »** affiché par produit.

### Ce qu'on prend

**Le contenu par race de chat** — c'est ce qui leur donne la première place sur une page traduite.
La collection XXL s'ouvre sur un paragraphe qui interpelle le propriétaire de **Maine Coon,
Ragdoll, Chat des Forêts Norvégiennes**, chacun lié vers **sa propre page de race**. Ils ne
vendent pas « un grand arbre », ils répondent à « j'ai un grand chat ». C'est un axe de silo que
catium n'a qu'en surface (une seule collection Maine Coon) et que la SERP française récompense.

**La fiche technique complète et vérifiable** : dimensions exactes (`118 × 45 × 200 cm`), **poids
(77 kg)**, diamètre des poteaux (15 et 20 cm) — le diamètre du poteau est l'argument technique du
segment grand chat, jamais mis en avant côté français.

**Le filtre par hauteur** (`Arbre à chat 180 cm (59)`) : la hauteur est le critère d'achat réel du
segment, et elle est traitée comme une facette de navigation.

### Ce qu'on ne prend pas

Même pratique de **prix barré permanent** (489 → 399, 739 → 599, 1 065 → 899). Même règle : non.

### Pourquoi on ne les affronte pas frontalement

77 kg, stock européen, livraison 1-4 jours, 441 avis, 193 annonces. Aucun de ces quatre points
n'est atteignable en drop AliExpress à l'ouverture. **Leur créneau n'est pas le nôtre** — ce qui
est une bonne nouvelle, à condition de ne pas revendiquer leur vocabulaire (cf. § XXL ci-dessus).

---

## 3. Ce que ce teardown impose au BRIEF

1. **Trancher la porte AVANT d'écrire la marque.** Trois portes mesurées par la carte c14 :
   (a) XXL premium 200-280 € — *désormais problématique* : le mot est tenu par du 77 kg ;
   (b) parcours mural — rshpets fait 29 % de son trafic en France, petrebels y vend 139-1 082 € ;
   (c) design de salon — la SERP y accepte des domaines à DA 6 et DA 12.
2. **L'axe « grand chat » (race) est libre côté français** et il est plus défendable que l'axe
   « XXL » : il parle du chat, pas des dimensions du colis. Maine Coon, Ragdoll, Norvégien.
3. **L'architecture de collections se construit en six axes** (matière, style, taille, thématique,
   couleur, accessoire), chaque nœud repesé au volume réel.
4. **Trois différenciateurs disponibles immédiatement**, parce que personne ne les cumule en France :
   publicité Google + preuve sociale construite + délai annoncé décomposé et tenu.
5. **Le sourcing doit être re-choisi en fonction de la porte** : le 59,39 € livré de la c11 sert le
   milieu de gamme, pas le segment grand chat à gros poteaux.

## 4. Reste dû avant le BRIEF

- Relevé Meta (`facebook.com/ads/library` rendait 403 le 24/08) — maupets 863, petrebels 162.
- Le **panier moyen réel** de catium (leur bande est 125-362 €, la médiane des mises en avant ≈ 196 €,
  mais la médiane de leurs meilleures ventes relevée par TrendTrack est 195 € — cohérent).
- Un sourcing « grand chat » (poteaux ≥ 15 cm) chiffré, si la porte (a) ou l'axe race est retenu —
  **bloqué ce jour : AliExpress et Alibaba renvoient un CAPTCHA depuis cette IP.**
