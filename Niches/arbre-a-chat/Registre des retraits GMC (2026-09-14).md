---
type: livrable
niche: "Arbre à chat"
date: 2026-09-14
cerveau: INTENTION
tags: [ecom, gmc, arbre-a-chat, conformite, registre, reversible]
---

# Registre des retraits GMC du 14/09

> **À quoi ça sert.** Tout ce qui a été retiré du store pour passer Merchant Center, avec la chaîne **exacte** d'avant et celle d'après, et l'endroit précis. Demandé par Raji le 14/09 : « garde en mémoire tout ce qu'on retire pour les remettre plus facilement ».
> **Comment remettre.** `build-theme/gmc_restaurer.py`, en dry-run par défaut, avec `--parcours-seul` (6 occurrences), `--matiere` (13) ou `--retour` (2), puis `--ecrire`.
> **Une chose ne se restaure PAS par script : l'origine dans le thème.** Quatre retraits différents ont produit la même chaîne « Préparé à la commande », donc l'inverse est ambigu et un motif général abîmerait les occurrences légitimes. Le script refuse et renvoie aux sauvegardes. Pour un retour fidèle, repousser `backup-theme-2026-09-14/`, en sachant que `ch-fiche.liquid` a subi trois passes : la sauvegarde la plus ancienne ramène aussi « bois massif » et la référence AMT0279BG.
> Les suppressions de configuration (marché, zones, méthode de livraison) se recréent à la main, § 6.
> **Sauvegardes complètes** : `build-theme/backup-pages-2026-09-14/`, `backup-theme-2026-09-14/`, `backup-fiches-2026-09-14/`, `backup-bois-massif-2026-09-14/`, `backup-residus-2026-09-14/`.
> **Pourquoi c'est parti** : `Niches/arbre-a-chat/Audit GMC — 2026-09-14`.

## 1. L'origine annoncée, 33 occurrences

Motif : un seul produit sur vingt portait un entrepôt France documenté. Sur les dix neuf autres, la mention était fausse.

| Avant | Après | Où | Nb |
|---|---|---|---|
| `Expédié de France, livré en 2 à 9 jours*` | `Préparé à la commande, livré en 4 à 20 jours ouvrés` | `sections/ch-panier.liquid` | 1 |
| `Expédié de France, satisfait ou remboursé 30 jours` | `Préparé à la commande, satisfait ou remboursé 30 jours` | `sections/ch-accueil.liquid` | 2 |
| `Livraison offerte, expédié de France` | `Livraison offerte, préparé à la commande` | `ch-header.liquid`, `snippets/ch-mega-panneau.liquid` | 2 |
| `Expédié de France, à la commande` | `Préparé à la commande` | `sections/ch-fiche.liquid` | 1 |
| `Expédié de France` | `Préparé à la commande` | `ch-accueil.liquid` (4), `ch-header.liquid` (1) | 5 |
| `Préparé à la commande, puis expédié depuis la France.` | `Préparé à la commande.` | `ch-fiche.liquid` (4), `ch-fiche-produit.liquid` (2), `ch-aide.liquid` (2) | 8 |
| `Expédié depuis la France, préparé à la commande` | `Préparé à la commande` | `ch-fiche.liquid` (1), `ch-fiche-produit.liquid` (2) | 3 |
| `<h3>Expédié depuis la France, monté par vos soins</h3>` | `<h3>Préparé à la commande, monté par vos soins</h3>` | produit `parcours-mural-5-elements`, description | 1 |
| `Cet ensemble est expédié depuis la France.` | `Cet ensemble est préparé à la commande et part en un seul colis.` | même produit, description et métachamp `fiche.bandes` | 2 |
| `Expédié de France, un seul colis` | `Préparé à la commande, un seul colis` | même produit, métachamp `fiche.benefices` | 1 |
| `["Origine","expédié depuis la France"]` | `["Expédition","un seul colis, préparé à la commande"]` | même produit, métachamp `fiche.bandes` | 1 |
| `Un seul colis, expédié depuis la France, monté par vos soins.` | `Un seul colis, préparé à la commande, monté par vos soins.` | article `combien-de-m2-pour-un-chat-en-appartement` | 1 |

> [!important] Le seul retrait d'une mention qui était VRAIE
> Le **parcours mural 5 éléments** (5 occurrences ci dessus) était bien expédié de France : `Sourcing — tableau produits` donne un entrepôt France pour la référence `1005012961240617`. C'est le seul endroit du store où l'origine était sourcée. Elle est partie sur la consigne « remplacer partout » du 14/09. **Si un jour tu veux la remettre, c'est celle là et aucune autre.**

## 2. L'allégation de matière, 13 occurrences

Motif : la matière du Massif n'a jamais été relevée, et le produit de la même famille est en panneau de particules.

| Avant | Après | Où | Nb |
|---|---|---|---|
| `Le Massif · arbre à chat en bois massif` | `Le Massif · arbre à chat en bois` | titre du produit `le-massif` | 1 |
| `Le Massif, arbre à chat en bois massif` | `Le Massif, arbre à chat en bois` | `sections/ch-fiche.liquid`, H1 bureau et mobile | 2 |
| `Voir nos arbres à chat en bois massif` | `Voir nos arbres à chat en bois` | articles `arbre-a-chat-gifi`, `chat-qui-miaule-la-nuit`, `arbre-a-chat-lidl`, `arbre-a-chat-temu`, `arbre-a-chat-trixie`, `arbre-a-chat-petrebels`, `chat-et-sapin-de-noel` | 7 |
| `notre modèle en <strong>bois massif</strong>` | `notre modèle le plus lourd` | article `fabriquer-un-arbre-a-chat` | 1 |
| `arbre à chat en bois massif, dans un salon` | `arbre à chat en bois, dans un salon` | alt d'image, article `chat-court-partout-comme-un-fou` | 1 |
| `Arbre à chat en bois massif : la collection` | `Arbre à chat en bois : la collection` | **titre SEO** de la collection `arbres-a-chat` | 1 |

> [!warning] Deux occurrences de « bois massif » sont restées, exprès
> Le métachamp `fiche.bandes` de l'arbre 184 dit « la structure est en panneau de particules habillé de peluche, **pas en bois massif** » : démenti honnête, à ne jamais retirer. Et le guide `fabriquer-un-arbre-a-chat` conseille « prévoyez du bois massif ou du contreplaqué » à qui construit le sien : c'est un conseil, pas une description de produit vendu.
>
> **Pour remettre l'allégation un jour, il faut d'abord relever la matière réelle auprès du fournisseur.** Sans ce relevé, la remettre, c'est retomber sur le motif Misrepresentation.

## 3. Les références fournisseur, 5 occurrences

Motif : la marque du flux est Chateliers, la page nommait PAWZ Road. Et les identifiants mènent en une recherche au produit à 87 €.

| Avant | Après | Où |
|---|---|---|
| `Données : fiche fabricant PAWZ Road, jumeau Amazon FR B0CQXKC4FD, relevée le 28/08.` | `Données relevées sur la fiche technique du fournisseur le 28/08.` | arbre 184, métachamp `specs.matieres` |
| `Ces trois cotes viennent de la fiche fabricant PAWZ Road et de son jumeau vendu sur Amazon.` | `Ces trois cotes viennent de la fiche technique du fournisseur.` | arbre 184, métachamp `fiche.bandes` |
| `Données : fiche fournisseur AliExpress 1005008998367322, relevée le 30/08.` | `Données relevées sur la fiche technique du fournisseur le 30/08.` | arbre 170, métachamp `specs.matieres` |
| `Donnée relevée sur la fiche technique du fournisseur, réf. AMT0279BG.` | `Donnée relevée sur la fiche technique du fournisseur.` | `le-massif`, description |
| `Données : fiche technique fournisseur, réf. AMT0279BG.` | `Données : fiche technique fournisseur.` | `sections/ch-fiche.liquid`, 4 fois |

> Celles là **ne se remettent jamais**. Rien ne s'y gagne, et elles exposent le sourcing autant qu'elles contredisent la marque déclarée au flux.

## 4. La rétractation du pied de page, 2 occurrences

| Avant | Après | Où |
|---|---|---|
| `Rétractation 14 jours` | `Rétractation 30 jours` | `sections/ch-footer.liquid`, 2 fois |

Ce n'est pas un retrait mais une mise en cohérence : 14 jours est le minimum légal, et tout le reste du site annonce 30 jours. Le remettre à 14 recréerait la contradiction.

## 5. Les blocs de la page Livraison

**Avant**, sur `/pages/livraison` et `/policies/shipping-policy` :

```html
<p>Toutes les commandes sont préparées et expédiées dès que possible, et livrées <strong>sous 30 jours au plus</strong> à compter de votre paiement.</p>
<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>
<p>Délai maximum de livraison : <strong>30 jours</strong> à compter du paiement.<br>Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, avec son numéro de suivi.</p>
```

**Après** :

```html
<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>
<p>Votre commande passe par deux temps, et les deux sont comptés :</p>
<p><strong>Préparation</strong> : 1 à 3 jours ouvrés.<br><strong>Acheminement</strong> : 3 à 17 jours ouvrés.<br><strong>Total</strong> : 4 à 20 jours ouvrés à compter de votre paiement.</p>
<p>Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, avec son numéro de suivi.</p>
```

Et pour les frais :

| Avant | Après |
|---|---|
| `La livraison standard est offerte en France métropolitaine, quel que soit le montant de la commande. Une option « Express » à 10,99 € TTC figure à l'étape de paiement.` | `La livraison est offerte en France métropolitaine, quel que soit le montant de la commande. Aucune autre option de livraison n'est proposée.` |

Le bloc d'avant **ne se remet pas** : le total nu sans décomposition est le motif de blocage n° 1 du § 3 du pilote. Ce qui se remplacera, ce sont les **nombres**, dès qu'une commande réelle sera reçue.

## 6. Les suppressions de configuration, à recréer à la main

Elles ne sont pas du texte, aucun script ne les rejoue.

| Supprimé | Ce que c'était | Pour remettre |
|---|---|---|
| Marché **Francophone** | FR, BE, LU, CH, actif | Paramètres → Marchés → créer un marché avec ces quatre pays. **Et d'abord** écrire les frais réels sur la page Livraison et les cartes produit, sinon la livraison offerte redevient fantôme. |
| Zone **UE (Union Européenne)** | 26 pays, `Standard International` à 22,00 € | Paramètres → Expédition → ajouter la zone et le tarif |
| Zone **International** | 14 pays, `Standard International` à 29,00 € | idem, à 29,00 € |
| Méthode **Express** | 10,99 €, zone France, transit annoncé 1 à 2 jours | Paramètres → Expédition → zone France → ajouter un tarif. **Ne pas remettre le transit 1 à 2 jours** tant que le délai n'est pas constaté. |

## 7. Le noindex levé

`snippets/ch-schema.liquid` : les deux listes sont passées de `'livraison'` et `'shipping-policy'` à vides. À remettre seulement si les délais redevenaient incomplets.

```liquid
{%- assign incompletes = 'livraison' | split: ',' -%}
{%- assign pol_incompletes = 'shipping-policy' | split: ',' -%}
```
