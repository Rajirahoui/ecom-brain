---
type: blueprint
title: Méga-menu et arborescence — Arbre à chat
niche: arbre-a-chat
updated: 2026-09-03
tags: [ecom, blueprint, navigation, seo, arbre-a-chat]
---

# 🧭 Méga-menu et arborescence

> Dérivé direct du § 6 SEO du [[BRIEF NICHE]] — architecture testée à la cannibalisation par
> recouvrement de SERP le 2026-08-24. Toute modification de ce menu se répercute au § 6, pas l'inverse.

## La règle qui dimensionne ce menu

**Aucune entrée de menu vers une collection de moins de 3 produits.** Une entrée *guide* échappe à
la règle : c'est du contenu, elle n'a besoin d'aucun produit.

Pourquoi elle existe : catium.fr porte **25 entrées** de menu réparties en 6 axes — mais il a
**148 produits**. Le catalogue de lancement fait **1 à 15 articles** (décision de Raji du 24/08).
Reproduire son menu ici produirait des collections à un seul produit : pages creuses, signal SEO
négatif, et une promesse de choix que la boutique ne tient pas.

---

## Méga-menu livré le 2026-08-31 — option B, cinq entrées et trois panneaux

Arbitré par Raji sur maquette : arborescence **B**, ligne de pied « Compléter » côté desktop (variante
B1), bloc « Compléter » replié par famille côté mobile (variante B2).

**La barre** : `Arbres à chat` · `Arbres muraux` · `Griffoirs` · `Conseils` · `Notre histoire`.
Les trois premières déroulent un panneau, les deux dernières sont des liens.
`Contact` quitte la barre : il reste au pied de page et dans le menu Aide de l'admin.

### Les trois panneaux

| Entrée | Collection | Tête visée | Volume | En ligne au 31/08 |
|---|---|---|---|---|
| Arbres à chat | `/collections/arbres-a-chat` | `arbre a chat` | **90 500** | **6** |
| Arbres muraux | `/collections/arbres-muraux` | `arbre a chat mural` | 4 400 | **2** |
| Griffoirs | `/collections/griffoirs` | `griffoir chat` | **14 800** | **3**, tous muraux |

Un panneau contient trois colonnes : la collection triée par prix décroissant sur deux colonnes,
puis la carte « celui que je recommande ». Aucun titre, aucun prix, aucun compteur n'est écrit en
dur : tout se lit du catalogue par `snippets/ch-mega-panneau.liquid`. C'est ce qui a tué le
« Voir les 3 arbres » affiché alors que six étaient en ligne.

### Le seuil de 4 — un panneau a deux formes, pas une

Mesuré en headless le 31/08 à 1440 px : avec deux produits, la première colonne du panneau ne
remplissait que **78 px sur 200**, soit 39 %, et la carte « celui que je recommande » répétait un
produit déjà listé, un sur deux. Un gabarit dessiné pour six ne tient pas avec deux.

| Produits visibles | Forme du panneau |
|---|---|
| **1 à 4** | une **grille de cartes** : photo, titre, prix, une ligne. Pas de carte reco séparée, la fiche recommandée porte un liseré et un ruban. Largeur bornée à 380 px par carte, la densité reste la même de 1 à 4 |
| **5 et plus** | la **liste sur deux colonnes** plus la carte « celui que je recommande », comme aujourd'hui pour les arbres |

Le seuil est dans `snippets/ch-mega-panneau.liquid`, il se lit du catalogue. Le jour où les muraux
passent à cinq références, le panneau repasse en liste **tout seul**, sans reprise de code.

> [!note] Pourquoi les vignettes du menu sont en `loading="eager"`
> Un panneau de méga-menu est `display: none` au chargement. Une image `lazy` dans un conteneur
> masqué ne se télécharge qu'au premier survol : les cartes s'affichaient vides une fraction de
> seconde. Les 5 vignettes pèsent 112 Ko en WebP à `width: 400`, c'est le prix accepté.

### La ligne « Compléter », desktop (B1)

Au pied des trois panneaux, une ligne identique : les accessoires avec leur prix, puis
« Pièces de rechange » avec son **état réel**, puis un lien vers la collection accessoires.
Avant, ce bloc annonçait « Poteau sisal 14,90 € » et « Housse de plateforme 14,90 € » alors que la
housse n'existe pas au catalogue et que le poteau est en brouillon. Le libellé affiché est
maintenant celui de la page pièces, « en sourcing », et il redevient un compteur dès qu'une pièce
passe en ligne.

### Le bloc « Compléter », mobile (B2)

Le tiroir est un accordéon à trois familles, une seule ouverte à la fois
(`snippets/ch-drawer-famille.liquid`). Le bloc Compléter vit **dans** chaque famille, replié avec
elle : le complément se décide pendant qu'on regarde un arbre, pas dans une visite séparée.

### Accessoires

La collection existait depuis le 30/08 avec son gabarit et sa description, et **aucune page n'y
menait**. Elle entre à trois endroits : la ligne Compléter des panneaux, le bloc Compléter mobile,
et la rangée de pastilles des pages collection (`sections/ch-collection-generique.liquid`).

### La règle des 3 produits, amendée

Elle vaut pour une collection **créée pour le SEO**, pas pour une famille qui existe déjà et que le
menu rendait invisible. `arbres-muraux` entre au menu avec 2 produits parce que 5 produits muraux
sont en ligne au total, répartis entre `arbres-muraux` et `griffoirs`, et parce que la requête pèse
4 400 par mois.

> [!warning] Réassurance passée de 4 à 3 lignes
> « Pièces d'usure vendues à l'unité* » a été retirée du bandeau des panneaux : zéro pièce n'est
> achetable, c'est une promesse sans produit derrière. Elle revient telle quelle le jour où le
> poteau sisal passe en ligne.

---

## Ce qui n'entre PAS au menu, et pourquoi

| Écarté | Volume | Motif |
|---|---|---|
| **Arbre à chat bois** | 6 600 | **58 % de recouvrement de SERP avec la tête** — même intention, l'accueil la couvre nativement. Une collection dédiée diviserait l'autorité sur la requête qui porte tout le trafic. Le bois reste un argument de fiche produit, pas une collection |
| **Arbre à chat design** | 4 400 | Intention **Informational** dans la graphie sans accents — ne convertit pas. Peut devenir un guide plus tard, jamais une collection |
| **Arbre à chat XXL** | 2 400 | Le XXL du marché pèse **77 kg** (petrebels), le nôtre 15-20 kg. Revendiquer le mot serait une description fausse |
| **Contact** | — | Sorti de la barre le 31/08. Cinq entrées suffisent à couvrir le catalogue ; le contact se trouve au pied de page, dans le menu Aide et sur la page dédiée |

---

## Chemin de croissance — ce qui débloque chaque nouvelle entrée

| Entrée à ajouter | Condition de déblocage | Volume estimé |
|---|---|---|
| Grand arbre à chat | ≥ 3 produits ≥ 150 cm | ~1 000+ |
| Griffoir en carton | ≥ 3 références carton | 1 300 · SD 15 |
| Arbre à chat extérieur | ≥ 3 références traitées extérieur | ~590+ |
| Arbre à chat avec litière | ≥ 3 références meuble-litière | ~590+ |
| Petit arbre à chat | ≥ 3 produits < 80 cm | ~480+ |

> [!warning] Les volumes de cette table sont sous-estimés
> Ils viennent de la grappe relevée en graphie **accentuée**. Ubersuggest sépare les graphies :
> `arbre a chat` rend 90 500 quand `arbre à chat` rend 18 100 — un facteur 2 à 5.
> **Re-relever sans accents avant d'ouvrir chaque collection**, sinon on ouvre ou on refuse une
> collection sur un chiffre faux.

---

## Notes d'implémentation Shopify

- Le méga-menu se construit en **navigation imbriquée** (`Menus` → un menu par panneau, imbriqué
  sous l'entrée parente). Les thèmes Shopify récents rendent un méga-menu à partir d'un menu à
  deux niveaux, sans code.
- **Le mot-clé principal ne devient jamais une collection séparée de l'accueil** : `/collections/arbre-a-chat`
  et la page d'accueil visent la même requête. Choisir **une seule** des deux comme page canonique
  sur `arbre a chat` — recommandation : l'**accueil**, et la collection porte alors un titre distinct
  (ex. « Toute la collection ») avec `rel=canonical` vers l'accueil, ou l'accueil liste directement
  les produits. À trancher à l'étape 4 (blueprint) avec le cerveau TECHNIQUE.
- Les trois guides du panneau CONSEILS sont des **articles de blog**, pas des pages : ils doivent
  pouvoir être datés, mis à jour et maillés vers les collections.

---

## Plan cible pour la maquette, chiffré sans accents : relevé du 2026-09-03

Demandé par Raji ce jour : le plan du méga-menu avec les volumes par collection et sous-collection, et les clés par produit. Source : `SEO — Carte mots-clés` § 9 (Ubersuggest FR locId 2250, sans accents, 2026-09-03). **Rien ne se touche sur le thème live : tout ce qui suit se joue sur la maquette.** Une « grappe » additionne la requête tête et ses variantes proches, elle sert à comparer des sous-entrées entre elles, jamais à annoncer du trafic.

### La barre ne bouge pas

Cinq entrées, têtes confirmées au relevé du jour : `arbre a chat` 90 500 SD 30, `griffoir chat` 14 800 SD 26, `arbre a chat mural` 4 400 SD 21. La profondeur se gagne dans les panneaux, pas dans la barre.

### Sous-collections candidates, panneau par panneau

**Panneau Arbres à chat** (la collection elle-même porte `arbre a chat bois`, 6 600 SD 31, acté carte § 3) :

| Sous-entrée candidate | Requête tête | Volume | SD | Grappe | Produits dispo | Verdict |
|---|---|---|---|---|---|---|
| Grands chats / Maine Coon | `arbre a chat maine coon` | 5 400 | 16 | + `pour main coon` 6 600, `gros chat` 390, `grand chat` 320, `maine coon en bois` 90 : **~12 800** | Massif, 184, sol-plafond : **3** ✓ | **GO maquette** : le n°1 gagne cette requête avec une collection, charges par plateau affichées obligatoires |
| Design | `arbre a chat design` | 4 400 | 26 | + `scandinave` 590, `moderne` 720, `luxe` 210, `design luxe` 110 : **~6 000** | les 6 arbres, même catalogue, angle esthétique | **GO maquette** : contenu propre exigé, chadorearbreachat (autorité 6) tient déjà le top 10 |
| Petit / compact | `petit arbre a chat` | 1 600 | 25 | + `arbre a chat petit` 590, `mini` 140 : ~2 330 | compact, nid fermé : **2** | Bloqué règle des 3, la requête vit en fiche (posée le 03/09) |
| Sol-plafond | `arbre a chat plafond` | 720 | 20 | + `sol plafond` 260, `du sol au plafond` 90, `sol au plafond` 70 : ~1 140 | **1** | Requête de fiche, jamais de collection à 1 produit |
| Avec hamac | `arbre a chat avec hamac` | 320 | 17 | | 184 : **1** | Requête de fiche (posée le 03/09) |

**Panneau Griffoirs** :

| Sous-entrée candidate | Requête tête | Volume | SD | Grappe | Produits dispo | Verdict |
|---|---|---|---|---|---|---|
| Griffoirs muraux | `griffoir mural chat` | 720 | 18 | + `griffoir mural` 170, `pour chat` 70 : ~1 000 | souris, feuille, planches ×2 : **3-4** ✓ | **GO maquette** |
| Vertical / poteau | `poteau griffoir chat` | 480 | 18 | + `griffoir chat vertical` 110 (SD 10) : ~590 | vertical 42 cm, poteau rechange : **2** | Bloqué règle des 3 ; `griffoir chat design` 590 SD 13 reste un H2 de collection, pas une entrée |
| Carton | `griffoir chat carton` | 1 300 | 15 | | **0** | Chemin de croissance, inchangé |

**Panneau Arbres muraux** :

| Sous-entrée candidate | Requête tête | Volume | SD | Grappe | Produits dispo | Verdict |
|---|---|---|---|---|---|---|
| Parcours muraux | `parcours mural chat` | 1 300 | **12** | | parcours-3, parcours-5, mur complet : **3** ✓ | **GO maquette** : le SD le plus bas du corpus à ce volume |
| Hamacs | `hamac chat` | 5 400 | 17 | + `fenêtre` 1 900 (SD 16), `mural` 320 : **~7 600** | hamac mural, coin sieste : **1-2** | Bloqué règle des 3, MAIS la grappe est la 4e du store : condition de déblocage prioritaire côté sourcing (`hamac chat radiateur` 1 900 SD 17 serait le 2e produit naturel) |
| Étagères | `etagere murale chat` | 390 | 22 | + `etagere murale pour chat` 210, `étagère chat murale` 170 : ~770 | **1-2** | Bloqué, requête posée en description de collection le 03/09 |

### Les clés par produit, ce que chaque fiche vise

| Produit | Clé principale | Volume | SD | Posée où |
|---|---|---|---|---|
| Le Massif | `arbre a chat bois massif` | 390 | 15 | H1 depuis le 31/08 ; `180 cm` 110 et `1m80` 140 restent pour la maquette (copy en dur dans sa section) |
| Arbre 184 cm | `arbre a chat avec hamac` | 320 | 17 | chapo, 03/09 |
| Arbre 170 cm | `arbre a chat 170 cm` + `1m70` | 50 + 90 | 19 | chapo, 03/09 |
| Sol-plafond | grappe `plafond` | ~1 140 | 19-20 | chapo, 03/09 |
| Compact | `petit arbre a chat` | 1 600 | 25 | chapo, 03/09 |
| Double niche | `arbre a chat pour 2 chats` | 170 + 90 | 14-16 | chapo, 03/09 |
| Nid fermé | `arbre a chat pour chaton` | 140 | 18 | chapo, 03/09 |
| Griffoir souris | `griffoir mural chat` | 720 | 18 | H1 depuis le 31/08 |
| Griffoir feuille | `griffoir mural chat` (secondaire) | 720 | 18 | H1 |
| Griffoir vertical | `griffoir chat vertical` + `poteau griffoir chat` | 110 + 480 | 10-18 | H1 + chapo existant |
| Planches murales ×2 | grappe `griffoir mural` | ~1 000 | 18 | titre + chapo existants |
| Parcours 5 éléments | `parcours mural chat` (relais collection) | 1 300 | 12 | titre H1 existant |
| Parcours 3 éléments | `pont suspendu chat` | 110 | 15 | chapo, 03/09 |
| Hamac mural | `hamac chat fenêtre` + `hamac chat mural` | 1 900 + 320 | 16-17 | chapo, 03/09 |
| Poteau de rechange | `poteau pour arbre a chat` | 880 | 36 | H1 depuis le 31/08 ; `piece détachée` 110 SD 16 sur la collection |
| Herbe séchée | `herbe a chat sachet` | 140 | 13 | chapo, 03/09 |
| Jouet à mâcher | `jouets herbe a chat` | 260 | 13 | titre + chapo existants |

### Deux lignes du blueprint corrigées par la donnée

1. La table « Ce qui n'entre PAS au menu » classe `arbre a chat design` Informational : lecture corrigée depuis (carte § 7 ter et § 9.2), la SERP est transactionnelle et tenue par des boutiques faibles. La ligne d'époque reste, le verdict actuel est : candidate maquette, table ci-dessus.
2. Chemin de croissance, volumes re-relevés sans accents comme l'exigeait l'avertissement : `petit arbre a chat` **1 600** (annoncé ~480), `griffoir chat carton` 1 300 confirmé, `grand arbre a chat` 1 000 mais produit attendu XXL donc écarté (carte § 2), `arbre a chat avec litiere` grappe 170-210.
