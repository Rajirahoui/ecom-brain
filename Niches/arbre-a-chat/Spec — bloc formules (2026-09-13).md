---
type: spec
title: Bloc formules sur les fiches produit
niche: arbre-a-chat
etape: 3 (offre) puis 4 (blueprint design) puis 6 (build)
created: 2026-09-13
tags: [ecom, offre, design, fiche, bundle, arbre-a-chat]
---

# Spec : le bloc formules

Remplace le sélecteur « VOTRE FORMULE » actuel, qui bascule un `variant id` vers un produit-bundle
séparé et n'affiche qu'un titre, une ligne et un prix. Le nouveau bloc détaille chaque composant
avec sa vignette et son prix, affiche l'économie, et ajoute les composants au panier en lignes
réelles.

Toutes les décisions ci-dessous ont été prises par Raji le 2026-09-13. Les chiffres de coût
viennent du champ `unitCost` lu en direct dans Shopify le même jour, pas du tableau de sourcing
du 30/08 qui a divergé.

---

## 1. Les treize décisions qui tiennent le bloc

| # | Décision | Conséquence directe |
|---|---|---|
| 1 | Panier **multi-lignes** par `/cart/add.js`, plus une remise automatique Shopify | Les 12 produits-bundle passent en DRAFT. Le panier détaille, le SAV remplace une pièce sans casser la commande |
| 2 | Périmètre : **les 5 familles**, 20 fiches | La section est product-driven, elle lit le catalogue |
| 3 | **Deux paliers partout, trois sur `le-massif`** | Le poteau de rechange est déclaré « prévu pour Le Massif » sur ses 4 fiches. Ailleurs, un palier Durable serait une description fausse |
| 4 | **Produit seul pré-sélectionné**, jusqu'à validation GMC | Réglage de section, une case dans l'éditeur de thème. Voir § 6 |
| 5 | Prix barré **sur les packs seulement** | Le barré est la somme des composants vendus séparément aujourd'hui. Licite dès le jour 1, sans attendre 30 jours |
| 6 | Offerts : le **guide** partout, le **jouet** sur arbres, muraux et griffoirs | Le jouet est exclu des pièces et des accessoires. Voir § 4 |
| 7 | Remise en **pourcentage sur les compléments**, une règle par famille | Un seul prix net par composant, et une seule règle donc aucune collision |
| 8 | Plancher de marge **×2 appliqué au pack entier**, pas ligne par ligne | Voir § 3. C'est le panier qui part qui doit tenir, pas une ligne isolée |
| 9 | Accessoires : **un seul palier**, pas de pack | Le pack herbe + jouet vaudrait le prix de l'herbe seule une fois le jouet offert |
| 10 | Variante **2, l'accordéon**, le palier recommandé ouvert | Seule la carte sélectionnée déplie son contenu |
| 11 | Le griffoir vertical et les planches **restent à leur sourcing actuel** | Deux fiches sortent des packs. Voir § 3 |
| 12 | Format des prix de la boutique à corriger en `249,00 €` | Réglage admin manuel, aucune API. Voir § 8 |
| 13 | Délais : phrase vraie sans chiffre opérationnel | Fait le 2026-09-13, dette déplacée dans `Build — reste manuel` |

---

## 2. Ce que le bloc affiche

Trois cartes au maximum, du moins cher au plus cher, dans un conteneur titré « Votre formule ».
Chaque carte porte son nom, sa promesse en une ligne, son prix, et son prix barré s'il s'agit
d'un pack. La carte recommandée porte un ruban.

**Seule la carte sélectionnée déplie son contenu.** Le contenu est une liste de lignes, une par
composant : une flèche de rattachement, la vignette réelle du produit, son nom, son prix unitaire.
La ligne du poteau de rechange porte deux menus déroulants, la fibre et le lot.

Sous les lignes, la liste des offerts. Le guide s'affiche « OFFERT » sans montant, parce qu'il
n'est pas vendu. Le jouet s'affiche « OFFERT » avec son prix de 4,90 € barré, parce qu'il est
réellement vendu à ce prix. Sur le palier seul, la ligne du jouet est grisée.

Le bouton porte le prix de la formule choisie, et son barré quand il y en a un.

### Pourquoi l'accordéon, et ce que ça coûte

Le choix de l'accordéon a été arrêté par Raji le 2026-09-13 sur une comparaison avec trois autres
variantes (lignes dépliées en permanence, tableau comparé, composition libre), mesurées sur une
maquette avant que le bloc n'existe. Cette comparaison n'est pas rejouée ici.

**Les chiffres ci-dessous remplacent ceux de la maquette : ils sont mesurés le 2026-09-13 sur le
bloc réel, construit et poussé sur le thème d'aperçu `199961215359`, pas sur une maquette.**
Chrome headless, 390 × 844, une fiche par famille (cinq au total), une seule navigation par fiche
(le passage de « repos » à « palier haut » se fait par un clic réel sur le radio du palier le plus
cher, jamais par un rechargement). « Hauteur du bloc » mesure `[data-ch-bloc="formules"]` dans la
colonne mobile (`.ch-mob`, celle que le CSS rend visible à cette largeur) ; « bouton depuis le haut
du bloc » mesure l'écart entre le haut de ce même bloc et le haut du bouton d'achat qui le suit,
indépendamment du défilement de la page :

| Fiche (famille) | Palier haut mesuré | Hauteur du bloc : repos → palier haut | Bouton depuis le haut du bloc : repos → palier haut |
|---|---|---|---|
| `le-massif` (arbres, gabarit bespoke Massif) | durable | 390 → 590 px | 525 → 725 px |
| `arbre-a-chat-170-cm-multi-niveaux` (arbres) | essentiel | 264 → 373 px | 408 → 517 px |
| `griffoir-vertical-42-cm-base-stable` (griffoirs) | essentiel | 244 → 353 px | 388 → 497 px |
| `parcours-mural-5-elements` (muraux) | essentiel | 244 → 350 px | 388 → 494 px |
| `poteau-sisal-de-rechange` (pièces) | essentiel | 323 → 372 px | 467 → 516 px |

Sur les cinq fiches, l'écart entre « bouton depuis le haut du bloc » à l'ouverture et au palier
haut est **exactement égal** à l'écart de hauteur du bloc lui-même (200, 109, 109, 106 et 49 px
respectivement) : le bouton est le sibling direct du bloc, sans contenu variable entre les deux,
ce qui confirme que la mesure est cohérente. L'écart croît avec ce que la carte ouverte ajoute
réellement (une ligne simple sur le poteau, deux lignes dont une à double substitut, fibre et lot,
sur le Massif), pas avec un chiffre fixe.

Le défaut connu de l'accordéon, le contenu du pack caché derrière un clic, reste vrai et disparaît
le jour où le palier recommandé est celui qui s'ouvre par défaut (§ 6). En attendant, il est
atténué par le ruban et par l'économie chiffrée, visibles sans clic.

**Le bouton descend de 49 à 200 px au changement de palier selon la fiche, jamais un chiffre
unique.** Une hauteur animée reste obligatoire (transition CSS déjà en place sur
`.ch-formule-detail`, `max-height .24s ease`), sinon le bouton fuit sous le doigt au moment exact
du choix, quelle que soit la fiche.

---

## 3. L'économie de chaque palier

Règle unique : **le complément est à moitié prix quand il accompagne le produit principal.**
Une phrase, un taux, la même sur les cinq familles.

Contrôle du plancher ×2 sur le pack entier, avec les coûts Shopify du 2026-09-13 :

| Fiche | Palier | Complément ajouté | Barré | Pack | Économie | Coût | × pack |
|---|---|---|---|---|---|---|---|
| le-massif | Essentiel | griffoir vertical | 308,00 | **278,50** | 29,50 | 127,56 | ×2,18 |
| le-massif | Durable | griffoir vertical + poteau, lot de 2 | 335,90 | **306,40** | 29,50 | 138,34 | ×2,21 |
| 170 cm | Essentiel | griffoir vertical | 258,00 | 228,50 | 29,50 | 95,83 | ×2,38 |
| sol-plafond | Essentiel | griffoir vertical | 208,00 | 178,50 | 29,50 | 83,17 | ×2,15 |
| double-niche | Essentiel | griffoir vertical | 198,00 | 168,50 | 29,50 | 77,76 | ×2,17 |
| compact | Essentiel | griffoir vertical | 188,00 | 158,50 | 29,50 | 71,07 | ×2,23 |
| nid fermé | Essentiel | griffoir vertical | 158,00 | 128,50 | 29,50 | 62,42 | ×2,06 |
| griffoir vertical | Essentiel | griffoir mural feuille | 103,90 | 81,45 | 22,45 | 38,28 | ×2,13 |
| griffoir feuille | Essentiel | griffoir mural souris | 79,80 | 62,35 | 17,45 | 21,14 | ×2,95 |
| griffoir souris | Essentiel | griffoir mural feuille | 79,80 | 62,35 | 17,45 | 21,14 | ×2,95 |
| parcours 5 él. | Essentiel | hamac mural | 198,90 | 173,95 | 24,95 | 53,51 | ×3,25 |
| parcours 3 él. | Essentiel | hamac mural | 168,90 | 143,95 | 24,95 | 54,32 | ×2,65 |
| hamac mural | Essentiel | griffoir mural feuille | 94,80 | 72,35 | 22,45 | 30,26 | ×2,39 |
| poteau de rechange | Essentiel | herbe à chat séchée | 24,80 | 19,85 | 4,95 | 7,98 | ×2,49 |

Le complément de chaque fiche est celui que le relevé désigne comme le second achat réel de sa
famille : le griffoir du canapé pour les arbres, l'autre motif mural pour les griffoirs, le hamac
pour les parcours, l'herbe à chat pour faire adopter un poteau neuf.

> [!important] La remise se calcule règle par règle, et les règles s'additionnent
> Chaque règle de remise porte sur l'article **le moins cher de sa propre liste remisable**
> présent au panier, à condition qu'un **autre** article puisse servir de déclencheur. L'économie
> d'un palier est la **somme sur les règles applicables**.
>
> Deux conséquences se vérifient sur les chiffres. Une paire symétrique produit le même panier
> quelle que soit la fiche d'entrée, feuille puis souris ou l'inverse : les deux fiches affichent
> donc **62,35 €**, parce que Shopify voit un panier et non une fiche. Et le palier Durable du
> Massif déclenche **deux** règles, le griffoir et le poteau, donc son économie vaut 29,50 plus
> 13,95, soit **43,45 €**. Une formule unique du type « la moitié du moins cher du palier » ne
> reproduit ni l'un ni l'autre : elle promettrait un prix et en encaisserait un autre.

Quatorze paliers sur seize tiennent. Le palier Essentiel de `le-massif` retombe à 278,50 €, soit
cinquante centimes sous le `bundle-salon` déjà en ligne à 279 €.

### Les deux fiches qui restent à un seul palier

| Fiche | Prix | Coût | × solo | Pourquoi |
|---|---|---|---|---|
| **184 cm** | 169,00 | 82,74 | ×2,04 | Son pack tomberait à ×1,76. Sa remise maximale au plancher est de **2,06 €**, ce qui ne fait pas une offre. Le coût est monté de 61,38 à 82,74 depuis le relevé du 30/08 |
| **planches lot de 2** | 39,90 | 28,99 | ×1,38 | La pire marge du catalogue. Tout pack qui la contient passe sous le plancher |

Ces deux fiches affichent un palier unique, sans barré, sans économie. Elles récupèrent leur
deuxième palier le jour où leur coût baisse, sans reprise de code : la section ne rend un palier
pack que si le calcul passe le plancher.

> [!warning] Le `bundle-salon` en ligne aujourd'hui vend à perte sur une ligne
> À 279 €, il donne le griffoir vertical à 30,00 € pour un coût de 30,23 €, port non compris.
> Ce n'est pas une projection. La règle du complément à moitié prix ne corrige pas ce cas
> précis, elle le rend seulement visible : le griffoir est à ×1,95 dès le plein tarif.
> Le re-sourcing reste ouvert, décision de Raji du 2026-09-13 de le laisser en l'état.

---

## 4. Les offerts, et ce qu'il faut réécrire

| Offert | Familles | Affichage | Vérité |
|---|---|---|---|
| Guide « 7 premiers jours » | les 5 | OFFERT, **sans montant** | Page réelle `/pages/guide-7-premiers-jours`, jamais vendue, donc aucun prix à barrer |
| Jouet à mâcher | arbres, muraux, griffoirs | OFFERT, **4,90 € barré** | Produit réellement vendu 4,90 € seul, donc le barré est vrai |

Le jouet est exclu des pièces de rechange, où il pèserait 24,7 % du pack, et des accessoires, dont
il est lui-même un composant.

> [!danger] À réécrire avant de publier le bloc
> La fiche `jouet-a-macher-a-lherbe-a-chat` publie aujourd'hui l'inverse, à quatre endroits dont
> une bande visuelle : « Ce jouet vous est offert pour toute commande d'un arbre à chat. Commandé
> sans arbre, il est facturé. » Le remplacement décidé est **« Offert avec toute formule
> complète »**, une seule phrase qui couvre les trois familles sans les énumérer et qui ne se
> périme pas quand le catalogue bouge. Tant que ces quatre passages ne sont pas réécrits, le
> jouet ne peut pas s'afficher offert hors de la famille arbres.

---

## 5. Mécanique de panier

### Ajout

Un clic sur le bouton envoie un seul `POST /cart/add.js` avec un tableau `items`, une entrée par
composant. Le mécanisme existe déjà sur les fiches griffoir, mural et pièce, où il sert le bump
herbe à chat. On l'étend, on ne l'invente pas.

Repli sans JavaScript : le formulaire natif poste le produit principal seul. Le client n'obtient
pas son pack, mais il n'obtient jamais un panier faux.

### La remise

Une règle automatique par famille, « le complément à moitié prix », **quatre au total**, toutes en
quantité remisable 1. Le palier Durable ne porte donc qu'une seule remise, celle du griffoir : le
poteau de rechange y entre à son prix normal. Une seule règle par famille, donc :

- aucune collision possible entre deux remises qui se chevaucheraient,
- un composant a **un seul prix net**, quelle que soit la fiche d'où il part.

C'est ce qui règle le défaut de la remise en montant fixe, où le même poteau ressortait à 7,00 €,
12,00 € ou 14,90 € selon la page, et le même griffoir à 30, 50, 54 ou 59 €.

> [!important] Le prix affiché doit être contrôlé sur un panier réel, pas seulement sur la fiche
> C'est le seul endroit où l'affichage et la remise réelle peuvent diverger, et ce n'est pas une
> précaution théorique : la première version de ces règles en portait cinq, dont deux déclenchées
> par le même produit. Le panier réel a rendu 30640 centimes au lieu de 29245. Shopify consomme la
> ligne déclencheuse pour la première règle, et la seconde ne trouve plus rien à déclencher. Le
> contrôle passe par une session Chrome de débogage, jamais par curl : le storefront throttle les
> requêtes répétées et rend une page courte sans code d'erreur, qu'on lirait comme un panier vide.
> Un passage de commande complet reste obligatoire avant publication, sur chaque famille.

---

## 6. Le pré-sélectionné, et le Merchant Center

Le palier pré-sélectionné est un **réglage de section**, pas une valeur en dur. Deux positions :

| Position | Quand | Pourquoi |
|---|---|---|
| **Produit seul** | maintenant, jusqu'à validation GMC | Le prix affiché à l'atterrissage égale le prix du flux et celui du JSON-LD, 249,00 € sur `le-massif` (vérifié le 13/09). Aucun écart, donc aucun motif de refus pour price mismatch |
| Palier recommandé | après validation GMC | Décision de Raji. Bascule en une case cochée, aucun build |

Deux risques sont attachés à la seconde position, et ils sont assumés sciemment :

1. **Price mismatch GMC.** Le CTA afficherait 278,50 € pendant que le flux dit 249,00 €. C'est le
   motif de refus le plus courant, et il frappe au niveau du compte.
2. **Supplément pré-coché.** L'art. L.221-16 du Code de la consommation, qui transpose l'art. 22
   de la directive 2011/83, interdit la case pré-cochée qui ajoute un paiement. Le risque baisse
   nettement si le bloc se lit « trois formules, choisissez la vôtre » plutôt que « produit plus
   option » : trois cartes de même rang, un titre « Votre formule », le palier seul visible et à
   un clic, l'écart de prix écrit en clair. Le bloc est dessiné comme ça exprès.

---

## 7. Modèle de données

Les métachamps existants portent déjà la structure, à une exception près.

| Champ | Rôle | État |
|---|---|---|
| `fiche.formules` | liste des paliers liables depuis la fiche | existe |
| `fiche.formule_reco` | le palier recommandé | existe |
| `fiche.composants` | les produits contenus dans un palier | existe |
| `fiche.offerts` | clés rendues en « DANS LE CARTON » | existe |

**Ce qui manque.** Un composant est décrit par un handle et une variante. Le poteau de rechange du
palier Durable demande un choix sur **quatre handles distincts** (écru, brun, vert, jute) croisé
avec **trois variantes de lot**, soit douze combinaisons à envoyer au panier. La couleur n'est pas
une variante Shopify ici, ce sont quatre produits.

Le champ à ajouter porte la liste des handles interchangeables et le handle par défaut. Les quatre
fiches déclarent les mêmes cotes, Ø 6,5 cm et insert M8 aux deux extrémités, donc la substitution
est sans risque de description fausse.

---

## 8. Ce qui reste manuel

- **Format monétaire.** Réglé sur `€{{amount_with_comma_separator}}`, donc tout prix rendu par
  Liquid sort `€249,00`. Aucune mutation de l'API Admin ne l'expose, vérifié par introspection du
  schéma le 13/09. À corriger à la main dans Paramètres, Général, formatage des devises :
  `{{amount_with_comma_separator}} €` pour les deux formats HTML, et
  `{{amount_with_comma_separator}} EUR` pour le format avec devise.
- **Délais réels.** Consignés dans `Build — reste manuel`, à poser après la commande test.
- **Re-sourcing** du griffoir vertical et des planches, laissé ouvert.

---

## 9. Contrôles avant publication

Contrôlé le 2026-09-13 (tâche 9 du plan, sur le thème d'aperçu `199961215359`). Détail complet,
scripts et chiffres : `.superpowers/sdd/Plan — bloc formules (2026-09-13)/tache-9-report.md`.

- [x] Les quatre passages de la fiche jouet sont réécrits.
      `verif_offerts.py`, 7/7, rejoué le 13/09.
- [x] Aucun palier n'affiche un barré qui ne soit pas la somme exacte des prix catalogue du jour.
      `verif_paliers.py` contre le catalogue live, 0 échec.
- [x] Aucun palier ne descend sous le plancher ×2 au niveau du pack.
      Même run de `verif_paliers.py` (`marge >= 2.0` sur les 20 fiches).
- [x] Le 184 cm et les planches lot de 2 n'affichent qu'un palier.
      `verif_paliers.py` (`len(calcules) == 1`) + confirmé sur le rendu réel (palier `seul` seul
      coché).
- [ ] Un passage de commande complet par famille, avec contrôle du montant encaissé contre le
      montant affiché.
      **Non réalisable : aucun moyen de paiement configuré sur la boutique**, indépendamment du
      bloc formules. Remplacé par des paniers réels (`/cart.js`, clic navigateur, pas un calcul)
      qui coïncident au centime près sur les quatre familles à remise : arbres, griffoirs, muraux
      (comblé le 13/09, jamais éprouvé avant), pièces. Détail dans le rapport de tâche 9.
- [x] Le prix affiché à l'atterrissage égale le prix du flux, sur les 20 fiches.
      `verif_gmc_prix.py`, 0 échec sur 20/20, thème d'aperçu confirmé sur chaque fiche.
- [x] Hauteur du bloc et position du bouton remesurées à 390 px, les deux états.
      `mesurer_bloc_mobile.py`, cinq familles, écrit ci-dessus en § 2.
- [x] Le tiroir de panier affiche les lignes et la remise, sans double ajout.
      `verif_tiroir_lignes.py` : 2 lignes réelles dans le DOM du tiroir, total net, `item_count`
      égal aux lignes envoyées. La remise se lit dans le prix net par ligne, pas comme une
      étiquette « -X € » séparée (aucune n'existe dans le tiroir aujourd'hui).

---

## Ce qui a été corrigé en amont de cette spec, le 2026-09-13

Trois fautes étaient en ligne et bloquaient le gate avant même le bloc :

1. `/pages/guide-7-premiers-jours` affichait « Voir Le Massif · 279,00 € au lieu de 349,00 € ».
   Le Massif est à 249 € et aucun `compare_at_price` n'existe au catalogue : le 349 n'a jamais
   été pratiqué. Le prix est maintenant **lu du catalogue en Liquid**, il ne peut plus diverger.
2. « Le sisal et les housses se remplacent » promettait une pièce inexistante, à cinq endroits :
   accueil ×2, collection ×2, fiche ×1. Supprimé partout. La formulation négative du 184 cm,
   « les housses ne se retirent pas », est vraie et a été laissée.
3. `/pages/livraison` et la policy `SHIPPING_POLICY` servaient `{DELAI_PREPARATION}`,
   `{DELAI_ACHEMINEMENT}` et `{DELAI_TOTAL}` en clair au client. Remplacés par la seule phrase
   vraie disponible sans commande test, la livraison sous 30 jours au plus, plafond légal de
   l'art. L.216-1.

Vérifié en direct après push sur `/`, `/collections/arbres-a-chat`, `/products/le-massif`,
`/pages/guide-7-premiers-jours`, `/pages/livraison` et `/policies/shipping-policy`.
Zéro occurrence restante, zéro jeton sur les 30 pages et toutes les policies.

Les 12 variantes de poteau de rechange ont reçu leur `unitCost`, 5,39 € par unité, relevé du
12/09 au § 25 de `Sourcing — tableau produits`. Leur marge était inconnue jusque-là.

---

## 10. Amendement du 2026-09-25 : hausse des poteaux, et le menu déroulant retrouvé

### 10.1 Les poteaux montent de 5,00 €

Décision de Raji du 2026-09-25 : **les quatre fiches poteau** (écru, brun, vert, jute) et **les
trois variantes de chacune** montent de 5,00 €.

| Variante | Avant | Après |
|---|---|---|
| À l'unité | 14,90 € | **19,90 €** |
| Lot de 2 | 27,90 € | **32,90 €** |
| Lot de 4 | 49,90 € | **54,90 €** |

Le jute suit le sisal : les quatre fibres sont substituables dans la ligne du palier Durable du
Massif, un prix différent ferait bouger le total au changement de fibre.

**Ce que la hausse déplace dans la table du § 3**, et rien d'autre :

| Fiche | Palier | Barré | Pack | Économie |
|---|---|---|---|---|
| le-massif | durable | 335,90 → **340,90** | 306,40 → **311,40** | 29,50, inchangée |
| les 4 poteaux | essentiel | 24,80 → **29,80** | 19,85 → **24,85** | 4,95, inchangée |

L'économie ne bouge ni sur l'un ni sur l'autre : elle porte sur le griffoir (29,50) et sur l'herbe
à chat (4,95), jamais sur le poteau lui-même. Le plancher ×2 tient sur les seize paliers.

> [!warning] Le bloc se corrige seul sur la fiche poteau, pas sur le Massif
> Sur une fiche à variantes réelles, `ch_var_prix_cents` repart de la variante vivante : la fiche
> poteau aurait affiché le bon prix même sans toucher au métachamp. Le Massif n'a qu'une variante,
> donc `ch_var_gate` y est faux et tout vient de `fiche.paliers`. Sans la réécriture, il aurait
> affiché 335,90 € pendant que le panier facturait 340,90 €.

### 10.2 Huit endroits écrivaient le prix en dur

Le tarif était recopié dans le métachamp `fiche.bandes` de six fiches (`bundle-durabilite`,
`griffoir-vertical-42-cm-base-stable`, les quatre poteaux) et dans l'article
`combien-coute-un-chat-par-mois`. Tous réécrits. Le calcul de l'article suit : 2,15 + (2 × 19,90
/ 60) = **2,81 €/mois**, et sa conclusion « moins de trois euros » reste vraie.

> [!important] Un contrôle vert ne dit pas que le prix est celui du catalogue
> `verif_prix_formules.py` lit les prix des composants **dans le métachamp**, pas chez Shopify :
> il est resté vert sur 19,85 € alors que le panier facturait 24,85 €. C'est `verif_paliers.py`
> qui couvre ce cas, en comparant le métachamp à `calculer()` nourri du catalogue vivant.
> **Les deux se lancent ensemble après tout changement de prix**, jamais l'un sans l'autre.

### 10.3 Le menu déroulant maison avait été perdu par la bascule du 14/09

Raji a signalé le 2026-09-25 que la liste déroulante des lots sortait en noir, alors qu'il l'avait
corrigée. Elle l'avait été : `snippets/ch-menu.liquid` existe depuis le 14/09 et dessine la liste
aux couleurs du site, parce qu'un `<select>` natif fait peindre sa liste ouverte par le système et
qu'aucun CSS ne l'atteint.

**Le thème `GMC minimal 2026-09-14` a été recopié sans ce fichier.** Les cinq thèmes suivants en
descendent, dont celui en ligne : le menu manquait depuis onze jours, et les trois `<select>`
avaient aussi perdu leurs attributs `data-ch-menu` et `data-ch-pastille` dans
`snippets/ch-formules.liquid`. Restauré par patch minimal, pas par écrasement : le live portait
une correction plus récente que le dépôt (« Guide « Les 7 premiers jours », en ligne »).

Le harnais `test_menu_couleur.py` prend désormais l'id d'aperçu en argument, au lieu d'un id figé
qui le faisait rendre vert sur un thème que plus personne ne sert.

### 10.4 Le garde de push refusait une image sanctionnée

`interdits.py` portait le marqueur nu `ch-off-guide`, posé pour bloquer les deux bannières du
guide retirées le 14/09. Il attrapait aussi `ch-off-guide-v3.webp`, la vignette de couverture que
`images_sections.py` déclare et que le bloc formules sert déjà en ligne : tout push de
`snippets/ch-formules.liquid` était refusé pour une image licite. Le marqueur nomme maintenant les
deux versions retirées, `ch-off-guide.webp` et `ch-off-guide-v2`, et `test_garde_gmc.py` porte le
contrôle de non-régression.

### 10.5 Le panier réel, mesuré par une autre porte

Le contrôle `verif_panier_formules.py` monte ses paniers par `/cart/add.js`, et Shopify bride cet
endpoint : **HTTP 429 sur quatre tentatives espacées**, repli exponentiel jusqu'à 180 s, jamais
passé. Un contrôle qu'on ne peut pas lancer ne protège rien.

L'API Storefront applique les mêmes remises automatiques, parce que c'est le même moteur de prix.
`verif_panier_storefront.py` monte donc un vrai panier par palier pack et lit
`cost.totalAmount` plus les `discountAllocations` de chaque ligne. Résultat du 2026-09-25 :

**16 paliers pack contrôlés, 1 ignoré, 0 écart.** Les deux paliers que la hausse a déplacés sont
facturés au prix affiché : `le-massif/durable` à **311,40 €** et les quatre fiches poteau à
**24,85 €**, herbe à chat remisée de 4,95 € par `CH-REMISE-PIECES`.

> [!warning] Le panier refuse une ligne sans le moindre `userErrors`
> Un composant en DRAFT n'est pas achetable par l'API Storefront. Sa ligne est écartée en
> silence : `userErrors` reste vide, le panier se crée, et son total est celui des autres lignes.
> Mesuré sur `arbre-a-chat-multi-niveaux-double-niche` : **2 lignes demandées, 1 rendue, panier à
> 59,00 € contre 168,50 € annoncés.** Sans compter les lignes rendues, une ligne perdue se lit
> comme un prix faux, et on irait chercher le défaut dans les remises. Le contrôle compte donc les
> lignes avant de comparer le moindre montant, et écarte les paliers à composant DRAFT en les
> nommant.

Ce qui reste non mesuré : le passage en caisse. Aucun moyen de paiement n'est configuré sur la
boutique, donc le montant réellement encaissé n'est toujours pas observable. Le point du § 9
reste ouvert pour cette raison, pas pour une autre.

### 10.6 Le Massif descend à 229 €, et pourquoi pas à 209 €

Raji a demandé 209 € le 2026-09-25. **Le plancher ×2 y supprimait les deux paliers pack du
produit phare**, le calcul étant fait avant écriture :

| Prix du Massif | Paliers rendus | Marge du pack Essentiel |
|---|---|---|
| 249 € (avant) | seul + essentiel + durable | ×2,18 |
| **229 € (retenu)** | **seul + essentiel + durable** | **×2,03** |
| 226 € | les trois, sur le fil | ×2,003 |
| 225 € | seul + durable | Essentiel tombe |
| 209 € (demandé) | seul, tout court | ×1,87 et ×1,96 |

Le point de rupture exact est **225,62 €**. Il n'est pas tenu par le Massif, dont la marge solo
resterait à ×2,15 même à 209 €, mais par **le griffoir vertical** : 30,23 € de coût pour 59 € de
prix, soit ×1,95 à plein tarif. Il entre dans les deux packs et les tire sous le plancher. Le
re-sourcer débloquerait 209 €, et ce chantier reste ouvert depuis le 13/09 (§ 3).

Décision de Raji après lecture du calcul : **229 €**, les trois paliers conservés.

| Palier | Barré | Pack | Économie |
|---|---|---|---|
| seul | — | 229,00 | — |
| essentiel | 308,00 → **288,00** | 278,50 → **258,50** | 29,50, inchangée |
| durable | 340,90 → **320,90** | 311,40 → **291,40** | 29,50, inchangée |

Contrôlé sur paniers réels : Essentiel facturé 258,50 €, Durable 291,40 €, zéro écart.

**Quatre endroits écrivaient un prix devenu faux**, dont deux qu'un balayage naïf aurait ratés :

- `bundle-salon`, métachamp `bandes`, deux passages : « 249 € et 59 €, soit 308 € ». Le pack y
  est à 279 €, il ne fait donc plus gagner 29 € mais **9 €**, phrase réécrite. La fiche est en
  DRAFT, aucun client ne la voit, mais la contradiction aurait survécu à sa republication.
- l'article `arbre-a-chat-petrebels`, ligne du Massif dans le tableau comparatif.
- **les articles `arbre-a-chat-gifi` et `arbre-a-chat-petrebels`, qui annoncent « notre catalogue
  va de 99 à 249 euros »**, trois phrases au total. La borne haute du catalogue, c'était le
  Massif : elle vaut 229 € désormais. Rien dans ces phrases ne nomme le Massif, un balayage sur
  son nom ne les trouve pas.

> [!important] « 249 » n'a pas toujours parlé du Massif
> Vingt-six métachamps portent « Un canapé neuf ? 249 € minimum » et « de 249 à 1 149 € », qui
> viennent d'un relevé IKEA du 1er septembre 2026 sur 22 canapés trois places. La coïncidence
> avec l'ancien prix du Massif est fortuite. Un remplacement global de « 249 » aurait falsifié
> vingt-six fois une donnée sourcée. Tout balayage de prix se lit en contexte, jamais en nombre nu.
