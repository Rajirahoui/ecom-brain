---
type: spec
title: Couche avis et confiance, store Chateliers
niche: arbre-a-chat
etape: 4 (blueprint design) puis 6 (build)
created: 2026-09-17
tags: [ecom, avis, preuve, design, halal, gmc, arbre-a-chat]
---

# Spec : la couche avis et confiance

Remet sur le store les étoiles, les avis et les éléments de confiance que la maquette d'origine
prévoyait et que le passage Merchant Center avait laissés hors ligne. Maquette validée par Raji le
2026-09-17 : `https://claude.ai/artifact/1eJCf5qCoBCW7t2zmtGj91`, sources dans
`Niches/arbre-a-chat/maquette-avis/`.

> [!danger] Le mot qui rend l'étoile licite
> Chaque compteur porte **« fournisseur »** : « 2 895 avis fournisseur », « 361 avis fournisseur ».
> Sans ce mot, la page attribue à Chateliers les clients d'un autre vendeur, ce que le gate appelle
> un faux avis et ce que la loi française sanctionne. Le mot n'est pas un ornement de la spec, il est
> la condition de l'affichage. Un compteur sans lui ne se publie pas.

> **La règle qui tient toute la spec.** Le store n'a aucun client, donc aucun avis client. Tout ce
> qui s'affiche vient des acheteurs du même produit chez le fournisseur, est repris mot pour mot, et
> est relevé à une date. Rien n'est écrit, résumé, arrangé ni inventé. C'est la seule lecture du gate
> HALAL § 3 qui autorise une étoile sur ce store aujourd'hui.

---

## 1. Les décisions de Raji, prises le 17/09

| # | Décision | Conséquence |
|---|---|---|
| 1 | Les notes viennent du fournisseur, avec leur nombre d'avis | Chiffres relevés en direct, jamais recopiés d'un relevé ancien |
| 2 | L'origine se dit dans le libellé du compteur, partout : « N avis fournisseur » | Décision de Raji du 17/09 au soir, après qu'il a retiré la phrase d'introduction et la mention du héros. La forme la plus courte qui dise l'origine. Aucun bloc de texte ajouté |
| 3 | De vrais avis, avec les photos des acheteurs | Collecte par l'API d'avis du fournisseur, photos filtrées |
| 4 | Photos : produit seul, toute personne écartée | Tri visuel obligatoire, à l'œil, pas au nom de fichier |
| 5 | Quatre emplacements : fiche sous le titre, section avis en bas de fiche, cartes produit, bande de confiance | Voir § 3 |
| 6 | Sur le héros d'accueil, la meilleure note avec le plus d'avis | Catalogue entier : 4,9/5 sur 2 895 notes (§ 4) |
| 7 | Style : ligne d'étoiles au dessus du titre, « 4,9/5 » en gras, « N avis » souligné | Repris au pixel de `build-theme/maquette-src` |
| 8 | Signatures et dates retirées des cartes d'avis (édition de Raji dans la maquette) | Réserve écrite au § 8, non bloquante |

## 2. Ce qu'on ne fait pas, et pourquoi

- **Aucun `aggregateRating` ni `Review` dans le JSON-LD.** Google exige que les avis balisés soient
  collectés par le site lui même. Y déclarer des notes de fournisseur mettrait en jeu les 27 offres
  approuvées le 17/09. Les étoiles sont visibles par l'humain, jamais déclarées au flux.
  `snippets/ch-schema.liquid` garde son refus explicite, commenté à la ligne 10.
- **Aucune étoile sur une fiche sans note.** Six produits n'ont aucun avis chez le fournisseur : les
  deux parcours muraux et les quatre griffoirs muraux, ceux que nous composons. Leur carte affiche le
  prix, pas une ligne d'étoiles vide.
- **Aucun avis réécrit.** Un texte mal traduit se cite tel quel ou ne se cite pas. La traduction est
  celle que le fournisseur publie, et elle est signalée comme traduction.
- **Aucune moyenne inventée.** Le 4,9 du héros est une moyenne pondérée réelle, calculable, dont le
  détail est conservé au vault.

## 3. Les emplacements

Quatre choisis par Raji, plus le héros d'accueil qui vient de sa capture.

| Emplacement | Fichier | Ce qui s'affiche |
|---|---|---|
| Héros d'accueil | `sections/ch-accueil.liquid`, branches desktop et mobile | 5 étoiles or `#F0B429` 17 px, « 4,9/5 · 2 895 avis fournisseur » en `#F5EFE6` |
| Fiche produit, au dessus du titre | `sections/ch-fiche-produit.liquid` (générique) et `sections/ch-fiche.liquid` (Massif, écrit en dur), desktop et mobile | 5 étoiles terracotta `#B4532A` 15 px, « 4,9/5 » 14 px gras, « N avis fournisseur » 13,5 px souligné, ancre vers `#avis` |
| Carte produit, accueil | `snippets/ch-carte-produit.liquid` | Étoiles 15 px, « 4,9/5 » gras, « N avis fournisseur » en `#8A7860` |
| Carte produit, collections | `sections/ch-collection-generique.liquid`, branches desktop et mobile | Idem. **Correction du 17/09** : la carte de l'accueil ne sert PAS les collections, contrairement à ce que cette spec supposait. Les cinq collections portent le suffixe `ch-collection` et montent leur propre gabarit de carte |
| Section avis, bas de fiche | nouveau `snippets/ch-avis.liquid`, monté par les deux sections de fiche | Note géante, ventilation par étoile, 3 cartes d'avis avec photo, compteur « N avis écrits, chez notre fournisseur » |
| Bande de confiance | `sections/ch-accueil.liquid` et pied de page | 4 promesses vérifiables, aucune note, aucun avis |

La bande de confiance ne porte **aucun logo de moyen de paiement** tant que Shopify Payments n'est
pas actif : un logo de carte affiché sans le moyen correspondant est une preuve invérifiable au sens
du gate.

## 4. Le chiffre du héros

Relevé le 2026-09-17 par `build-theme/avis_collecte.py`, qui ne compte que les produits **en vente** :

| Produit | Note | Notes | Avis écrits |
|---|---|---|---|
| Jouet à mâcher | 4,9 | 3 766 | 683 |
| Herbe à chat | 4,9 | 1 125 | 202 |
| Arbre 184 | 4,9 | 798 | 269 |
| Arbre 170 | 4,9 | 361 | 360 |
| Sol au plafond | 4,9 | 159 | 53 |
| Nid fermé | 4,9 | 145 | 30 |
| Compact | 4,8 | 101 | 101 |
| Le Massif | 4,8 | 76 | 76 |
| Hamac mural | 4,3 | 23 | 23 |
| **Total** | **4,9** | **6 554** | |

Ne comptent pas, et c'est voulu : l'arbre double niche, en brouillon donc pas en vente ; les deux
parcours et les quatre griffoirs muraux, qui n'ont **aucune note** chez le fournisseur ; les quatre
poteaux de rechange, dont aucune référence fournisseur n'a été relevée à ce jour.

Le héros affiche **4,9/5 sur 6 554 avis fournisseur**. Moyenne pondérée par le nombre de notes.
Décision de Raji du 17/09 : le jouet compte, c'est un produit de la boutique. Il pèse toutefois 57 %
du total à lui seul, ce qui est écrit ici pour que personne ne le redécouvre plus tard.

**Alternative écartée mais tracée :** l'arbre 184 seul, 4,9 sur 798, meilleur couple note et volume
d'un produit unique. Écartée parce que le héros parle de la boutique, pas d'une référence.

## 5. La collecte

L'API d'avis du fournisseur répond sans captcha, contrairement à ses fiches produit :

```
https://feedback.aliexpress.com/pc/searchEvaluation.do
  ?productId=<id>&lang=fr_FR&country=FR&page=1&pageSize=20&filter=all&sort=complex_default
```

Elle rend, par avis : `buyerTranslationFeedback` (le texte traduit en français), `buyerFeedback`
(l'original), `buyerCountry`, `evalDate`, `buyerEval` sur 100, `images`, `anonymous`. Et par produit :
`evarageStar`, la ventilation par étoile, `totalNum`.

**Deux compteurs, à ne pas confondre.** `positiveNum + neutralNum + negativeNum` est le nombre de
**notes**, celui qui produit l'étoile et qui s'affiche. `totalNum` est le nombre d'avis **écrits**,
toujours plus bas. Sur le jouet : 3 588 notes contre 673 avis écrits.

**Les noms sont anonymisés à la source** (« Acheteur AliExpress », « 3***r ») : aucune donnée
nominative n'entre sur le site.

**Filtre photo, en deux temps.** Le script récupère toutes les photos, puis **chaque photo retenue
est regardée** avant publication. Toute personne visible, même une main ou une silhouette, écarte la
photo. Aucun tri automatique n'est admis : la règle image se vérifie à l'œil.

## 6. Le modèle de données

Trois métachamps par produit, écrits par script, lus par le thème :

| Métachamp | Type | Contenu |
|---|---|---|
| `fiche.note` | number_decimal | la note du fournisseur, une décimale |
| `fiche.avis_n` | number_integer | le nombre de **notes** |
| `fiche.avis` | json | la ventilation par étoile, et la liste des avis retenus : texte, pays, date, note, chemin de la photo |

Un produit sans note n'a aucun de ces trois métachamps, et le thème n'affiche alors ni étoile ni
section. C'est le comportement par défaut, pas un cas d'erreur.

Les photos d'avis sont téléversées dans les fichiers Shopify avec un préfixe `ch-avis-`, pour être
retrouvables et supprimables en lot.

## 7. Le cas du Massif, à trancher avant publication

Les avis du Massif chez le fournisseur disent « dommage qu'il ne soit pas en bois mais en
contreplaqué » et « ce qu'ils ne vous disent pas, c'est que les poteaux sont… ». La fiche et le héros
affichent « DU BOIS, PAS DU CARTON ». Publier ces avis mettrait la contradiction sur la page même qui
porte l'affirmation, et cette contradiction figure déjà à l'audit de cohérence du 15/09 § C.

Trois issues, aucune n'est neutre :

1. **Corriger ce que la fiche affirme** sur la matière du Massif, puis publier ses avis.
2. **Publier le Massif sans section avis**, sa note restant affichée. Incohérent : une note sans avis.
3. **Sortir le Massif de la couche avis**, note comprise, jusqu'à ce que le point 1 soit fait.

Recommandation : la 3 maintenant, la 1 quand la matière réelle du Massif sera établie auprès du
fournisseur. Décision de Raji attendue, la couche se construit sans lui en attendant.

## 8. Réserve écrite : les dates

Raji a retiré de la maquette les lignes de signature des cartes d'avis, qui portaient le pays et la
date de chaque avis, ainsi que les deux notes de source en bas de section. La phrase d'introduction
de la section conserve l'attribution au fournisseur, donc la source reste dite, une fois au lieu de
trois. Ce qui disparaît est **la date de chaque avis**, que la spec des maquettes du 02/09 exigeait
(« tant que les verbatim ne sont pas relevés **et datés** »).

La date par avis vit dans `snippets/ch-avis.liquid` à l'intérieur d'un bloc `{%- comment -%}`, avec la
ligne prête et la raison écrite à côté : la rallumer est une décommentation, pas une réécriture. Un
réglage de section aurait exigé de toucher au bloc `schema` des deux sections de fiche pour un
interrupteur que personne ne manipulera depuis l'éditeur de thème. Le métachamp garde la date de
chaque avis dans tous les cas : elle existe et se prouve, elle ne s'affiche simplement pas.

## 9. Fraîcheur et contrôles

- **Les chiffres dérivent.** Le vault portait 876 avis pour le 184 et 82 pour le Massif, relevés le
  28/08 ; le 17/09 les vrais chiffres sont 798 et 76. Un relevé de plus de trente jours ne se publie
  pas : le script de collecte écrit la date du relevé et le harnais refuse un relevé périmé.
- **`verif_avis.py`** : pour chaque fiche portant une étoile, la note affichée égale le métachamp, le
  métachamp égale ce que rend l'API du fournisseur, aucune fiche sans note n'affiche d'étoile, et
  aucune page ne sert `aggregateRating`.
- **`verif_gmc_theme.py`** : les chaînes de la couche avis entrent dans le harnais existant, et
  « avis clients » reste une chaîne interdite tant qu'aucun client n'a écrit.
- **Le flux Merchant Center se recontrôle après publication** : les 27 offres approuvées sont le bien
  le plus fragile de ce chantier.

## 10. Ce qui reste ouvert

- La décision sur le Massif (§ 7).
- L'affichage de la date par avis (§ 8), interrupteur posé, coupé.
- La page « Comment nous collectons les avis », promise par un lien de la maquette, à écrire.
- Le passage aux avis clients réels : à la première commande livrée, la section change de source et
  la phrase d'introduction doit changer avec elle. La bascule n'est pas automatique.
