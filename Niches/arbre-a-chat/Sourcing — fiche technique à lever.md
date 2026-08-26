---
type: tache
title: Sourcing — la fiche technique à lever avant toute copy
niche: arbre-a-chat
statut: bloqué — nécessite navigateur FR de Raji
updated: 2026-08-24
tags: [ecom, sourcing, arbre-a-chat, bloquant]
---

# 🔧 Sourcing — la fiche technique à lever

> **Bloquant.** Tant que ce fichier n'est pas rempli, la bande de prix 199-289 € du [[BRIEF NICHE]] § 0
> n'est pas justifiée, et **aucune fiche produit ni copy ne s'écrit**.

## Les 3 références de la campagne 11

| Réf AliExpress | Prix annoncé c11 | Ventes | État au 24/08 |
|---|---|---|---|
| `1005009660693142` — **le héros** | **59,39 € livré** | 4 000 | ⚠️ « indisponible dans ta localisation » |
| `1005012800706033` — XXL 255 cm | 75,35 € | — | ⚠️ idem |
| `1005009530203939` | 54,39 € | 600 | ⚠️ idem |

**Ce que le test du 24/08 établit, et ce qu'il n'établit pas.** Les trois pages **se chargent** et
rendent un vrai message AliExpress (« Lo sentimos, este artículo actualmente no está disponible en tu
ubicación ») — ce n'est **pas** un CAPTCHA. Mais la session du scraper résout en locale **ES**, donc
le message peut vouloir dire « mort » comme « invisible depuis l'Espagne ». Contrôle passé : une
recherche `coussin chat` depuis la même session rend 32 fiches avec prix — la session fonctionne.
Contrôle non concluant : la recherche se re-bannit (CAPTCHA) au bout de 2-3 requêtes, donc impossible
d'ouvrir une fiche arbre à chat trouvée depuis cette session pour comparer.

**Conclusion honnête : indéterminé.** À trancher depuis un navigateur français.

## ✅ Ce qu'il faut relever — checklist exacte

Ouvrir `https://fr.aliexpress.com/item/1005009660693142.html` depuis le navigateur de Raji (IP FR,
compte connecté) et noter :

| Donnée | Pourquoi elle décide | Relevé |
|---|---|---|
| **La fiche s'ouvre-t-elle ?** | si non → la référence est morte, tout le sourcing c11 est à refaire | `<oui / non>` |
| **Matière** (aggloméré + moquette ? bois massif ? contreplaqué ?) | **c'est LA donnée qui valide ou casse les 239 €** — un aggloméré-moquette ne se vend pas 239 € | `<…>` |
| **Hauteur totale** | positionnement gamme + collection « grand arbre » | `<… cm>` |
| **Poids du produit** | 15-20 kg attendu · rappel : le XXL du marché fait 77 kg | `<… kg>` |
| **Diamètre des poteaux** | l'argument technique du segment grand chat (petrebels : 15-20 cm) | `<… cm>` |
| **Poids supporté annoncé** | conditionne ce qu'on peut écrire sur les grands chats | `<… kg>` |
| **Prix livré en France, variante retenue** | le ×4 se calcule sur le prix **livré**, pas sur le prix affiché | `<… €>` |
| **Délai affiché vers la France** | doit être décomposé et ≤ 30 j (V4) | `<… j>` |
| **Nombre de ventes + note** | fiabilité fournisseur | `<…>` |

> [!warning] Piège de variante — déjà payé une fois sur le panneau acoustique
> Sur AliExpress, **le prix affiché est presque toujours celui de la variante d'entrée**. Ouvrir le
> sélecteur et relever le prix de **la variante qu'on vendra réellement** (taille/couleur), pas celui
> de la vignette. Sur le panneau acoustique, l'écart entre variante 2 pièces et 4 pièces changeait la
> marge de ×2,4 à ×4,8.

## ⚠️ La contradiction de plancher Shopping à trancher en même temps

Deux relevés du dossier ne mesurent pas la même chose, et le dossier les a traités comme s'ils
étaient interchangeables :

| Relevé | Requête mesurée | Q1 | Médiane | Q3 |
|---|---|---|---|---|
| c11 (21/08) | `arbre à chat **XXL**` | 198 € | **284 €** | 299 € |
| c14 (24/08) | `arbre à chat` | 75 € | **101 €** | 148 € |

**Les deux sont probablement justes** — ce sont deux marchés différents, et c'est précisément ce que
le teardown a démontré (« XXL » désigne un objet à 77 kg vendu 399-729 €).

**Mais c'est le 101 € qui nous concerne**, puisque la tête retenue est `arbre a chat` et que le canal
d'entrée est le **Shopping sur cette requête**. Le ×4,2 de la c11 se comparait à un marché que nous
avons décidé de ne pas viser.

**Conséquence à assumer** : vendre 239 € face à une médiane Shopping de **101 €** sur notre propre
requête, c'est un facteur **2,4× le marché** — pas le confortable « 5 % sous la médiane » que la
stratégie générale recommande. Trois issues possibles, à trancher avec la fiche technique en main :
1. le produit justifie réellement le premium (matière, stabilité) → on tient 239 € et on l'argumente ;
2. le produit ne le justifie pas → **re-sourcer** vers un produit qui le justifie ;
3. on descend la bande de prix → mais alors le ×4 impose un sourcing **sous 50 €**, et le précédent
   chezchat (125-129 €, campagne coupée, trafic −82 %) dit que le CAC n'y est pas payable.

## Prochaine action

Relever la checklist ci-dessus depuis le navigateur FR, puis revenir écrire le § 4 Offre du BRIEF.
