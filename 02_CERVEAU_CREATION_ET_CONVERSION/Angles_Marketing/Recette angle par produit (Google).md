---
type: methode
title: "Recette — un angle par produit, canal Google"
cerveau: CREATION
updated: 2026-09-07
tags: [angle, google-ads, copy, fiche-produit, teardown, verbatims]
---

# 🎯 Recette — un angle par produit

> **Mission.** Transformer une fiche produit concurrente en angle défendable, en annonces Google et en copy de fiche.
> **Entrées** : les URL des fiches concurrentes, un corpus de verbatims clients, et le sourcing quand il existe.
> **Sorties** : une fiche d'angle par produit — angle, douleur, promesse, objection, annonces, copy. Alimente [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] et [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)]].
> **Étape du pipeline** : 3 offre et 5 copy. Gate HALAL sur chaque chiffre publié.
> **Hub du cerveau** : [[02_CERVEAU_CREATION_ET_CONVERSION/00_Cerveau CREATION]].

---

## 1. La règle, posée par Raji le 2026-09-07

**Un angle par produit, pas par marque.** Deux fiches concurrentes vendant la même pièce d'usine → **un seul angle**, écrit une fois.

C'est une logique d'acquisition : chaque produit part en campagne avec son propre message. Une marque peut porter une promesse commune, elle ne porte pas l'argument de vente d'une applique de salle de bain et d'un abat-jour de rechange.

## 2. Google ou Meta — l'angle ne s'écrit pas pareil

| | Google, intention | Meta, interruption |
|---|---|---|
| État du prospect | il cherche déjà `applique murale laiton` | il ne cherchait rien |
| Ce que l'angle doit faire | **trancher entre nous et douze concurrents** sur la même requête | **créer le besoin en trois secondes** |
| Ce qui porte | la spec décisive, la preuve, l'écart de prix justifié | la scène, la frustration reconnue, le mécanisme visible |
| Registre | factuel, vérifiable | narratif |

Un texte d'interruption sur un canal d'intention sonne creux. Relevé chez un concurrent : « Transformez votre entrée en expérience haut de gamme. Vous allez vous demander pourquoi vous ne l'avez pas fait avant. » — sur une requête où le prospect veut savoir si l'applique est étanche.

## 3. Où se trouve l'angle

**Dans ce que le concurrent ne dit pas et qui bloque l'achat.**

La méthode tient en trois gestes :

1. **Lire la fiche concurrente au complet**, y compris son code — l'endpoint Shopify `/products/<handle>.js` donne titre, prix, prix barré, variantes, description et tags en un appel.
2. **Lister ce qu'elle ne donne pas** et qui décide de l'achat : une cote, un indice, un réglage, une compatibilité.
3. **Vérifier dans le corpus de verbatims** que ce manque fait réellement échouer des achats. Si aucun client ne s'en plaint, ce n'est pas un angle, c'est une lubie.

Le troisième geste est celui qu'on saute. Sans lui, on écrit un angle qui n'intéresse personne — voir la leçon du § 7.

## 4. Anti-doublon avant d'écrire

Deux fiches vendent souvent la même pièce d'usine. Signes : mêmes photos au recadrage près, mêmes cotes exactes, même formulation de specs, même défaut dans les avis.

Si doublon → un seul angle, la fiche note les deux concurrents. Sinon on écrit deux fois le même texte pour deux URL du même objet.

## 5. Les neuf sections d'une fiche d'angle

1. **La requête visée** et son intention
2. **Ce que les autres disent déjà** — si tous disent la même chose, c'est là que l'angle se loge
3. **L'angle** — un mécanisme, en une phrase, pour **une** douleur
4. **La douleur visée** — le verbatim qui la porte, avec sa source
5. **La promesse** — vérifiable, chiffrée, tenable
6. **L'objection n° 1** de la catégorie, et sa réponse
7. **Les annonces** — 5 titres, 3 descriptions
8. **La copy de fiche** — titre, puces bénéfice, description courte, caractéristiques
9. **Le gate** avant publication

Gabarit prêt à copier : `Niches/<niche>/angles/_Gabarit angle produit (Google)`.

## 6. Contraintes rédactionnelles Google

> Titre **30 caractères**, description **90 caractères**. Jusqu'à 15 titres et 4 descriptions par annonce responsive.
> **Interdits** : superlatif non étayé (« le meilleur »), majuscules d'accroche, ponctuation excessive, promesse de délai non tenue, prix barré non pratiqué.

Les cinq titres testent cinq choses différentes — l'angle nu, la spec décisive, la douleur, la réassurance, la marque — sinon on teste cinq fois la même idée.

**Compter les caractères par script, pas à l'œil.** Un titre à 31 caractères est refusé.

## 7. La leçon de la première application

Sur la niche luminaires, l'angle a été construit **avant** le mining, sur ce qu'écrivaient les guides du secteur : « quel diamètre choisir pour votre table ». Le corpus de 1 180 verbatims a montré que la taille pèse **2 à 3 %** des avis, dans trois sources indépendantes. C'était un sujet de contenu SEO pris pour une douleur d'achat.

> **Un angle se valide sur les verbatims avant d'être écrit, jamais après.**

Corollaire, appris au passage : **trois verbatims frappants ne font pas une tendance**. Sur 118 avis, trois portaient sur la cote de la rosace et j'en avais fait le cœur de l'angle ; sur 367, ils étaient deux. Élargir le corpus avant de conclure.

## 8. Ce qui ne s'écrit pas tant que le produit n'est pas sourcé

Prix, flux lumineux, cotes, poids, contenu du carton, origine. Ils restent en `[VALEUR]` visible.

Un chiffre inventé sur une fiche produit ne reste pas sur la fiche : il part dans l'annonce Google, dans le flux Merchant Center et dans la page. Une seule invention contamine trois surfaces — et le compte marchand se suspend sur l'écart entre le flux et la page.

## 9. Ce qu'on ne reprend jamais au concurrent

- **Son texte**, même reformulé de près
- **Ses leviers interdits**, même quand ils font sa conversion : prix barré, badge de remise permanent, compte à rebours, notes et avis

Ce qui se reprend librement : une **structure** de page, un **format** de bloc, un **ordre** de lecture. Fondement dans `00_CERVEAU_MERE/01_Constantes_Operateur` § 2 bis.

> [!note] Deux mécanismes vus cassés en production
> Un compte à rebours affichant « L'offre est terminée » sur une fiche par ailleurs très travaillée. Et un prix barré à **36,68 €** au-dessus d'un prix de vente à **52,40 €** — le prix de référence inférieur au prix pratiqué.
> Ces leviers ne se contentent pas d'être interdits : ils se cassent, et ils se cassent en public.
