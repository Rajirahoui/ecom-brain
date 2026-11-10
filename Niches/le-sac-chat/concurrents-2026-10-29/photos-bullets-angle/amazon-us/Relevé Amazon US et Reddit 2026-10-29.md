# Sacs de transport pour chat : ce qui vend sur Amazon US (et UK), relevé du 2026-10-29

Pour le-sac-chat.com. Ce dossier sert à préparer la refonte des photos, des bullets et de l’angle. Règle de Raji : on copie ce qui vend, on n’invente pas d’angle.
Toutes les données datent du **2026-10-29**. Chaque fiche garde son URL, son JSON brut est dans `fiches/` et sa planche contact dans `planches/`. Les images des concurrents servent **uniquement à l’analyse**.

---

## 0. Sources, méthode, blocages

| Source | Statut | Détail |
|---|---|---|
| Amazon.com, 5 recherches | ✅ | « cat carrier », « cat carrier soft sided », « expandable cat carrier », « cat backpack », « cat carrier for large cats ». Page 1, 60 à 62 résultats chacune, soit 201 ASIN uniques. Lieu de livraison : Belgique (IP belge, pas de changement d’adresse). |
| Amazon.com, Best Sellers | ✅ | « Cat Soft-Sided Carriers » (nœud 3024133011) et sa catégorie mère « Carriers » (3024131011), top 50 chacune. |
| Amazon.com, 15 fiches produit | ✅ | Le top 10, l’autre enfant de l’annonce #3 et 4 compléments. **Aucun captcha** sur les 23 pages .com, avec 8 à 15 s entre deux pages. |
| **Amazon.co.uk** | ❌ **bloqué** | Dès la **première page** (accueil, 19:56 UTC), Amazon a renvoyé son contrôle anti-robot « Click the button below to continue shopping ». Comme convenu, le site a été arrêté sans insister. **Aucune donnée UK**, donc pas de top 5 .co.uk. |
| Avis complets Amazon | ❌ masqués | La fiche affiche « Sign in to see customer reviews. » aux visiteurs non connectés, et on ne se connecte pas. On a relevé à la place le résumé « Customers say », les aspects avec leurs comptes positifs et négatifs, et les **extraits d’avis affichés sous chaque aspect** : 436 extraits uniques sur 14 fiches. Les étoiles de ces extraits ne sont pas affichées. |
| **Reddit en direct** | ❌ **bloqué** | `old.reddit.com/…/search.json`, appelé en curl avec un User-Agent descriptif, renvoie un **302 vers /login (reason=lor2)**. Les pages HTML font de même. Le passage par un navigateur headless, qui aurait contourné ce blocage, a été refusé par le système de permissions et n’a pas été exécuté. |
| Reddit, corpus du vault | ✅ à la place | `raw/reddit-transport-chat-2026-09-11/fils.json`, collecté par le robot du vault le **2026-09-11** (endpoints JSON de reddit.com). On a gardé r/cats, r/CatAdvice et r/catcare : 234 fils, 11 473 commentaires, dont 2 434 parlent de sac, caisse ou sac à dos. On a lu **17 fils** en détail. Ces données datent du 11-09, pas du 29-10. |

**Prix** : affichés en EUR tels qu’Amazon.com les montre depuis la Belgique. Les frais d’envoi et d’import s’ajoutent (exemple LEHNI : 16,17 € + 19,71 € = 35,88 €).
**Badge « X+ bought in past month »** : c’est un plancher, et il est **par enfant** (variante couleur ou taille). Deux enfants d’une même annonce affichent des badges différents mais partagent le même nombre d’avis. On classe donc par **somme des badges des enfants vus en recherche** (plancher de l’annonce), et on la recoupe avec le rang Best Sellers lu sur la fiche.
**Effet de la livraison en Belgique** : le n°1 des Best Sellers (Vceoa, 38 191 avis) **n’apparaît dans aucune des 5 recherches** et n’affiche pas de badge. Sa fiche dit « This item cannot be shipped to your selected delivery location ». Amazon masque donc en recherche une partie des produits non livrables en Belgique. On l’a récupéré par la page Best Sellers.

---

## 1. Classement par ventes : amazon.com

Sacs souples, sacs à dos et sacs extensibles uniquement. Le top 10 a été analysé en entier.

| # | Marque, produit (ASIN analysé) | Badge de l’enfant | Somme des badges de l’annonce (enfants vus) | Rang Best Sellers lu sur la fiche | Note (nb d’avis) | Prix affiché |
|---|---|---|---|---|---|---|
| 1 | **Vceoa** 17.5"x11"x11" (B07ZPPSR2L) | non affiché (non livrable en BE) | — | **#1 Cat Soft-Sided Carriers**, #579 Pet Supplies | 4.8 (38 191) | non affiché (17,97 € sur la page Best Sellers) |
| 2 | **LEHNI** Soft-Sided pliable (B0DQ8FDJXG) | 7K+ | **≥ 11 500** (7K+ / 4K+ / 500+) | #3 Cat Soft-Sided, #1 Dog Soft-Sided, #640 PS | 4.6 (2 271) | 16,17 € |
| 3 | **Top tasta** « up to 16lbs » (B0BTYQZP78) | **10K+** | **≥ 11 200** (10K+ / 800+ / 400+) | #2 Cat Soft-Sided, #636 PS | 4.7 (5 854) | 16,16 € |
| 4 | **Henkelion** (B07JZ31KX9) | 6K+ | ≥ 8 000 (6K+ / 2K+) | #5 Cat Soft-Sided, #2 Dog Soft-Sided, #944 PS | 4.6 (53 377) | 22,00 € |
| 5 | **GAPZER** Large « up to 20lbs » (B09MJ131L5) | 2K+ | ≥ 5 200 (5 enfants) | #4 Cat Soft-Sided, #1 129 PS | 4.5 (10 972) | 26,95 € |
| 6 | **GAPZER** 18x11x11 chargement par le dessus (B0FHTKPPXJ) | 1K+ | ≥ 3 100 (4 enfants) | #6 Cat Soft-Sided, #2 668 PS | 4.6 (1 071) | 26,06 € |
| 7 | **Texsens** sac à dos bulle (B07KHPLFMS) | 3K+ | ≥ 3 000 | #1 Dog Carrier Backpacks, #2 482 PS | 4.6 (12 535) | 25,16 € |
| 8 | **Morpilot** « up to 20lbs » (B07MS8CD6N) | 2K+ | ≥ 2 600 (2K+ / 600+) | #3 Dog Soft-Sided, #2 813 PS | 4.6 (37 979) | 24,26 € |
| 9 | **MuchL** petit modèle (B08JLDQLK8) | 1K+ | ≥ 1 300 (1K+ / 300+) | #7 Cat Soft-Sided, #3 762 PS | 4.4 (7 505) | 12,56 € |
| 10 | **Lekebobor** sac à dos extensible (B09YYKFLMQ) | 800+ | ≥ 1 100 (800+ / 300+) | #2 Dog Carrier Backpacks, #4 179 PS | 4.6 (2 080) | 35,94 € |
| 11 | ZaneSun (B07G85P3KJ), *complément c1* | 1K+ | ≥ 1 100 (1K+ / 100+) | #11 Cat Soft-Sided, #5 105 PS | 4.4 (14 562) | 13,47 € |

PS = Pet Supplies. Les places 1 à 3 sont à égalité de fait : rangs PS de 579, 636 et 640, et badges qui sont des planchers.

**Suite du classement, non analysée en détail** (somme des badges vus, rang Cat Soft-Sided) :
- 1K+ chacun : Soft Cat Carrier B0F3C9ZFWH (≥ 1 100, #19), Pecute sac à dos bulle B0F7XJHX9L, YUNIQUE B0DBL9XFGN (#8), Mr. Pen B09HTTQKVS (#23), Zedkeys B0GKG2VWDS (#12) ;
- puis Amazon Basics souple B00QHC01C2 (900+, #15), B0F9JZ7VBJ (≥ 850, #9), Sherpa Original Deluxe B000FLETX8 (700+), Pecute Stable B0F52LKQ61 (≥ 700, #14) ;
- **PetMasion XL 2 chats** (≥ 900, #16, *complément c3*), Lekereise 2 chats avec litière (600+, #20), Petseek XL 2 chats (400+, #17), PETSFIT boucles de sécurité (400+, #18) ;
- **MASKEYON extensible 4 côtés** (400+, #32, *complément c2*), PAPZER chargement par le dessus avec rideau (200+, **#10** Cat Soft-Sided, *complément c4*).

**Caisses rigides, écartées.** Elles ne dominent pas. Dans le top 50 de la catégorie « Carriers » pour chat, on ne compte que 2 rigides : SportPet pliable #7 et B0HDWYRP4P #37. Mais **la caisse Amazon Basics 2 portes avec chargement par le dessus** (B00OP6SVJW, 8K+ et 1K+ pour la version 1 porte, 65 918 avis) est le **2e plus gros badge** de la recherche « cat carrier ». Suivent Petmate Two Door (≥ 1 800) et SportPet (1K+ et 600+).

**Amazon.co.uk** : bloqué dès l’accueil, voir § 0. Pas de top 5 UK.

---

## 2. Agrégation a) Photos (top 10 de .com)

Base : 81 images. Pour Top tasta (#3), on a pris la galerie complète de l’annonce, celle de l’enfant rose B0BTYNWR5T (8 images). **L’enfant vert à 10K+/mois n’affiche qu’1 image** (composite des coloris) **et 12 vidéos**.

**Nombre d’images** : **8,1 en moyenne**. Le plafond observé, 9 images, est atteint par 6 fiches sur 10. Vceoa et LEHNI en ont 7, MuchL 5.
**Vidéo vendeur dans la galerie** : **7 fiches sur 10**. Les 3 sans vidéo sont **Vceoa (#1)**, Henkelion (#4) et MuchL (#9) : le n°1 du classement vend sans vidéo ni A+. Les compteurs affichés vont de 7 à 18 vidéos, clients et influenceurs compris.

**Image 1** :
- PACK_BLANC sur **6 fiches sur 10**, PACK_BLANC_CHAT sur **4 sur 10**.
- Les 4 avec chat : Vceoa (chaton qui sort par la porte), Top tasta (chaton tête dehors par le dessus), Morpilot (chat couché sur le coussin), MuchL (chaton à côté).
- **Aucun texte sur l’image 1.** 2 fiches ajoutent les coloris (frise ou pastilles), 1 montre le contenu (gamelle et bandoulière).

**Fréquence des types par position** (une image peut porter 2 codes) :

| Position | Types relevés (nombre de fiches) |
|---|---|
| 1 | PACK_BLANC 6 · PACK_BLANC_CHAT 4 · COULEURS 2 · CONTENU 1 · EXTENSION 1 |
| 2 | **DIMENSIONS 5 · TAILLE_CHAT 5** · OUVERTURES 2 · PLIAGE 2 · DETAIL 2 · PACK_BLANC 1 · PACK_BLANC_CHAT 1 · EXTENSION 1 · PREUVE 1 |
| 3 | DETAIL 3 · CARACTERISTIQUES 2 · DIMENSIONS/TAILLE_CHAT 1 · PACK_BLANC 1 · PACK_BLANC_CHAT 1 · COMPARAISON 1 · USAGE/AVION 1 · CONTENU 1 |
| 4 | **CARACTERISTIQUES 4** · DETAIL 3 · OUVERTURES 2 · DIMENSIONS/TAILLE_CHAT 1 · PORTE 1 · USAGE 1 · EXTENSION 1 |
| 5 | OUVERTURES 3 · DETAIL 2 · CARACTERISTIQUES 2 · AVION 2 · USAGE 1 · PORTE 1 · PACK_BLANC 1 |
| 6 | **USAGE 7** · PORTE 2 · AVION 2 · CONTENU 1 · DETAIL 1 · DIMENSIONS/TAILLE_CHAT 1 |
| 7 | **USAGE 5 · PORTE 3** · OUVERTURES 1 · AVION 1 · COULEURS 1 |
| 8 | USAGE 4 · PACK_BLANC_CHAT 2 · INTERIEUR_CHAT 1 · OUVERTURES 1 |
| 9 | PACK_BLANC · USAGE · PACK_BLANC_CHAT · PLIAGE · AVION · CARACTERISTIQUES (1 chacun) |

**Séquence la plus courante** :
1. **Sac seul sur fond blanc**, avec un chaton sur 4 fiches sur 10.
2. **Guide de taille** : cotes, poids maximum, « mesurez votre chat ».
3. et 4. **Atouts fléchés et gros plans** : fermetures autobloquantes, laisse intérieure, armature, tapis 3 couches, maille anti-griffes.
4. 5. **Ouvertures** (dessus, côtés, avant) ou **avion** (sous le siège).
5. 6 à 8. **Usage** : voiture ceinturée, sous le siège d’avion, sur la valise, puis sac **porté**.
6. 9. Retour au blanc (chat dedans, sac plié ou contenu).

**Totaux sur 81 images** :
- **Par type** : USAGE 20 · DETAIL 11 · PACK_BLANC 10 · PACK_BLANC_CHAT 9 · CARACTERISTIQUES 9 · OUVERTURES 9 · DIMENSIONS 8 · TAILLE_CHAT 8 · PORTE 7 · AVION 7 · CONTENU 3 · COULEURS 3 · PLIAGE 3 · EXTENSION 3 · INTERIEUR_CHAT 1 · COMPARAISON 1 · PREUVE 1.
- **Fiches qui utilisent chaque type** : CARACTERISTIQUES 9/10, DETAIL 9/10, guide DIMENSIONS ou TAILLE_CHAT 8/10, OUVERTURES 8/10, USAGE 8/10, PORTE 7/10, AVION 7/10, chat en studio 6/10.
- **Scènes d’usage** : voiture ceinturée sur 8 fiches, avion sur 7, valise sur 6. Le véto apparaît sur 1 fiche (Lekebobor), le pique-nique sur 2 (GAPZER Large, Morpilot), la balade ou le vélo sur 2 (Texsens, Lekebobor).

**Chats, personnes, fonds** :
- **Animal** : un vrai chat sur 34 images (42 %), un chien sur 21 (26 %). Le chien apparaît sur 8 fiches sur 10, car les annonces visent chats **et** petits chiens. Seuls Vceoa et MuchL ne montrent que des chats. Le chat est **dedans, tête dehors par le dessus** (le cas le plus fréquent), couché sur le tapis, ou entre par une porte. Il n’est jamais porté dans les bras.
- **Personnes** : un humain sur 20 images (25 %). Ce sont des **femmes sur 11 images**, des hommes sur 7, des mains seules sur 4, des enfants sur 3. Le visage est visible sur 8 images. Vceoa (#1) et MuchL ne montrent personne, à part des mains chez Vceoa.
- **Fond** : blanc ou uni sur 53 images (65 %), mis en scène sur 28 (35 %).
- **Texte** : 51 images sur 81 en portent (63 %).
- **Images de synthèse probables** : femme en forêt (GAPZER 18x11x11), famille en pique-nique et terrasse de café (Morpilot).
- **Chiffres non sourcés sur l’image** :
  - Morpilot : « 91% Pet Parents Report Calmer Trips », « Reduces Stress Hormones by 63% » ;
  - A+ Morpilot : « Cumulative Global Sales Surpass 5,784,479+ Units! ».

---

## 3. Agrégation b) Bullets (« About this item »)

**Nombre de bullets** : 5 sur 8 fiches, 7 chez GAPZER 18x11x11 et Morpilot. 9 fiches sur 10 ouvrent chaque bullet par un intitulé suivi de « : », « - » ou de crochets (toutes sauf Vceoa). 6 sur 10 l’écrivent en MAJUSCULES ou entre 【…】 / [ … ].

**Thèmes cités** (nombre de fiches sur 10) et **position habituelle** :

| Thème | Fiches | Position où il domine |
|---|---|---|
| Taille / poids du chat (cotes, « up to X lbs ») | **10** | **Bullet 1** pour 7 fiches sur 10, sinon 2 ou 5 |
| Ventilation (maille 3, 4 ou 5 côtés) | 10 | Bullet 2 (4 fois), sinon 1 ou 3 |
| Confort (tapis polaire, coussin, lit) | 10 | Bullets 3 à 4 |
| Matières, solidité (600D, armature acier, anti-griffes) | 10 | Bullets 1 à 3 |
| Portage (bandoulière, poignées, sangle de valise) | 9 | Bullets 3 à 5 |
| Pliable, rangement à plat | 9 | **Bullet 5** (3 fois) ou 4 |
| Cabine, avion (« airline approved », « under-seat ») | 8 | **Bullet 2** (Vceoa, Top tasta), 1 (Henkelion), 3 (LEHNI) ou 5 (MuchL) |
| Sécurité, anti-évasion (fermetures autobloquantes, laisse, attache) | 8 | Bullets 2 à 4 |
| Ouvertures (dessus, côtés, avant) | 7 | Bullets 2 à 3 |
| Lavable (tapis ou doublure) | 7 | Bullet 4 |
| Voiture (ceinture) | 5 | Bullets 3 à 5 |
| Extensible | 1 (Lekebobor, bullet 2) | — |
| Garantie / SAV | 1 (Lekebobor, bullet 5 : « 30-180 day solution plan ») | — |

**Premiers mots du bullet 1** :
- Vceoa : « Pet Carrier: 17.5” L x 11” W x 11” H, Recommended max load of 16 lbs… »
- LEHNI : « High Quality Design：Sturdy steel cage structure and wooden support board… »
- Top tasta : « [PRODUCT DIMENSIONS] Pet travel carrier size : 17x11x11 inches… »
- Henkelion : « AIRLINE APPROVED CARRIER - With airline-approved design, you can take your pet to go to everywhere… »
- GAPZER Large : « 【Dimensions】LARGE SIZE pet carrier for medium, large cats or small dogs, HIGHER AND WIDER than other carriers on market… »
- GAPZER 18x11x11 : « Spacious Soft-Sided Pet Carrier - 18x11x11 inch crate comfortably fits medium size pets… »
- Texsens : « Pet Backpack Dimensions: 12.6" L x 11.4" W x 16.5" H… »
- Morpilot : « 【 Spacious & Comfortable Cat Carrier 】The large cat carrier provides ample space… »
- MuchL : « ✔ CAT CARRIER FIT FOR SMALL ANIMALS - The Pet Bag Size 16”L x7.5” W x 9.5” H… »
- Lekebobor : « MAXIMUM AIR CIRCULATION & MULTIPLE ENTRANCES: Mesh windows on 4 sides… »

**Comment le poids du chat est communiqué** :

| Support | Fiches | Détail |
|---|---|---|
| Titre | 5/10 | Top tasta « up to 16lbs », Henkelion « (Up To 15lbs) », GAPZER Large « up to 20lbs », Morpilot « up to 20lbs », Lekebobor « Up to 18 Lbs » |
| Bullets | 9/10 | tous sauf Morpilot, en général dans le bullet 1 |
| Image TAILLE_CHAT | 8/10 | en **position 2 sur 5 fiches**, sinon 3, 4 ou 6 ; absente chez Vceoa et MuchL |

**Message « mesurez votre chat (longueur, hauteur), ne choisissez pas au poids »** : présent dans les bullets de **7 fiches sur 10** (Vceoa, LEHNI, Top tasta, Henkelion, GAPZER Large, Texsens, Lekebobor) et sur les images de **7 fiches sur 10**. C’est la convention de la catégorie.

**Poids incohérents d’un support à l’autre** :
- Top tasta : 16 lbs dans le titre, 15 lb dans les bullets, **25 lbs** sur l’image 2 ;
- GAPZER 18x11x11 : « cats weighing 15-25 lbs » dans les bullets, 20 pounds dans la fiche technique.

**Bizarrerie** : Vceoa, n°1 des ventes, a pour bullet 5 « "Toys for pets, of textile materials". Mostly used as a Toy of Fabric Pet Home… » (classement douanier ou de catégorie, sans valeur marketing).

---

## 4. Agrégation c) Voix client

### c1. Amazon (top 10, aspects de « Customers say »)

Les comptes sont ceux d’Amazon, calculés sur l’ensemble des avis de chaque fiche, puis additionnés sur les 10 fiches.

**Top 10 des éloges** (mentions positives) :

| # | Aspect | Positifs | Verbatim (fiche) |
|---|---|---|---|
| 1 | quality | 7 059 | « Good quality, lightweight, easy to set up… And fairly sturdy. Would recommend this over going to PetSmart or Petco where the same thing is $40. » (LEHNI) |
| 2 | size | 3 713 | « This was the perfect size for our kitty, the material is good and has multiple zippers. Kitty liked it and didn’t complain at all during the flight. » (Vceoa) |
| 3 | value for money | 2 204 | « Perfect...exactly what I was looking for and at a great price. This is nice canvas material with good thickness. » (Henkelion) |
| 4 | portability | 2 130 | « Fits my 14 lb cat. Easy to carry, sturdy enough to handle the bus or on my back while biking. Side and top opening options are convenient. » (Texsens) |
| 5 | fit (sous le siège) | 1 700 | « This fits perfectly under the seat in front of us (window side) on southwest. » (Henkelion) |
| 6 | comfort | 1 113 | « Lightweight, airy and comfortable. We transported our adopted 4 month old kitten an hour and a half in our car to our home. » (Vceoa) |
| 7 | pet preference | 914 | « My cat loves it when we grab the car keys to go somewhere she will meow and hope in the carrier so she can take a ride » (Vceoa) |
| 8 | functionality | 875 | « Works great! I leave mine open in yhe room and my cat will hangout in it. This makes it less stressful when he has ti make trips to the vet. » (Henkelion) |
| 9 | appearance | 843 | « …nice and sturdy and has a million different zipper openings to allow you to gently stuff your pet in… » (Henkelion) |
| 10 | sturdiness | 803 | « This lightweight carrier is very sturdy and has good ventilation and allows for the animal to see out which seems to have a calming effect for my cat » (Vceoa) |

**Top 10 des plaintes** (mentions négatives) :

| # | Aspect | Négatifs | Verbatim (fiche) |
|---|---|---|---|
| 1 | **size, trop petit** | **1 331** | « they mean SMALL, my 4lb cat barely fit...good for a kitten, or a squirrel. » (MuchL) · « I would not get this if you have a large cat. » (Top tasta) |
| 2 | **durability, maille ou sangle** | **784** (plus de négatifs que de positifs chez Henkelion, GAPZER Large, LEHNI, Morpilot) | « Our cat tore a hole in the mesh! » (LEHNI) · « Strap broke the first time I used it with a cat under the weight limit. » (GAPZER Large) |
| 3 | quality | 609 | « When I received it, it seemed of Good quality only to find out it's NOT!....The first time I go to use it, My kitty busted open the zipper » (GAPZER Large) |
| 4 | **zipper quality, évasion** | **564** (262 négatifs contre 113 positifs chez GAPZER Large) | « As I was putting her in my car, the zipper broke and my cat ran off in the vets parking lot. Now my cat is missing. » (MuchL) |
| 5 | fit, cabine | 444 | « It's not true in size..way to small. It's poorly made..not durable..the airline delta ALMOST wouldn't allow it » (Henkelion) |
| 6 | value for money | 286 | « Not safe for my cat to travel in or worth the money. Don't waste you time or money on this product. » (GAPZER Large) |
| 7 | sturdiness, s’affaisse | 233 | « The top collapses. The bars there for frame support are not strong. » (GAPZER 18x11x11) · « It kept trying to collapse with her inside. » (ZaneSun) |
| 8 | portability | 232 | « Don’t buy this It’s too soft and collapses and the zippers are very hard to use » (Morpilot) · « …the strap BROKE while my cat was inside and I was inches away from DROPPING MY BABY » (LEHNI, aspect durability) |
| 9 | functionality | 100 | « It works, but the top collapses on my cat when i'm not holding the handles of the carrier. its flimsy and seems uncomfortable for my cat. » (MuchL) · « One escaped from the carrier within 30 minutes. » (Morpilot, aspect durability) |
| 10 | **odor, odeur chimique** | 64 sur MuchL seul (5 positifs) ; cité dans 12 extraits sur 5 fiches | « Back pack has a disgusting chemical order. » (Texsens) · « …3 stars because of the strong chemical smell. neither of my cats want anything to do with it. » (MuchL) |

**Usages cités** dans les 436 extraits d’avis (14 fiches) : avion 50 · véto 28 · voiture 27 · maison (cachette, sieste) 10 · balade, rando, vélo 10 · déménagement 9 · train, bus 2.

**Poids de chat cités** (30 mentions) : de 4 à 20 lb (1,8 à 9 kg), **médiane 12,5 lb (5,7 kg)**. 14 mentions sur 30 sont à 14 lb (6,4 kg) ou plus. Un chat de 22 lb est cité (« Calvin is over 22 lbs », Henkelion). Le Maine Coon est cité comme trop grand : « It's too small for my Maine Coone. He is 16 lb and growing. » (MASKEYON).

### c2. Reddit (corpus du 2026-09-11, r/cats, r/CatAdvice, r/catcare)

Comptes = nombre de commentaires qui en parlent, sur 2 434 commentaires qui citent sac, caisse ou sac à dos. Un commentaire qui en parle n’est pas forcément un éloge ou une plainte.

**Ce qui est loué** :
1. Ouverture par le dessus (99)
2. Sac laissé ouvert à la maison, ou repas servis dedans (136)
3. Sac couvert d’une serviette ou d’une couverture (88)
4. Ceinture de sécurité en voiture (63)
5. Sac extensible en avion (cité dans les fils avion)
6. Fond rigide amovible (le garder)
7. Porte transparente pour les chats qui veulent voir
8. Rigide plus facile à nettoyer
9. Un sac par chat (35)
10. Sac à dos à fenêtre pour sortir le chat (74 citations de sacs à dos ou bulles, avis partagés)

**Ce qui fait peur ou rate** :
1. Pipi et caca dans le sac (289)
2. Cris et miaulements (203)
3. Fuite, fermeture ouverte par le chat (149)
4. Gros chat, sac trop petit (61 + 9)
5. Halètement ou chaleur, effet de serre de la bulle (42)
6. Maille griffée ou percée
7. Sac qui s’affaisse sans plaque de fond
8. Sac ventral mauvais pour le dos du chat
9. Contrôle de sûreté à l’aéroport où il faut sortir le chat
10. Soute (cargo) jugée dangereuse

Médicaments et calmants, cités à part : gabapentine ou sédatif (308), Feliway (114).

**Usages** dans les 2 434 commentaires : voiture 776 · véto 701 · avion 464 · déménagement 400 · balade, rando, vélo 156 · train, bus, métro 95. Le corpus a été collecté avec des requêtes de scène (trajet, déménagement, avion), donc il penche vers ces usages.

**Poids cités** : 77 mentions de chats, **médiane 15 lb (6,8 kg)**, et 52 % à 15 lb ou plus. Sur Reddit, on donne le poids quand le chat est gros.

### c3. Fusion Amazon + Reddit

| Thème | Amazon | Reddit | Lecture |
|---|---|---|---|
| **Taille** | 1re plainte (size, 1 331 négatifs) | « very little in between flimsy plastic with a 15 lb weight limit and giant metal dog crate » | **Objection n°1** : le sac trop petit pour un chat adulte ou gros |
| **Évasion** (fermeture, maille, sangle) | zipper 564 et durability 784 négatifs | 149 commentaires, « Cats are born with Nature’s perfect zipper unzippers » | **Peur n°1 émotionnelle** : perdre son chat |
| Stress du chat | « calming effect », « pet preference » (+914) | cris (203), calmants (308), couvrir le sac (88) | Le sac doit rassurer : abri sombre, ou vue pour le chat curieux |
| Propreté | lavable cité dans 7 fiches sur 10 | pipi (289), alèses (89), « the pee completely soaked the thing » | Fond imperméable, tapis lavable : sous-exploité dans les fiches |
| Structure | sturdiness (233 négatifs), « top collapses » | « don’t take it out » (plaque de fond) | Armature et fond rigide = preuve de sécurité |
| Cabine | fit +1 700 / −444, avion = 1er usage cité | « expandable carriers… unzip them on the plane » | Extensible = la réponse au gros chat en avion |
| Odeur chimique | 12 extraits sur 5 fiches | — | Défaut de fabrication à vérifier sur échantillon |

---

## 5. Bloc Reddit (détail)

**Fils lus en détail** (17, triés par pertinence puis par score) :

| Fil | Score | Commentaires |
|---|---|---|
| r/CatAdvice « PSA: PLEASE buy appropriately sized carriers for EACH of your cats » https://www.reddit.com/r/CatAdvice/comments/qhxjq6/ | 335 | 114 |
| r/cats « Warning— if you’re flying with your cat » https://www.reddit.com/r/cats/comments/17g7aqy/ | 6 084 | 602 |
| r/cats « Got jealous of how dog owners can go places… bought a front cat carrier » https://www.reddit.com/r/cats/comments/5wa7be/ | 4 731 | 153 |
| r/cats « LPT: feed cats in carriers… » https://www.reddit.com/r/cats/comments/afxye2/ | 484 | 21 |
| r/CatAdvice « how to explain to my cat… his carrier is not an evil prison » https://www.reddit.com/r/CatAdvice/comments/1nyf4um/ | 222 | 225 |
| r/CatAdvice « tried getting cat into carrier and now worried i severely f'd up » https://www.reddit.com/r/CatAdvice/comments/1vbwqbw/ | 97 | 311 |
| r/CatAdvice « Taking a big cat to the vet » https://www.reddit.com/r/CatAdvice/comments/1mzey52/ | 30 | 91 |
| r/CatAdvice « Flying with a 6-7kg (14 lbs) cat on an 11-hour flight: Cabin vs Cargo? » https://www.reddit.com/r/CatAdvice/comments/1u6bcxv/ | 27 | 145 |
| r/cats « Moving across the country, best way to transport 18 lb cat » https://www.reddit.com/r/cats/comments/1vwhd9e/ | 75 | 47 |
| r/CatAdvice « What's your favourite cat carrier (especially if you don't travel by car)? » https://www.reddit.com/r/CatAdvice/comments/1e3rimp/ | 5 | 23 |
| r/cats « Driving 3 hours to get a kitten. Is my concern about using a soft carrier valid? » https://www.reddit.com/r/cats/comments/1nz8w55/ | 6 | 10 |
| r/CatAdvice « Would You Drive 12 Hours or Fly 1.5 Hours With a Cat? » https://www.reddit.com/r/CatAdvice/comments/1vufo2j/ | 244 | 468 |
| r/cats « Help needed : Is this serious for a year old male cat while car rides? » https://www.reddit.com/r/cats/comments/1deus0b/ | 4 938 | 708 |
| r/cats « Moving cross country with two cats - two small carriers or one large carrier? » https://www.reddit.com/r/cats/comments/g4353g/ | 3 | 6 |
| r/CatAdvice « Cat peed herself in the carrier is a bath mandatory? » https://www.reddit.com/r/CatAdvice/comments/1j42nrz/ | 24 | 85 |
| r/CatAdvice « How do I comfort the cat after a horrible vet visit? » https://www.reddit.com/r/CatAdvice/comments/1fuelh7/ | 205 | 252 |
| r/cats « Need help! I am about to move 5 hours away. I have 6 cats! » https://www.reddit.com/r/cats/comments/yg7ehb/ | 3 939 | 630 |

**Marques citées** (commentaires des 3 subs, comptage nettoyé : enseignes Chewy, Petco, PetSmart, la région Midwest et le chat prénommé « Trixie » sont exclus) :

| Rang | Marque | Mentions |
|---|---|---|
| 1 | Sherpa | 13 |
| 2 | Sleepypod | 10 |
| 3 | Petmate (Sky Kennel) | 8 |
| 4 | Pet Gear (View 360, poussette) | 5 |
| 4 | SportPet | 5 |
| 4 | Cat-in-the-bag | 5 |
| 7 | SturdiBag | 4 |
| 8 | Catit (Cabrio) | 3 |
| 8 | Frisco | 3 |
| 8 | Pecute | 3 |
| 11 | Necoichi | 2 |
| 12 | Amazon Basics (lien B00OP6SVJW), **Vceoa (lien B07ZPPSR2L)**, Morpilot (lien B083XPX5BL), Mr. Peanut’s, Kurgo, Gen7Pets, Petsfit, Lollimeow | 1 chacune |

Le mot « stroller » (poussette) revient dans 48 commentaires : c’est la solution évoquée pour les très gros chats. **Aucune marque ne domine.** Sur Reddit, on parle de **critères** bien plus que de marques.

**Ce qui fait un bon sac, selon les propriétaires** :
- **S’ouvre par le dessus, idéalement tout le dessus.** « My #1 desired trait in carriers in a removable top. A door on top is ok, but having it completely removable is ideal. I *hate* dumping cats. » (aide-vétérinaire, 60 pts) · « Definitely recommend top load as well! My hard carrier is also top load and it is way easier. » (27)
- **S’ouvre en entier, pour examiner le chat dedans.** « 2nd and 4th can be unzipped all the way so the exam can be preformed entirely in the carrier. » (60) · « I got a soft sided one that opens on all sides and he is much better about going in it. » (50)
- **Bonne taille, un sac par chat.** Post de 335 pts : « You should never be transporting multiple cats in a carrier once they’re about 6mo or older » · « I definitely agree that carriers should be the right size and only used for a single cat though. »
- **Fond rigide qui stabilise.** « the soft carriers often have a hard piece of plastic that stabilizes the bottom. Please for the love of God, don't take it out… the cat is literally in a bag. » (11, refuge)
- **Facile à nettoyer.** « the pee completely soaked the thing. Couldn’t get it in the washer without destroying it… So I bought a plastic carrier. They’re much easier to clean. » (50)
- **Extensible pour l’avion.** « Get one of the expandable carriers with big mesh extensions. Unzip them on the plane so he can stretch out a bit next to your feet. » (chat de 20 lb, 7) · « They make expandable carriers and you could use that for more room » (34)
- **Voir ou se cacher, selon le chat.** « they have a huge see-through front door, which has been a lifesaver with my eldest » (Catit Cabrio, 9) · « timid cats do far better in a carrier that's dark. » (2)

**Peurs et échecs** :
- **Le chat ouvre la fermeture.** « Many soft sided carriers aren’t designed with zippers that are cat proof. Cats are born with Nature’s perfect zipper unzippers attached to their feet. If they get their claw into a zipper they can open it in seconds. » (r/CatAdvice) · « She almost broke out of her soft carrier but sleeps in her hard carrier all the time! » (27)
- **Sac abîmé.** Post de 205 pts : « Ruined the carrier itself (created a hole she could have escaped from) » · « Two of my cats claw at the mesh sides of soft carriers way too much… they could probably rip through. »
- **Gros chat.** « What would you recommend for a 20 lb cat? There seems to be very little in between flimsy plastic with a 15 lb weight limit and giant metal dog crate... » (11) · « Amazon sells carriers meant for 2 cats for about $60. I too have had giant boys and these were great for them. » (9)
- **Chaleur dans la bulle.** « those clear bubble type carriers. They can have a greenhouse effect and cause your kitty to overheat. » (5) · « it will be so traumatising to be permanently on 'display' » (2)
- **Pleurs en voiture.** « It might be better to have him in a carrier for trips in the car. That way his view is limited quite a bit and he doesn’t feel like he’s on a roller coaster. » (3 402)
- **Accident de voiture.** « Hard carriers protect pets in car accidents. Soft carriers are for the humans convenience (things like being able to store it flat). »
- **Sac ventral.** « these aren't great for the cat's health. It puts a lot of pressure on a spot that isn't intended to bear load in that direction » (33)
- **Contrôle aéroport.** Post « Warning— if you’re flying with your cat » (6 084 pts) : le chat est paniqué au contrôle · « They offered me a private room for the inspection. Worked great. » (30)

**Astuces d’usage** :
- **Laisser le sac ouvert à la maison.** « LPT: feed cats in carriers. They won’t fear them for vet trips. By leaving them out it becomes a safe place. » (484) · « You don't explain, you desensitize. Leave the carrier out 24/7 with a worn t-shirt inside. » (54)
- **Entrée verticale.** « Turn the carrier on its end do that the door is facing up. Scruff your cat and slide him in ass end first. »
- **Couvrir et attacher.** « Covered carriers, no music or loud noise (I listened to an audiobook) and buckled in! … After about 45 mins they stopped whining and fell asleep. » (428)
- **Feliway.** « Feliway spray for cats. It calms them down for rides. Spray in carrier a few times about 30 mins prior to departure. » (318)
- **Alèse jetable.** « My vet also recommended putting one of those disposable puppy potty pads in the crate in case there is a mess. » (89)
- **Changer de sac après un mauvais souvenir.** « If you currently have a hard carrier, get a soft one. If you have a soft one, get a hard one. You want it to look completely different » (354)

---

## 6. Ce que ça donne pour le-sac-chat (copier ce qui vend, sous le gate HALAL)

1. **Image 1** : le sac seul sur blanc, sans texte. C’est le choix de 6 fiches sur 10. Variante gagnante chez le n°1 (Vceoa) et le n°3 (Top tasta) : **un chaton qui sort ou passe la tête** par le dessus.
2. **Image 2** : guide de taille avec cotes, poids maximum, et « mesurez la longueur et la hauteur de votre chat ». C’est la convention, présente sur 8 fiches sur 10. Les poids doivent rester **identiques** sur le titre, les bullets et l’image : les concurrents se contredisent (16, 15 et 25 lbs).
3. **Images 3 à 5** : atouts fléchés et gros plans des preuves de sécurité que les clients réclament :
   - fermetures **autobloquantes** ;
   - laisse intérieure ;
   - armature ou fond rigide ;
   - maille **anti-griffes** ;
   - tapis **lavable**.
4. **Images 6 à 8** : la voiture ceinturée, sous le siège d’avion (extension dépliée pour le sac cabine), sur la valise, puis porté.
5. **Gate HALAL** :
   - le **portage** des concurrents est montré par des femmes (11 images, contre 7 pour les hommes) : à refaire avec un homme, des mains seules ou personne ;
   - pas de chiffres inventés, du type « 91% Pet Parents… » ou « 5,784,479+ Units » ;
   - « Airline approved / TSA approved » est partout, mais aucune compagnie n’agrée un sac. Toutes les fiches ajoutent d’ailleurs « check with your airline ».
6. **Bullets** :
   - **Ordre dominant** : bullet 1 taille et poids, avec le rappel de mesure ; bullet 2 cabine ou ventilation ; puis matières et anti-évasion, confort et lavable ; enfin pliable et portage.
   - **Thèmes sous-exploités**, alors qu’ils pèsent dans la voix client : extensible (1 fiche sur 10), garantie (1 sur 10), un sac pour gros chat jusqu’à 9 kg, la propreté (fond imperméable).
7. **Objections à traiter, par ordre de poids** :
   - trop petit pour un chat adulte ou gros ;
   - le chat s’échappe (fermeture, maille, sangle) ;
   - stress et pleurs ;
   - pipi dans le sac ;
   - le sac s’affaisse ;
   - odeur chimique à la réception.

*Les compléments c1 à c4 (ZaneSun, MASKEYON extensible, PetMasion XL 2 chats, PAPZER) sont détaillés en annexe. Ils n’entrent pas dans les agrégations.*

---


# 7. Annexes : détail fiche par fiche (amazon.com, relevé du 2026-10-29)

Chaque fiche a son JSON brut dans `fiches/` et sa planche contact dans `planches/`. Les images à ~400 px sont dans `images/<fiche>/`.
Les avis complets sont masqués aux visiteurs non connectés (« Sign in to see customer reviews. ») : les « avis visibles » ci-dessous sont les extraits que la fiche affiche sous chaque aspect de « Customers say ». Les étoiles de ces extraits ne sont pas affichées.

## com-01-vceoa — Vceoa — B07ZPPSR2L

- URL : https://www.amazon.com/dp/B07ZPPSR2L (relevé 2026-10-29, ASIN parent B0CRVCZV2N)
- Prix affiché depuis la Belgique : non affiché · frais d’envoi et d’import : This item cannot be shipped to your selected delivery location. Please choose a different delivery location.
- Note : 4.8 out of 5 stars · (38,191) notes · répartition 5★→1★ : 85%, 11%, 3%, 0%, 1%
- Badge mensuel sur la fiche : non affiché
- Best Sellers Rank : Best Sellers Rank #579 in Pet Supplies (See Top 100 in Pet Supplies) #1 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Vceoa 17.5"x11"x11" Pet Carrier for Cats

**About this item (mot à mot, dans l’ordre)**

1. Pet Carrier: 17.5” L x 11” W x 11” H, Recommended max load of 16 lbs cats small dogs. Please do not choose your carrier based on weight--please reference your pet's length and height in selecting a pet carrier size.
2. Fits for under-seat dimensions of most airlines. Every airline has a specific set of rules and regulations, please contact with airline before flying with your cats small dogs.
3. Mesh windows for ventilation, top and side entry with locking zippers for safety. Carrying handles, adjustable shoulder strap which can also be used as seatbelt, and back strap can fasten the pet carrier to your luggage.
4. Pet carrier comes with a removable base insert, which creates a solid surface for your pet to stand on, along with a removable & hand washable cozy fleece pet bed, which offers a cozy sleeping space for your traveling cats small dogs.
5. "Toys for pets, of textile materials". Mostly used as a Toy of Fabric Pet Home for pets playing and relaxing.

**Galerie (7 images)** — planche : `planches/com-01-vceoa.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC_CHAT | — | oui : chaton ragdoll qui sort par la porte avant | aucune | — | blanc |  |
| 2 | PT01 | PACK_BLANC | — | non | aucune | — | blanc | vue 3/4, fermé |
| 3 | PT02 | PACK_BLANC | — | non | aucune | — | blanc | autre angle |
| 4 | PT03 | CARACTERISTIQUES | Steel frame on two sides / Quality self-lock zippers for two openings / Anti-scratch breathable mesh / Safety inner leash | non | aucune | — | blanc | 4 loupes rondes |
| 5 | PT04 | DETAIL | — | non | mains seules | non | blanc | housse polaire zippée + plaque de fond amovible |
| 6 | PT05 | CONTENU | — | non | aucune | — | blanc | sac, bandoulière, tapis, plaque posés à plat |
| 7 | PT06 | OUVERTURES | — | non | aucune | — | blanc | dessus et avant ouverts |

**Vidéo** : aucune vidéo vendeur dans la galerie.

**A+** : aucun module A+ (ni « From the manufacturer » ni « From the brand »).


**Customers say (mot à mot)** : Customers find the pet carrier to be of good quality and appreciate its size, being roomy enough for small to medium cats and providing plenty of space to move around. The carrier is comfortable, sturdy enough for pets' weight, and easy to travel with, with one customer noting it can be stood on its end. They like its portability, with one mentioning it fits under the seat in front of them, and many report their pets love using it. Customers consider it good value for money.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 2188 | 2090 | 98 |
| size | 977 | 727 | 250 |
| value for money | 746 | 715 | 31 |
| comfort | 719 | 692 | 27 |
| pet preference | 640 | 628 | 12 |
| sturdiness | 583 | 513 | 70 |
| portability | 551 | 529 | 22 |
| fit | 449 | 355 | 94 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (2188 mentions, +2090 / -98) | ...I theory it's perfect and will serve it's purpose. Seems like a fair price and good quality. Since I haven't had to use it yet I give it 4 stars. | — | — | — |
| size (977 mentions, +727 / -250) | This was the perfect size for our kitty, the material is good and has multiple zippers. Kitty liked it and didn’t complain at all during the flight.... | avion | — | — |
| value for money (746 mentions, +715 / -31) | ...If you are looking for something at a great price that is super durable and great quality, this is the one! Perfect for our small fur babies! | — | — | — |
| comfort (719 mentions, +692 / -27) | Lightweight, airy and comfortable. We transported our adopted 4 month old kitten an hour and a half in our car to our home. She was very comfortable.... | voiture | kitten | — |
| pet preference (640 mentions, +628 / -12) | My cat loves it when we grab the car keys to go somewhere she will meow and hope in the carrier so she can take a ride so if she likes it we love it | voiture | — | — |
| sturdiness (583 mentions, +513 / -70) | This lightweight carrier is very sturdy and has good ventilation and allows for the animal to see out which seems to have a calming effect for my cat... | — | — | — |
| portability (551 mentions, +529 / -22) | ...It is easy to carry. I have nothing bad to say. On top of that the price was great, so this turned out to be a great purchase. Super happy with it. | — | — | — |
| fit (449 mentions, +355 / -94) | Quality soft crate for travel and sleep for my puppy. Perfect fit, good quality material. Pockets for storage and cords to attach water dishes too .... | — | puppy | — |

---

## com-02-lehni — LEHNI — B0DQ8FDJXG

- URL : https://www.amazon.com/dp/B0DQ8FDJXG (relevé 2026-10-29, ASIN parent B0DQ8DBPGS)
- Prix affiché depuis la Belgique : EUR16.17 · frais d’envoi et d’import : EUR 19.71 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 16.17 AmazonGlobal Shipping EUR 16.70 Estimated Import Charges EUR 3.01 
- Note : 4.6 out of 5 stars · (2,271) notes · répartition 5★→1★ : 80%, 10%, 4%, 2%, 4%
- Badge mensuel sur la fiche : 7K+ bought in past month · enfants vus en recherche : B0DQ8FDJXG 7000, B0DQ8G2H5Y 4000, B0FS7CSNV8 500
- Best Sellers Rank : Best Sellers Rank: #640 in Pet Supplies (See Top 100 in Pet Supplies) #1 in Dog Soft-Sided Carriers #3 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Soft-Sided Cat/Dog/Pet Carrier, Collapsible Pets Travel Carriers

**About this item (mot à mot, dans l’ordre)**

1. High Quality Design：Sturdy steel cage structure and wooden support board maintain good spatial stability and shape. Breathable mesh windows on four sides,which can ensure good air circulation and views,make pets have a comfortable and safe travel.It can also be easy for you to check on your pets.There is a front pocket to store pet toys,treats,etc.
2. Dimension and Weight：Made of durable tear-resistant fabric.Four easy entrances for pets. Dimensions: 17 inch x 11 inch x 11 inch (L*W*H), suitable for pets up to 16 lbs.Please don't choose your carrier based on weight only,consider your pet's length and height when choosing a carrier.
3. Airline Approved & Safty：Can be placed under the seats of most airplanes(Four non-slip feet on the bottom to prevent movement), and comfortably on the seat next to you in a car or bus.It has a adjustable shoulder strap.Can also be fastened to the car seat with a safety belt or shoulder strap to keep your pet safe.
4. Easy to Clean ：You can clean the stains and dirt on the surface with a soft cloth.Soft mat inside the pet carrier is removable and washable.You can take it out and wash it easily to solve all stains.
5. Easy to Collapsible & Lightweight：When not in use,fold it into a flat,space saving and easy to store.Only 2.2lbs,it's easier to carry around.It can also used as a toy of pet house,allowing pets to play in a safe space to relax and rest.

**Galerie (7 images)** — planche : `planches/com-02-lehni.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC | — | non | aucune | — | blanc | bandoulière visible |
| 2 | PT01 | OUVERTURES | All Direction Openings | non | aucune | — | blanc | toutes les portes ouvertes |
| 3 | PT02 | DIMENSIONS + TAILLE_CHAT | 17in/43cm / 11in/28cm / 11in/28cm / + LENGTH / MAX:16LBS /7.3KG / M / LENGTH / Measure from the front of / chest to pet's tail. / HEIGHTM / Measure from the floor to the top / of pet's back | silhouette de chat (pas de vrai chat) ; ballons de basket dans le sac | aucune | — | blanc | guide « comment mesurer » longueur/hauteur |
| 4 | PT03 | CARACTERISTIQUES | 1 / Safety Inner Leash / 2 Self-locking Zipper / 3 / Adjustable Shoulder / Strap / 3 / 4 / Cozy Mat / 5 / 1 / 4 / Sturdy Metal Hooks | oui : chat roux couché sur le tapis (vignette) | aucune | — | blanc | 5 atouts numérotés |
| 5 | PT04 | OUVERTURES + DETAIL | Front & Top One / Sides Four Entrances / Firm Steel Frameon / Cage Construction | oui : 3 chats (entre par le côté, posé dessus, couché dedans) + 1 chien | aucune | — | blanc | armature acier surlignée en rouge |
| 6 | PT05 | PORTE + USAGE | Easy to Carry | oui : un chien et un chat dans le sac | femme (corps) | non (coupé) | extérieur + blanc | USAGE = sac enfilé sur une valise |
| 7 | PT06 | USAGE + AVION | Make Your Pet Be With You / Everywhere | oui : chien en voiture, chat siamois sous un siège d’avion | aucune | — | véhicule (voiture, avion) | USAGE = voiture ceinturée + avion |

**Vidéo** : oui — compteur affiché « 8 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « Soft-Sided Cat/Dog/Pet Carrier(GRAY) » (01:07) — vignette : mains de femme (ongles vernis) sur la poignée, texte « Soft Handle for Easy Carrying » : démo produit

**A+** : A1 bannière « MULTI-PURPOSE PET CARRIER » en 4 scènes (Indoor / Outdoor / Airline / Car, femme visible) ; A2 ouvertures avec chats et chien ; A3 armature acier + plaque surlignées ; A4 « EASY TO FOLD » en 5 étapes ; A5-A6 grilles de 4 gros plans avec légendes (poignée, poche, laisse, crochet, bandoulière, tapis).

- [Product description / From the manufacturer · module 1] texte HTML : We are pet lovers. Pets need your company and want to travel with you. We are committed to providing a comfortable and safe travel environment and space for your pet. · texte dans l’image (OCR) : MULTI-PURPOSE PET CARRIER / Let your pet travel more comfortable, convenient and safe. / BORDE / Indoor / Outdoor / Airline / Car
- [Product description / From the manufacturer · module 2] texte HTML : — · texte dans l’image (OCR) : Anti-Scratch and breathable mesh windows on / three sides, which can ensure good air / circulation and views. / 3 / 2 / 1 / There are four pet-friendly entrances on / the top and front and one sides.
- [Product description / From the manufacturer · module 3] texte HTML : — · texte dans l’image (OCR) : Four sturdy bases are more non-slip / and provide better stability and support. / Firm steel cage construction and wooden board / maintain good spatial stability and shape. / Newly upgraded oxford fabric is more tear / resistan & durable & environmentally friendly
- [Product description / From the manufacturer · module 4] texte HTML : — · texte dans l’image (OCR) : EASY TO FOLD / When not in use, fold it into a flat,space / saving and easy to carry and store.
- [Product description / From the manufacturer · module 5] texte HTML : Padded Handle Padded handle makes carrying more convenient and comfortable. Storage Pocket Pocket to store pet foods, toys, treats, etc. Self-Locking Zipper Can only be opened from the outside, pets cannot open from the inside. Make your pets safer. Breathable Mesh Window Allows pets to have better air circulation and better vision, reducing pet anxiety.
- [Product description / From the manufacturer · module 6] texte HTML : Safte Inner Leash The inner leash protect your pets from accidental loss. Metal Hook High-quality metal hook is more solid and safe. Padded Shoulder The padded shoulder strap is removable and adjustable. Soft Mat The soft mat has three layers of structure, more comfortable, more firm.

**Customers say (mot à mot)** : Customers love this pet carrier for its size, being big enough for both big cats and small dogs, and appreciate its portability as it folds up easily for storage and is great for travel. They find it sturdy, functional, and good value for money, with one customer noting it's roomy enough for two 8-week-old kittens. The durability receives mixed feedback - while some say it will last for a long time, others report it easily ripping through the mesh.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 290 | 264 | 26 |
| size | 195 | 153 | 42 |
| sturdiness | 131 | 103 | 28 |
| value for money | 125 | 112 | 13 |
| portability | 115 | 107 | 8 |
| fit | 65 | 56 | 9 |
| functionality | 62 | 54 | 8 |
| durability | 88 | 32 | 56 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (290 mentions, +264 / -26) | Good quality, lightweight, easy to set up… And fairly sturdy. Would recommend this over going to PetSmart or Petco where the same thing is $40. | — | — | — |
| size (195 mentions, +153 / -42) | strap loops over the grocery cart handle... | magasin | — | — |
| sturdiness (131 mentions, +103 / -28) | This cat carrier is so strong and sturdy. It comes in cute colors and it has a soft cushion that makes it comfortable for the cat to sit and lay on.... | — | — | — |
| value for money (125 mentions, +112 / -13) | ...washable fuzzy pad cover, clip strap for securing pets, and just a great value with fun color choices to match your fur babies personalities.... | — | — | — |
| portability (115 mentions, +107 / -8) | Great pet carrier! It’s sturdy, comfortable, and easy to carry. My pet fits perfectly, and I love how convenient it is for trips and vet visits.... | véto | — | — |
| fit (65 mentions, +56 / -9) | Good quality and fit under the seat. | avion | — | — |
| functionality (62 mentions, +54 / -8) | Works great when just running a cat to the vet for a check up! | véto | — | — |
| durability (88 mentions, +32 / -56) | ...have the netting start to wear a hole mixed with the fact that the strap BROKE while my cat was inside and I was inches away from DROPPING MY BABY... | — | — | ...have the netting start to wear a hole mixed with the fact that the strap BROKE while my cat was inside and I was inches away from DROPPING MY BABY... |

---

## com-03-top-tasta — Top tasta — B0BTYQZP78

- URL : https://www.amazon.com/dp/B0BTYQZP78 (relevé 2026-10-29, ASIN parent B0BTYNVQ34)
- Prix affiché depuis la Belgique : EUR16.16 · frais d’envoi et d’import : EUR 15.43 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 16.16 AmazonGlobal Shipping EUR 12.42 Estimated Import Charges EUR 3.01 
- Note : 4.7 out of 5 stars · (5,854) notes · répartition 5★→1★ : 83%, 10%, 4%, 1%, 2%
- Badge mensuel sur la fiche : 10K+ bought in past month · enfants vus en recherche : B0BTYQZP78 10000, B0BTYNWR5T 800, B0BTYPCKL4 400
- Best Sellers Rank : Best Sellers Rank: #636 in Pet Supplies (See Top 100 in Pet Supplies) #2 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Cat Dog Carriers Soft-Sided Pet Carrier Large Cats for Medium Big Cat Small Dog Puppy up to 16lbs TSA Airline Approved Animal Collapsible Cat Carrier Carriers Travel Carrier Cat Bag (17x11x11)

**About this item (mot à mot, dans l’ordre)**

1. [PRODUCT DIMENSIONS] Pet travel carrier size : 17x11x11 inches, recommended up to 15 lb pets, it is suitable for large, medium cats and small dogs. Please don't choose your airline cat carrying case based on weight, please refer to your pet's length and height when choosing a pet carrier size.
2. [AIRLINE APPROVED] This cat carrier is designed with airline approved, it can fit comfortably under most flight seats, we can take our pets wherever we want. Dog travel carrier offers two attachment loop handles that can be used as a dual harness or as a luggage strap for balanced carry and secure transport.
3. [EXCELLENT MATERIAL] Collapsible cat carrier is made of polyester fabric, supported by a steel ring, washable, wear-resistant and durable. The three sides and the top of this pet carrier are nylon mesh, scratch-resistant and not easy to damage, it can not only check your pet in real time, but also ensure enough air circulation.
4. [SAFE AND COMFORTABLE] Dog travel bag has metal zippers on the top and side entrances, durable and not easy to deform, it allows your pets to enter and exit easily. The cat carrying case is equipped with an anti-escape safety buckle, which can effectively prevent pets from accidentally falling. It is suitable for car rides and vet rides.
5. [PORTABLE AND FOLDABLE] Pet travel carrier comes with a detachable and hand washable wool pet bed, it can provide a comfortable sleeping space for your traveling pet. The cat travel case comes with an adjustable shoulder strap and handle for easy portability. When not in use, you can fold it up for storage.

**Galerie (1 images)** — planche : `planches/com-03-top-tasta.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC_CHAT + COULEURS | — | oui : chaton tête dehors par le dessus ; frise des 6 coloris, chats sur chacun | aucune | — | blanc | seule image de cet enfant (vert 17x11x11, 10K+/mois) |

**Vidéo** : oui — compteur affiché « 12 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « Soft surface carrier suitable for dogs and fat cats » (01:43) — vignette : femme (visage visible) qui déplie le sac dans une cuisine : démo / déballage

**A+** : Carrousel premium plein cadre : A1 « PORTABLE OUTDOOR PET BAG » (femme, chats, chiens, pique-nique) ; A2 « ULTRA STABLE AIRLINE CERTIFICATION » (avion) ; A3 carrousel (portages, « PLEASE MEASURE YOUR PET BEFORE PURCHASE » tableau 3 tailles, maille) ; A4 vétérinaire (femme) + chat ; A5 pique-nique 2 femmes. Brand story : logo, cartes produits, photos type client (sac à dos, chien, chat).

- [Product description / From the manufacturer · module 1] texte HTML : — · texte dans l’image (OCR) : PORTABLE OUTDOOR PET BAG / Comfortable and breathable, TSA airline certified / Safety / Rugged / fff / Breathable / Aviation Approved
- [Product description / From the manufacturer · module 2] texte HTML : — · texte dans l’image (OCR) : ULTRA STABLE AIRLINE / CERTIFICATION / Airline Approved Pet Carrier
- [Product description / From the manufacturer · module 3] texte HTML : Previous page Next page · texte dans l’image (OCR) : Handheld / MULTIPLE CARRYING OPTIONS / Shoulder carry / Secure to luggage / Vehicle mounted security // PLEASE MEASURE YOUR PET BEFORE PURCHASE / LARGE / MEDIUM / SMALL / 13in / 10in / 11in / 15in / 10in / MAXIMUM PET SIZE / Maximum pet / length / 14in / Maximum pet / width / 9in / Maximum pet / height / 9in / 17in / 11in / MAXIMUM PET SIZE / Maxim
- [Product description / From the manufacturer · module 4] texte HTML : — · texte dans l’image (OCR) : ULTRA SCRATCH AND ABRASION / RESISTANT MATERIAL / Made of anti-scratch and wear-resistant / polyester fabric with strong and durable / nylon mesh. Strong and durable. / Not easy to deform / Scratch-resistant fabric
- [Product description / From the manufacturer · module 5] texte HTML : — · texte dans l’image (OCR) : MAKE TRAVELING MORE / COMFORTABLE FOR YOUR PET
- [From the brand · module 1] texte HTML : — · texte dans l’image (OCR) : Toptasta® / EXPLORE MORE ON TOP TASTA / Innovate Design,Inspired Manufacturing / You will find the favourites!!!
- [From the brand · module 2] produits liés de la marque (cartes / tableau) — Pet Carrier Backpack Visit the Store
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — Best Pet Carrier Softsided Visit the Store
- [From the brand · module 4] texte HTML : Sturdy and Spacious Perfect pet carrier backpack for transporting small cats dogs on a trip.
- [From the brand · module 5] texte HTML : Safety Leash Hook Secure your pet with attached leash hook ensure completely safe on a car or vet trips.
- [From the brand · module 6] texte HTML : Top opening cat carrier Top load open and 2 sides mesh door entry,solid fleece base insert provide comfy rooms for cat resting.
- [From the brand · module 7] texte HTML : Recommend Product Pet carrier backpack with clear view bubble window.You pet will love it and feel comfortable in it.

**Customers say (mot à mot)** : Customers love this pet carrier for its spacious design that comfortably accommodates full-grown cats and provides enough room for them to move around or sleep. They appreciate its portability for vet trips and short travel, and find it easy to put pets in and out, with one customer noting the cute little wool mat adds comfort during transport. The appearance receives positive feedback, with customers describing it as very pretty and like the picture, while the zipper quality receives mixed reviews, with some praising the multiple entrances while others report issues with the zippers.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 683 | 647 | 36 |
| portability | 138 | 130 | 8 |
| comfort | 136 | 129 | 7 |
| appearance | 131 | 122 | 9 |
| ease of use | 129 | 119 | 10 |
| spacious | 106 | 89 | 17 |
| size | 270 | 177 | 93 |
| zipper quality | 122 | 77 | 45 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (683 mentions, +647 / -36) | Well made but also lightweight and easy to carry. It pops up and just zips together. I like the top access but it’s nice have both ends open also.... | — | — | — |
| portability (138 mentions, +130 / -8) | Well made but also lightweight and easy to carry. It pops up and just zips together. I like the top access but it’s nice have both ends open also.... | — | — | — |
| comfort (136 mentions, +129 / -7) | ...It is so easy to get the kitties inside. They are comfortable once that are inside because they can see through the mesh sides while still feeling... | — | — | — |
| appearance (131 mentions, +122 / -9) | Cute and easy to out together. I would not get this if you have a large cat. I thought the zipper was broken at forst but it seemed to fix fine.... | — | — | I thought the zipper was broken at forst but it seemed to fix fine.... |
| ease of use (129 mentions, +119 / -10) | ...It's slightly larger than I expected, which is good, it's easy to assemble, and very good quality. Good value! I recommend it highly! | — | — | — |
| spacious (106 mentions, +89 / -17) | ...This is roomy and perfect for my 15 lb cat. Sturdy and I like the various openings (although more chances for my cat to escape if she found a way).... | — | 15 lb | Sturdy and I like the various openings (although more chances for my cat to escape if she found a way).... |
| size (270 mentions, +177 / -93) | Love this carrier! Perfect size, great price! I especially love that when it's not in use it folds down flat for easy storage! Highly recommend! | — | — | — |
| zipper quality (122 mentions, +77 / -45) | ...She naps and stays there comfortably. Zipper quality is good and it’s enough room for our 4 lb morkie. | — | 4 lb, morkie | — |

---

## com-03b-top-tasta-rose — Top tasta — B0BTYNWR5T (même annonce que #3, enfant rose 17x11x11 (800+/mois) : galerie complète de l’annonce)

- URL : https://www.amazon.com/dp/B0BTYNWR5T (relevé 2026-10-29, ASIN parent B0BTYNVQ34)
- Prix affiché depuis la Belgique : EUR24.26 · frais d’envoi et d’import : EUR 15.43 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 24.26 AmazonGlobal Shipping EUR 12.42 Estimated Import Charges EUR 3.01 
- Note : 4.7 out of 5 stars · (5,854) notes · répartition 5★→1★ : 83%, 10%, 4%, 1%, 2%
- Badge mensuel sur la fiche : 800+ bought in past month · enfants vus en recherche : B0BTYQZP78 10000, B0BTYNWR5T 800, B0BTYPCKL4 400
- Best Sellers Rank : Best Sellers Rank: #636 in Pet Supplies (See Top 100 in Pet Supplies) #2 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Cat Carrying Case - Pet Carrier Airline Approved, Protable and Breathable Pet Travel Carrier Removable Fleece Pad, Collapsible Cat Carrier Dog Carrier for Medium Cats Small Cats Dogs (Medium, Pink)

**About this item (mot à mot, dans l’ordre)**

1. 【PRODUCT DIMENSIONS】: Pet travel carrier size : 17x11x11 inches, recommended up to 15 lb pets, it is suitable for large, medium cats and small dogs. Please don't choose your airline cat carrying case based on weight—please refer to your pet's length and height when choosing a pet carrier size.
2. 【AIRLINE APPROVED】: This cat carrier is designed with airline approved, it can fit comfortably under most flight seats, we can take our pets wherever we want. Dog travel carrier offers two attachment loop handles that can be used as a dual harness or as a luggage strap for balanced carry and secure transport.
3. 【EXCELLENT MATERIAL】: Collapsible cat carrier is made of polyester fabric, supported by a steel ring, washable, wear-resistant and durable. The three sides and the top of this pet carrier are nylon mesh, scratch-resistant and not easy to damage, it can not only check your pet in real time, but also ensure enough air circulation.
4. 【SAFE AND COMFORTABLE】: Dog travel bag has metal zippers on the top and side entrances, durable and not easy to deform, it allows your pets to enter and exit easily. The cat carrying case is equipped with an anti-escape safety buckle, which can effectively prevent pets from accidentally falling. It is suitable for car rides and vet rides.
5. 【PORTABLE AND FOLDABLE】: Pet travel carrier comes with a detachable and hand washable wool pet bed, it can provide a comfortable sleeping space for your traveling pet. The cat travel case comes with an adjustable shoulder strap and handle for easy portability. When not in use, you can fold it up for storage.

**Galerie (8 images)** — planche : `planches/com-03b-top-tasta-rose.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC_CHAT + COULEURS | — | oui : chaton tête dehors par le dessus ; frise des coloris | aucune | — | blanc |  |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT + PLIAGE | For pets up to 25 lbs / 17inch / 11.4inch / 11.4inch / M / MAXIMUM PET WEIGHT 25 LBS / MAXIMUM PET LENGTH 15 IN / MAXIMUM PET HEIGHT 9 IN / Foldable | silhouette de chat | aucune | — | blanc | annonce 25 lbs ici, 15 lbs dans les bullets, 16 lbs dans le titre |
| 3 | PT02 | PACK_BLANC_CHAT | — | oui : 2 chats couchés dedans (vues de bout, porte ouverte) | aucune | — | blanc / aplat rose |  |
| 4 | PT03 | DETAIL + OUVERTURES | Three-layer comfort mat and all-round opening / board / Foam layer / Wool mat | oui : chaton dans le sac ouvert de partout | aucune | — | blanc | tapis 3 couches |
| 5 | PT04 | CARACTERISTIQUES | Double opening latch / Waterproof / nylon material / Breathable anti-scratch mesh / Robust ABS hook / Internal safety belt / Padded shoulder strap | non | aucune | — | blanc / aplat rose |  |
| 6 | PT05 | AVION + USAGE | Transport box approved by the airline / It can be fixed on the suitcase and you can travel anywhere | non | femme (silhouette tirant une valise) | non | aéroport (bac du contrôle de sûreté) | USAGE = valise |
| 7 | PT06 | USAGE | Drive safely for you and your pet / FASTEN YOUR BELT / SAFETY OLD SAFETY FL / 4 STEPS OF SAFETY / Place the carrier on the front seat of the car / Fasten the seat belt and pull the seat belt from right to left / Press the seat belt into the buckle and tighten it to ensure safety / Double safety Put the shoulder belt on the head restraint and / tighten the shoulder belt to ensure safety | non | aucune | — | véhicule (voiture) | USAGE = voiture, mode d’emploi ceinture en 4 étapes |
| 8 | PT07 | PACK_BLANC_CHAT | — | chien (caniche) couché sur la porte avant | aucune | — | blanc | animal = chien |

**Vidéo** : oui — compteur affiché « 8 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « Soft surface carrier suitable for dogs and fat cats » (01:43) — vignette : même vidéo que l’enfant vert

**A+** : None


**Customers say (mot à mot)** : Customers love this pet carrier for its spacious design that comfortably accommodates full-grown cats and provides enough room for them to move around or sleep. They appreciate its portability for vet trips and short travel, and find it easy to put pets in and out, with one customer noting the cute little wool mat adds comfort during transport. The appearance receives positive feedback, with customers describing it as very pretty and like the picture, while the zipper quality receives mixed reviews, with some praising the multiple entrances while others report issues with the zippers.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 683 | 647 | 36 |
| portability | 138 | 130 | 8 |
| comfort | 136 | 129 | 7 |
| appearance | 131 | 122 | 9 |
| ease of use | 129 | 119 | 10 |
| spacious | 106 | 89 | 17 |
| size | 270 | 177 | 93 |
| zipper quality | 122 | 77 | 45 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (683 mentions, +647 / -36) | Well made but also lightweight and easy to carry. It pops up and just zips together. I like the top access but it’s nice have both ends open also.... | — | — | — |
| portability (138 mentions, +130 / -8) | Well made but also lightweight and easy to carry. It pops up and just zips together. I like the top access but it’s nice have both ends open also.... | — | — | — |
| comfort (136 mentions, +129 / -7) | ...It is so easy to get the kitties inside. They are comfortable once that are inside because they can see through the mesh sides while still feeling... | — | — | — |
| appearance (131 mentions, +122 / -9) | Cute and easy to out together. I would not get this if you have a large cat. I thought the zipper was broken at forst but it seemed to fix fine.... | — | — | I thought the zipper was broken at forst but it seemed to fix fine.... |
| ease of use (129 mentions, +119 / -10) | ...It's slightly larger than I expected, which is good, it's easy to assemble, and very good quality. Good value! I recommend it highly! | — | — | — |
| spacious (106 mentions, +89 / -17) | ...This is roomy and perfect for my 15 lb cat. Sturdy and I like the various openings (although more chances for my cat to escape if she found a way).... | — | 15 lb | Sturdy and I like the various openings (although more chances for my cat to escape if she found a way).... |
| size (270 mentions, +177 / -93) | Love this carrier! Perfect size, great price! I especially love that when it's not in use it folds down flat for easy storage! Highly recommend! | — | — | — |
| zipper quality (122 mentions, +77 / -45) | ...She naps and stays there comfortably. Zipper quality is good and it’s enough room for our 4 lb morkie. | — | 4 lb, morkie | — |

---

## com-04-henkelion — Henkelion — B07JZ31KX9

- URL : https://www.amazon.com/dp/B07JZ31KX9 (relevé 2026-10-29, ASIN parent B07JY6Z7YT)
- Prix affiché depuis la Belgique : EUR22.00 · frais d’envoi et d’import : EUR 18.95 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 22.00 AmazonGlobal Shipping EUR 15.94 Estimated Import Charges EUR 3.01 
- Note : 4.6 out of 5 stars · (53,377) notes · répartition 5★→1★ : 81%, 12%, 4%, 1%, 2%
- Badge mensuel sur la fiche : 6K+ bought in past month · enfants vus en recherche : B07JZ31KX9 6000, B07JZ3SRJP 2000
- Best Sellers Rank : Best Sellers Rank #944 in Pet Supplies (See Top 100 in Pet Supplies) #2 in Dog Soft-Sided Carriers #5 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Henkelion Cat Carriers Dog Carrier Pet Carrier For Small / Medium Cats Dogs Puppies (Up To 15lbs), TSA Airline Approved Small Dog Carrier Soft Sided, Collapsible Waterproof Travel Puppy Carrier - Grey

**About this item (mot à mot, dans l’ordre)**

1. AIRLINE APPROVED CARRIER - With airline-approved design, you can take your pet to go to everywhere. This pet carrier provides two connecting loop handles for balanced carrying as a dual seat belt or luggage strap to secure transport
2. SAFETY DESIGN - The adjustable shoulder strap help you hands-free carrying and makes it more safe and convenient pet carrier bag for your travel
3. DURABLE - This cat carrier is made of durable and lightweight polyester fabric. The four-side mesh will not only give a safe and comfortable travel for your pet, but also easy for you to check on your pet
4. PORTABLE & FOLDABLE - This dog carrier is easy to carry and store, which has a padded shoulder strap and handles
5. BOTH SIZES AND WEIGHTS - The mediun cat carrier is designed for small and medium pets within 15" x 9" x 9"(smaller than product) and 15 lbs. Please do not choose your carrier only based on weight. Reference your pets' length and height in selecting a carrier size.If carried on board, the maximum dimensions should not exceed 18IN*11IN*11IN.

**Galerie (9 images)** — planche : `planches/com-04-henkelion.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC + COULEURS | — | non | aucune | — | blanc | pastilles de 5 coloris sous le sac |
| 2 | PT01 | OUVERTURES + DETAIL | 3-LAYER COZY MAT & ALL DIRECTION OPENINGS / -Woolen Mat / Foam Layer / - Wooden Board | non | aucune | — | blanc / gris | tapis 3 couches en coupe |
| 3 | PT02 | CARACTERISTIQUES | ANTI-SCRATCH MESH / Breathable mesh provide wider view / DELUXE ZIPPERS / Ensure the safety of your pet / inside the carrier / COMFORTABLE MAT / Cozy wool mat, machine washable / STURDY ABS HOOKS / Support more weight and keep your pet / safe / 6 / SIDE POCKET / Convenient pocket for treats, toys and / food / SAFETY INSIDE LEASH / Secure your pet to make sure it is safe on / the way / PADDED SHOULDER STRAP / Adjustable shouler strap makes it easy to / carry | non | aucune | — | blanc | 7 atouts numérotés |
| 4 | PT03 | DIMENSIONS + TAILLE_CHAT | PLEASE CHECK PET SIZE BEFORE PURCHASE / Lenght / Height / 17in / 11in / 11in / M / MAXIMUM PET WEIGHT 15LBS / MAXIMUM PET LENGTH 15IN / MAXIMUM PET HEIGHT 9IN | chien (caniche) mesuré | aucune | — | blanc / gris |  |
| 5 | PT04 | AVION | — | oui : chat tigré visible à travers la maille | aucune | — | avion (rendu 3D) | sous le siège |
| 6 | PT05 | USAGE | — | chien (spitz blanc) tête dehors | aucune | — | véhicule (voiture) | USAGE = voiture |
| 7 | PT06 | PORTE + USAGE | HELLO! / COMPANY IS THE MOST TENDER CONFESSION / It can be fixed on the suitcase and you can travel anywhere / See a doctor / beauty / bath / convenient to carry. | oui : chat dans le sac porté | femme | oui | montage (Paris, Londres) | USAGE = valise / voyage |
| 8 | PT07 | INTERIEUR_CHAT | A COMFORTABLE LITTLE HOME / Comfortable / breathable / spacious / healthy | chien (chiot) | enfant (fillette) | oui | intérieur | variante : animal = chiot, avec titre |
| 9 | PT08 | PACK_BLANC | — | non | aucune | — | blanc | porte ouverte, bandoulière détachée |

**Vidéo** : aucune vidéo vendeur dans la galerie.

**A+** : A1 bannière marque bleue (chat + sacs colorés) ; A2-A3 grilles 4 images (sous le siège d’avion, gros plans tapis, fermetures, crochets) avec texte HTML ; A4 « WASHING NOTES » + sac rempli de ballons ; A5 tableau des autres produits de la marque.

- [Product description / From the manufacturer · module 1] texte HTML : HENKELION AIRLINE APPROVED PET CARRIER SERIES AIRLINE APPROVED CARRIER With airline-approved design, you can take your pet to go to everywhere. This pet carrier provides two connecting loop handles for balanced carrying as a dual seat belt or luggage strap to secure transport. The adjustable shoulder strap help you hands-free carrying. CONVENIENT & SAFE Put the package on your suitcase directly, and your pet can move forward with you synchronousl · texte dans l’image (OCR) : HENKE SON / Airline Approved Pet Carrier
- [Product description / From the manufacturer · module 2] texte HTML : CUSTOMIZED DESIGN & MATERIAL Airline-Approved Design This pet carrier provides two connecting loop handles for balanced carrying as a dual seat belt or luggage strap to secure transport. Breathable Mesh Entrances The three-side entrance on sides, front and top will not only provide fresher air and wider view for your pet, but also easy to take care of your pet. Side Pocket The side pocket is convenient to store treats, toys, food and other travel
- [Product description / From the manufacturer · module 3] texte HTML : 3-Layer Cozy Mat Composed of woolen mat, foam layer and wooden board Deluxe Zippers Ensure the safety of your pet inside the carrier Safety Leash Secure your pet to make sure it is safe on the way Sturdy ABS Hooks Support more weight and keep your pet safe
- [Product description / From the manufacturer · module 4] texte HTML : WASHING NOTES Promptly wipe up any matter or liquid with a damp cloth or sponge. NOT machine washable PRODUCT DETAILS 1.Color Black / Grey / Pink / Blue / Purple / Green 2.Dimension Medium: 17" x 11" x 11"Large: 20" x 13" x 13"
- [Product description / From the manufacturer · module 5] produits liés de la marque (cartes / tableau) — Stainless Steel Cat Litter Box with Lid Cat Bubble Bag Backpack Carrier with Breathable Mesh Pet Carrier with Wheels Buying Options Buying Options Buying Option

**Customers say (mot à mot)** : Customers find the pet carrier spacious and well-suited for small to medium-sized animals, with one noting it's large enough for movement. The carrier is easy to carry through airports, fits perfectly under seats, and works well for trips to the vet. While some customers say it's built to last, others report it breaking easily. Customers consider it good value for money and appreciate its appearance, with one noting it looks like a quality gym bag.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| value for money | 864 | 738 | 126 |
| portability | 767 | 693 | 74 |
| appearance | 735 | 721 | 14 |
| fit | 647 | 510 | 137 |
| functionality | 617 | 555 | 62 |
| pet-friendly | 563 | 530 | 33 |
| size | 1164 | 814 | 350 |
| durability | 641 | 271 | 370 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| value for money (864 mentions, +738 / -126) | Perfect...exactly what I was looking for and at a great price. This is nice canvas material with good thickness. Should last for a very long time.... | — | — | — |
| portability (767 mentions, +693 / -74) | The bag is very sturdy and has a lot of openings. It is easy to carry. I also like that it is collapsible so I can save space when it's not in use.... | — | — | — |
| appearance (735 mentions, +721 / -14) | ...This travel carrier is perfect, nice and sturdy and has a million different zipper openings to allow you to gently stuff your pet in however they’re... | — | — | — |
| fit (647 mentions, +510 / -137) | ...Mind you Calvin is over 22 lbs , can you imagine!! This was the perfect fit for him, it was awesome and very well priced. | — | 22 lbs | — |
| functionality (617 mentions, +555 / -62) | Works great! I leave mine open in yhe room and my cat will hangout in it. This makes it less stressful when he has ti make trips to the vet. | véto, maison (cachette, sieste) | — | — |
| pet-friendly (563 mentions, +530 / -33) | Cat approved ! My cat loves it ! And this product is everything they show it to be | — | — | — |
| size (1164 mentions, +814 / -350) | Very good quality, my kitten loves it. It’s the perfect size for a kitten, cat, or very small dog. It’s sturdy when you hold it and doesn’t wobble. | — | kitten | It’s the perfect size for a kitten, cat, or very small dog. |
| durability (641 mentions, +271 / -370) | It's not true in size..way to small. It's poorly made..not durable..the airline delta ALMOST wouldn't allow it..but I practically begged them tk let... | avion | — | It's poorly made..not durable..the airline delta ALMOST wouldn't allow it..but I practically begged them tk let... |

---

## com-05-gapzer-large — GAPZER — B09MJ131L5

- URL : https://www.amazon.com/dp/B09MJ131L5 (relevé 2026-10-29, ASIN parent B0H2595DLF)
- Prix affiché depuis la Belgique : EUR26.95 · frais d’envoi et d’import : EUR 22.26 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 26.95 AmazonGlobal Shipping EUR 19.25 Estimated Import Charges EUR 3.01 
- Note : 4.5 out of 5 stars · (10,972) notes · répartition 5★→1★ : 78%, 10%, 5%, 2%, 5%
- Badge mensuel sur la fiche : 2K+ bought in past month · enfants vus en recherche : B09MJ131L5 2000, B09MHYPS9H 1000, B09MHZ2KR4 1000, B0F21KB6DN 700, B0F21MR6L9 500
- Best Sellers Rank : Best Sellers Rank: #1,129 in Pet Supplies (See Top 100 in Pet Supplies) #4 in Cat Soft-Sided Carriers
- Badges : —

**Titre (mot à mot)** : Pet Carrier for Large Cats up to 20lbs Soft-Sided Privacy Protection

**About this item (mot à mot, dans l’ordre)**

1. 【Dimensions】LARGE SIZE pet carrier for medium, large cats or small dogs, HIGHER AND WIDER than other carriers on market, Recommended max load of 20 lbs (9 kg). Measures: 18.1"L x 11.8"W x 11.8”H. Please don't choose the carrier only based on weight but also reference your pet's length and height.
2. 【Breathable and Private】GAPZER large cat carrier designed mesh all around to ensure normal circulation of air inside the box and easy for you to check on your pet. These roller blinds can be put down if your pet feels nervous.
3. 【Collapsible & Lightweight】The cat carrier can be folded into a pad to save your storage space and is easy to take out. Top and side entry.
4. 【Washable Liner】The large cat carrier is made from durable fabric-oxford material, and the faux lambskin liner which offers a cozy space for your pet can be removed entirely and machine-washed.
5. 【Multiple-Ways of Use】 Designed for two carrying ways-shoulder straps and handles will be adjusted as you need. Filled the soft cotton into the cat backpack shoulder strap, and increased the width on it, helping to reduce load and relieve fatigue.

**Galerie (9 images)** — planche : `planches/com-05-gapzer-large.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC | — | non | aucune | — | blanc |  |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT + PLIAGE | Fit perfectly for / your pet within / 20 lbs. / 11.8"/ / 30cm / 18"/46cm / 11.8"/ / 30cm / Please measure: / Lenght / 2.7'/7cm / Height / Please don't choose the carrier / only based on weight but also / reference your pet's length and height. | oui : chat roux debout, mesuré (photo) | aucune | — | blanc / gris | épaisseur pliée 2,7" |
| 3 | PT02 | DETAIL + COMPARAISON | MODIFY / Upgraded auto-lock / zippers. Prevent the / carrier from being / opened inside by / pets. ATTENTION: / smoother when you / vertically zip it up. / We changed the way / of storage at the top / window, conversion / from strap to velcro. / USED / NOW | non | mains seules | non | gris | avant/après : USED / NOW (fermetures, velcro) |
| 4 | PT03 | CARACTERISTIQUES + OUVERTURES | Mini Storage Bag / Safety Inside Leash / Wide Hand Straps / Padded Shoulder Strap / Summer Cooling Mat / Soft Wool Mat | non | aucune | — | blanc |  |
| 5 | PT04 | USAGE + AVION | Every airline has a specific set of rules and regulati / gAs, / please contact with airline before flying with your pet. / A large pet carrier / that doesn't fit for / most airlines' under- / seat dimensions. / You can take your / pet in your car, / the adjustable / straps fit most / cars, vans & SUVs. | chien (caniche) en voiture | aucune | — | avion + véhicule | avoue « ne rentre pas sous la plupart des sièges » |
| 6 | PT05 | USAGE | — | oui : chat couché dedans + chaton dehors | homme (corps) | non | extérieur (pique-nique) | USAGE = pique-nique |
| 7 | PT06 | PORTE | The Pet Carrier Is Convenient to Carry, / You Can Travel Anywhere | chien (caniche) | homme (corps, mains) | non | intérieur + extérieur | 4 vignettes |
| 8 | PT07 | USAGE | — | non | femme (jambes, tablette) | non | aéroport (salle d’attente) | USAGE = aéroport |
| 9 | PT08 | USAGE | — | chien (caniche) tête dehors | mains seules | non | véhicule (voiture) | USAGE = voiture |

**Vidéo** : oui — compteur affiché « 17 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « GAPZER large pet carrier » (00:59) — vignette : sac bleu sur fond blanc, titre « Soft-Sided Pet Travel Carrier » : démo produit
- « GAPZER Pet Carrier for Cats or Small Dogs » (00:36) — vignette : sac gris sur fond blanc : démo produit

**A+** : A1 bannière lifestyle (sac rose, chien, herbe) ; A2 fermetures + pliage + chat qui entre ; A3 « ABOUT SIZE » très textuel ; A4 « What You Will Get » (contenu) ; A5 « MULTIPLE WAYS TO CARRY » (femmes en ville, sous le siège, voiture) ; A6 « Large Space Move Freely » (chats) ; brand story = pièce de vie + cartes produits.

- [Product description / From the manufacturer · module 1] texte HTML : This cat carrier must be a great mate for outdoor use, such as hiking or traveling with pets. They will have enough space to lay down, stand up, switch positions, and feel less trapped. · texte dans l’image (OCR) : GAPZER / Pet Travel Carrier- / GAPZER
- [Product description / From the manufacturer · module 2] texte HTML : UPGRADED AUTO-LOCK ZIPPER AND VELCRO To prevent the carrier from being opened inside by pets, we change the zippers into auto lock zippers. If you feel zippers get stuck, try to make level the edges first and vertically zip it up. And top of the window conversion from strap to velcro now. FOLDABLE DESIGN AND BREATHABLE MESH WINDOWS The pet carrying backpack can be folded into a pad to save your storage space. And multiple mesh windows for better 
- [Product description / From the manufacturer · module 3] texte HTML : — · texte dans l’image (OCR) : ABOUT SIZE / • LARGE SIZE pet carrier for medium cats, large cats or small dogs up to 20 Ibs (9 kg) / • Please do not choose your carrier only based on weight. / • Please reterence your pet's length and height in selecting a carrier size. / • Please note: It is NOT suitable for Southwest Airlines, the maximum pet cage size allowed / by Southwest Ai
- [Product description / From the manufacturer · module 4] texte HTML : — · texte dans l’image (OCR) : What You WIll Get / •LARGE SIZE Pet Travel Carrierx1 / •Shoulder Strap×1 / • Double Sided Faux Lambskin Linerx1 / Care For Your Pets With 360° And Protect Privacy / Mesh windows around the bag, you can check on your pet anytime. If your pet feels / nervous, just put the roller blinds down, that your pet can enjoy their time and protect / his/her pr
- [Product description / From the manufacturer · module 5] texte HTML : MULTIPLE WAYS TO CARRY Hand Carry Hands-Free over Shoulder Under The Seat In The Car
- [Product description / From the manufacturer · module 6] texte HTML : Larger Size pet carrier for medium cats, large cats or small dogs up to 20 lbs · texte dans l’image (OCR) : Large Space Move Freely
- [Product description / From the manufacturer · module 7] produits liés de la marque (cartes / tableau) — NEW MODEL VENTILATED HIGH QUALITY HOT-SELLING HEAVY-DUTY STYLISH Add to Cart Add to Cart Buying Options Buying Options Add to Cart Add to Cart Customer Reviews 
- [From the brand · module 1] texte HTML : —
- [From the brand · module 2] produits liés de la marque (cartes / tableau) — best choice for your pets
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — best choice for your pets
- [From the brand · module 4] produits liés de la marque (cartes / tableau) — best choice for your pets

**Customers say (mot à mot)** : Customers find the pet carrier to be of excellent quality, spacious, and easy to unfold and assemble, with their cats loving it. Moreover, the carrier fits well, accommodating large cats like Thanos, and customers consider it worth the price. However, the zipper quality receives mixed feedback - while some find the zippers nice, others report them being finicky and getting stuck easily. Additionally, durability is a concern as customers report the carrier tearing through the mesh.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 1225 | 1046 | 179 |
| size | 858 | 699 | 159 |
| value for money | 317 | 247 | 70 |
| pet preference | 292 | 286 | 6 |
| ease of use | 289 | 238 | 51 |
| fit | 278 | 232 | 46 |
| zipper quality | 375 | 113 | 262 |
| durability | 356 | 102 | 254 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (1225 mentions, +1046 / -179) | ...When I received it, it seemed of Good quality only to find out it's NOT!....The first time I go to use it, My kitty busted open the zipper and... | — | — | — |
| size (858 mentions, +699 / -159) | ...Great size for a Tabby! Roomy and comfy. Comes with nice padding. Overall tho, this handy cat carrier will do just that: come in handy!! | — | tabby | — |
| value for money (317 mentions, +247 / -70) | ...Was a really good purchase for him, great value and I highly recommend it. I plan on getting another one it when I get my boy a friend. | — | — | — |
| pet preference (292 mentions, +286 / -6) | Simple to assemble, just zip it up. Sturdy pet carrier. My cat LOVES it, the bed mat is soft yet sturdy, looks easy to clean, the bag strap makes it... | — | — | — |
| ease of use (289 mentions, +238 / -51) | ...Great quality. Easy to use and folds up for storage. Love the shoulder strap. Can carry one cat on each shoulder. Makes vet visits alot easier.... | véto, avion | — | — |
| fit (278 mentions, +232 / -46) | We needed new carrier for Monster and this was a perfect fit. He lays in it to sleep as well. It’s sturdy and light weighted. Very well made.... | — | — | — |
| zipper quality (375 mentions, +113 / -262) | ...8lb kitten it and the strap broke and zipper broke making me almost drop him. I don’t recommend. | — | 8 lb, kitten | ...8lb kitten it and the strap broke and zipper broke making me almost drop him. |
| durability (356 mentions, +102 / -254) | Strap broke the first time I used it with a cat under the weight limit. | — | — | Strap broke the first time I used it with a cat under the weight limit. |

---

## com-06-gapzer-18x11x11 — GAPZER — B0FHTKPPXJ

- URL : https://www.amazon.com/dp/B0FHTKPPXJ (relevé 2026-10-29, ASIN parent B0H1LR32Q5)
- Prix affiché depuis la Belgique : EUR26.06 · frais d’envoi et d’import : EUR 19.71 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 26.06 AmazonGlobal Shipping EUR 16.70 Estimated Import Charges EUR 3.01 
- Note : 4.6 out of 5 stars · (1,071) notes · répartition 5★→1★ : 79%, 10%, 5%, 2%, 4%
- Badge mensuel sur la fiche : 1K+ bought in past month · enfants vus en recherche : B0FHTKPPXJ 1000, B0F8VDMKJP 1000, B0F8VBCG4H 800, B0FHV6CDM6 300
- Best Sellers Rank : Best Sellers Rank: #2,668 in Pet Supplies (See Top 100 in Pet Supplies) #6 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Cat Carrier 18"x11"x11" TSA Approved Ventilated Pet Air Travel Cage

**About this item (mot à mot, dans l’ordre)**

1. Spacious Soft-Sided Pet Carrier - 18x11x11 inch crate comfortably fits medium size pets, such as cats weighing 15-25 lbs or 10 pounds small dogs like Yorkies & Shih Tzus with room to stretch
2. Escape-Resistant - Self-locking zipper sliders prevent clever kitties from opening this animal carrying bag from the inside while traveling. Reinforced 600D oxford fabric prevents anxious cats or little dogs from claw damage
3. 360° Ventilation & Dual-Entry - Four-sided mesh ensure constant airflow during transport, while the wide top opening and side door facilitate stress-free transfers and quick check-ins for rabbits and puppies
4. Stress-Free Travel Ready Bag - Adjustable, detachable shoulder strap allows for hands-free carrying for doggies during airports trips or vet visits. Collapsible case can be stored flat for convenient storage
5. Car-Safe Cage & Convertible Storage - Unzip side panels to thread seatbelts or luggage handle sleeve, ensuring the safely of your Chihuahuas. Zip closed to convert into compact storage pockets for doggy toys or poodle treats
6. Sturdy, Collapse-Proof Structure - Rigid frame supports pets sitting on top of this kennel – no sagging even with 10lb Pomeranians or Maltese exploring
7. All-Season Reversible Cushion - Plush fleece comforts kittens in winter; cooling side soothes puppies in summer. Removable cover withstands animal accidents with machine washing

**Galerie (9 images)** — planche : `planches/com-06-gapzer-18x11x11.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC | — | non | aucune | — | blanc | porte avant ouverte |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT | Please measure your pet before order / 11" / 18" / 11" / Cats< 25 lbs / Dogs<10 lbs / Pomeranian Yorkie Chihuahua Bichon Shorthair Rabbit | photos de races (chats, chiens, lapin) | aucune | — | blanc |  |
| 3 | PT02 | DETAIL | Adequate / VENTILATION / Breathable Mesh on 5 Sides | non | aucune | — | intérieur (salon) | ventilation, flèches d’air |
| 4 | PT03 | DETAIL | STURDY sTrucTurE / UPGRATED / 600D Oxford / Reinforced / Rrigid frame withstands pets perching on top without sagging | oui : ragdoll posé sur le dessus + couché dedans | aucune | — | blanc | structure anti-affaissement, tissu 600D |
| 5 | PT04 | OUVERTURES | EASY TOP LOADIONG / designed for stress-free pet transfer / removable & machine-washable cover | oui : ragdoll vu par l’ouverture du dessus | aucune | — | blanc | chargement par le dessus |
| 6 | PT05 | USAGE + DETAIL | TRAVEL READY / Unzip side panels to be a / luggage handle sleeve / Zip closed to be a / storage pocket | non | aucune | — | blanc | USAGE = valise (fourreau de poignée) |
| 7 | PT06 | PORTE | EASY ON THE GO / Detachable Shoulder Strap | oui : chat visible dans le sac | femme | oui | extérieur (forêt) |  |
| 8 | PT07 | USAGE | SAFE CAR DIDES / built-in tether for extra safety | oui : ragdoll tête dehors | aucune (main en vignette) | — | véhicule (voiture) | USAGE = voiture, attache intérieure |
| 9 | PT08 | PACK_BLANC_CHAT | — | oui : ragdoll tête dehors, patte levée | aucune | — | blanc |  |

**Vidéo** : oui — compteur affiché « 7 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « 18x11x11 Delta, United, American Airline approved TSA » (00:15) — vignette : femme (visage visible) à l’aéroport, valise + sac, avion derrière : usage avion

**A+** : 6 images plein cadre sans texte HTML : chat à la fenêtre d’une voiture « TRAVEL COMFORTABLY WITH EASE / 18 X 11 X 11 INCHES », femme à l’aéroport, femme au volant avec le sac sur le siège, textures « UPGRATED 600D OXFORD » et « AN-TI STRETCH MESHS », sac ceinturé en voiture.

- [Product description / From the manufacturer · module 1] texte HTML : — · texte dans l’image (OCR) : A GAPZER / TRAVEL COMFORTABLY / WITH EASE / 18 X 11 X 11 INCHES / Top Load / Soft Pet Travel Bag
- [Product description / From the manufacturer · module 2] texte HTML : —
- [Product description / From the manufacturer · module 3] texte HTML : —
- [Product description / From the manufacturer · module 4] texte HTML : — · texte dans l’image (OCR) : UPGRATED 600D OXFORD
- [Product description / From the manufacturer · module 5] texte HTML : — · texte dans l’image (OCR) : AN-TI STRETCH MESHS
- [Product description / From the manufacturer · module 6] texte HTML : —
- [From the brand · module 1] texte HTML : —
- [From the brand · module 2] produits liés de la marque (cartes / tableau) — best choice for your pets
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — best choice for your pets
- [From the brand · module 4] produits liés de la marque (cartes / tableau) — best choice for your pets

**Customers say (mot à mot)** : Customers find the pet carrier to be of great quality and appreciate its perfect size for both large cats and small dogs. The carrier is sturdy, with one customer noting it should last 10 years of heavy use, and they consider it a great buy for the money. Customers find it easy to use, particularly for getting big cats inside, and appreciate its functionality for vet visits. The zipper quality receives mixed feedback, with some customers praising the recessed and protected design while others report issues with movement.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 179 | 158 | 21 |
| size | 151 | 110 | 41 |
| sturdiness | 84 | 65 | 19 |
| value for money | 51 | 44 | 7 |
| ease of use | 42 | 38 | 4 |
| functionality | 42 | 38 | 4 |
| comfort | 36 | 33 | 3 |
| zipper quality | 50 | 27 | 23 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (179 mentions, +158 / -21) | Easy to put together Sturdy and well made. Haven't used it yet to see if our cat likes it. | — | — | — |
| size (151 mentions, +110 / -41) | Really nice carrier and at a good price. It's roomy, lots of ventilation and the bottom is hard, so it's sturdy when carrying.... | — | — | — |
| sturdiness (84 mentions, +65 / -19) | ...It was sturdy and well built, easy to travel with since it breaks down quickly. I also like that you can seatbelt the pet carrier into your car.... | voiture | — | — |
| value for money (51 mentions, +44 / -7) | Really nice carrier and at a good price. It's roomy, lots of ventilation and the bottom is hard, so it's sturdy when carrying.... | — | — | — |
| ease of use (42 mentions, +38 / -4) | ...It was easy to get my cat in. It’s light. I would highly recommend. | — | — | — |
| functionality (42 mentions, +38 / -4) | Exactly what we needed for our Yorkie puppy. Size good, arrived next day after we ordered. Thanks | — | puppy, yorkie | — |
| comfort (36 mentions, +33 / -3) | ...This walker fits perfectly and is durable and comfortable. I just love the freedom it has returned to me and my pets. | — | — | — |
| zipper quality (50 mentions, +27 / -23) | ...The carrier feels sturdy and well-made, and the zippers are secure.... | — | — | — |

---

## com-07-texsens — Texsens — B07KHPLFMS

- URL : https://www.amazon.com/dp/B07KHPLFMS (relevé 2026-10-29, ASIN parent B0BP2CM998)
- Prix affiché depuis la Belgique : EUR25.16 · frais d’envoi et d’import : EUR 18.95 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 25.16 AmazonGlobal Shipping EUR 15.94 Estimated Import Charges EUR 3.01 
- Note : 4.6 out of 5 stars · (12,535) notes · répartition 5★→1★ : 80%, 12%, 5%, 1%, 2%
- Badge mensuel sur la fiche : 3K+ bought in past month · enfants vus en recherche : B07KHPLFMS 3000
- Best Sellers Rank : Best Sellers Rank: #2,482 in Pet Supplies (See Top 100 in Pet Supplies) #1 in Dog Carrier Backpacks
- Badges : Amazon's Choice

**Titre (mot à mot)** : Texsens Innovative Traveler Bubble Backpack Pet Carriers for Cats and Dogs (Black)

**About this item (mot à mot, dans l’ordre)**

1. Pet Backpack Dimensions: 12.6" L x 11.4" W x 16.5" H. Perfect for dogs up to 15-pounds, or cats up to 18-pounds. Easily fits cats, small dogs, and most other small/medium-sized pets! Please make sure your pet sits within 14.5 inches overall height and 12 inches wide
2. Breathable & Perspective: Three side was made of PVC mesh for the carriers. Well ventilated design for optimal airflow and checking on pet
3. Reduce shoulder weight: This cat carrier backpack comes with chest buckles which helps to reduce the burden and keeps the shoulder straps from slipping while pet moving
4. Keep your pet comfortable: Removable cosy mat for easier cleaning and let your pet enjoy it inside
5. Last Long Using and Easy Storage: Our premium pet carrier is quite scratch-resistant and sturdy for long lasting use. You can also rest assured that it is strong enough to stand up to the scratches or gnawing of your pets

**Galerie (9 images)** — planche : `planches/com-07-texsens.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC | — | non | aucune | — | blanc | pictos de flux d’air (feuilles, flèches) |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT | Make sure your pet sits within 14.5 inches overall height and 12 inches wide! Overall less than 15lbs / 16.5inches / 14.5inches / 11.4inches / 12.6inches / 12inches / 1.25inches | chien (photo) | aucune | — | blanc |  |
| 3 | PT02 | USAGE + AVION | By Plane / Our pet backpack is airline approved by / MOST airlines. Please check with your / airline before departure. / By Car / Seat belt buckle helps to fix in the / car seat. / By Travel / Set on the trolley case. | non | aucune | — | avion / voiture / valise (photos) | USAGE = avion, voiture, valise |
| 4 | PT03 | CARACTERISTIQUES | Safety lock / Reflective strip / Washable pad / Foldable / Adjustable strap / Side Pockets | non | aucune | — | blanc |  |
| 5 | PT04 | PORTE | — | oui : chat persan blanc regarde par la bulle | homme (de dos) | non | blanc |  |
| 6 | PT05 | USAGE | — | chien + chats | femmes (de dos ou visage coupé) | non | extérieur (rue, parc, vélo) | USAGE = balade, vélo |
| 7 | PT06 | COULEURS | — | non | aucune | — | blanc | 5 coloris |
| 8 | PT07 | PACK_BLANC_CHAT | GRID KNAPSACK | oui : 2 chats, un tête dehors | aucune | — | blanc |  |
| 9 | PT08 | PLIAGE | positive / side / fold / back | non | aucune | — | blanc | vues face / côté / plié / dos |

**Vidéo** : oui — compteur affiché « 18 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « Texsens PetBackpack for Hiking » (00:10) — vignette : femme de dos en randonnée dans une prairie
- « Texsens Cat Backpack Carrier » (00:16) — vignette : chat vu de dos dans une voiture
- « Texsens Breathable Pet Backpack Carrier » (00:59) — vignette : femme (visage visible) dans un parc qui tient le sac à dos

**A+** : Logo + texte « About Texsens » ; « TEXSENS CAN DO IT / GIVE YOUR PETS A WINDOW TO THE WORLD » ; « Kitty and Puppy’s Winter Diary » (neige) ; grille « 180° Viewing » (chiens, chat, femme de dos) ; homme de dos ; tableau comparatif des sacs de la marque. Brand story = promo de Noël « UP TO 30% OFF » et produits chauffants.

- [Product description / From the manufacturer · module 1] texte HTML : — · texte dans l’image (OCR) : Texsens
- [Product description / From the manufacturer · module 2] texte HTML : About Texsens Texsens is a brand with the mission of continuously creating the freshness of our lives, we focus on developing products with differentiated features that can bring high-quality experience to customers.
- [Product description / From the manufacturer · module 3] texte HTML : — · texte dans l’image (OCR) : Texsens® / CAN DO IT / GIVE YOUR PETS A / WINDOW / TO THE / WORLD / THEY ALSO WANT TO / ENJOU THE SCENERY / AND / INTERACT WITH / THE OUTSIDE WORLD.
- [Product description / From the manufacturer · module 4] texte HTML : Kitty and Puppy's Winter Diary Going out - let them play and explore in this coming winter ice world.
- [Product description / From the manufacturer · module 5] texte HTML : 180° Viewing Easily fits most small, medium sized dogs and cats, like Chihuahua, Pomeranian, Corgi, Poodle, Schnauzer, Maltese, Papillon, Beagle and more puppies weighing up to 15lbs. Let your pet have a wider view and enjoy the trip with you Skylight Window The dog backpack carrier has three entrances which make it possible for your pet to stick his head out. You can feed your dog or play with him without putting the carrier bag down. The top pa
- [Product description / From the manufacturer · module 6] texte HTML : —
- [Product description / From the manufacturer · module 7] produits liés de la marque (cartes / tableau) — Texsens Pet Backpack Carrier(PVC Mesh) Texsens Pet Backpack with Window Blind(Pink) Texsens Pet Expandable Backpack for Cats Dogs Puppies Kittes(Orange) Texsens
- [From the brand · module 1] texte HTML : — · texte dans l’image (OCR) : HOLDAY / Shopping Season / 30%
- [From the brand · module 2] texte HTML : —
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — Pet Gift Guide! Visit the Store
- [From the brand · module 4] produits liés de la marque (cartes / tableau) — Warmth for All Paws. Visit the Store
- [From the brand · module 5] texte HTML : — · texte dans l’image (OCR) : Sungro
- [From the brand · module 6] texte HTML : —
- [From the brand · module 7] texte HTML : —
- [From the brand · module 8] texte HTML : —
- [From the brand · module 9] texte HTML : Rain or shine, winter or summer, your furry friends deserve to be comfy! At Texsens, we specialize in creating products that bring comfort and convenience to your pet's life—whether indoors, outdoors, or on the go. From dogs and cats to birds and small animals, we offer unique solutions tailored to each one. Helping pet lovers take better care of their companions is what drives us every day. · texte dans l’image (OCR) : Texsens

**Customers say (mot à mot)** : Customers find the pet carrier well-made and appreciate its size, being good for both cats and small dogs, with plenty of room for pets. The carrier fits comfortably on the back and under the seat, making it easy to transport pets anywhere, and customers consider it good value for the price. They find it easy to use, with pets easily getting in and out, and appreciate its lightweight design. The zipper quality receives mixed reviews, with some customers finding the zippers nice while others report issues with them not staying closed.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 1486 | 1398 | 88 |
| size | 658 | 518 | 140 |
| fit | 349 | 279 | 70 |
| portability | 349 | 330 | 19 |
| value for money | 315 | 284 | 31 |
| ease of use | 238 | 217 | 21 |
| weight | 194 | 169 | 25 |
| zipper quality | 200 | 112 | 88 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (1486 mentions, +1398 / -88) | ...I haven’t used it yet but so far, love it! The straps have clips so I attached a poop bag holder to one and the two side pockets are large.... | — | — | — |
| size (658 mentions, +518 / -140) | ...If that didn't happen, I would have rated it a 5 because it's nice and roomy, breathable, and sturdy enough that she can move around without it... | déménagement | — | — |
| fit (349 mentions, +279 / -70) | ...He loves walks but can’t go as long or as far as our other dogs. Perfect fit for hubby and doggie. | balade/rando/vélo | — | — |
| portability (349 mentions, +330 / -19) | Fits my 14 lb cat. Easy to carry, sturdy enough to handle the bus or on my back while biking. Side and top opening options are convenient. | train/bus, balade/rando/vélo | 14 lb | — |
| value for money (315 mentions, +284 / -31) | My daughter purchased this item to take our cat on walks. Great purchase. Our cat loves going in the backpack and sleeps in there on her own.... | balade/rando/vélo, maison (cachette, sieste) | — | — |
| ease of use (238 mentions, +217 / -21) | WE LOVE (We meaning Gwennie and myself) because it’s comfortable, easy to use, she’s happy ~ she knows when I say we’re going on a walk she’s ready... | balade/rando/vélo | — | — |
| weight (194 mentions, +169 / -25) | ...The backpack is lightweight and folds nearly flat, but has a solid bottom, and the mesh keeps him from overheating. It's comfortable on my shoulders.... | — | — | — |
| zipper quality (200 mentions, +112 / -88) | This backpack is easy to zip together , and light weight also easy to clean . I wish they would use better zippers but for 21.00 it's great | — | — | I wish they would use better zippers but for 21.00 it's great |

---

## com-08-morpilot — Morpilot — B07MS8CD6N

- URL : https://www.amazon.com/dp/B07MS8CD6N (relevé 2026-10-29, ASIN parent B0858TKVCN)
- Prix affiché depuis la Belgique : EUR24.26 · frais d’envoi et d’import : EUR 23.26 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 24.26 AmazonGlobal Shipping EUR 20.25 Estimated Import Charges EUR 3.01 
- Note : 4.6 out of 5 stars · (37,979) notes · répartition 5★→1★ : 78%, 13%, 4%, 2%, 3%
- Badge mensuel sur la fiche : 2K+ bought in past month · enfants vus en recherche : B07MS8CD6N 2000, B083XPX5BL 600
- Best Sellers Rank : Best Sellers Rank #2,813 in Pet Supplies (See Top 100 in Pet Supplies) #3 in Dog Soft-Sided Carriers
- Badges : 3 sustainability features, Amazon's Choice

**Titre (mot à mot)** : Morpilot Cat Carrier Soft for Large Medium Cats and Puppy up to 20lbs

**About this item (mot à mot, dans l’ordre)**

1. 【 Spacious & Comfortable Cat Carrier 】The large cat carrier provides ample space for your feline friend to move, turn, and stretch during travel. Measuring 17.3 x 12.2 x 13.4 inches, it is wider and taller than most cat carriers, ensuring your pet feels comfortable and at ease while on the go.
2. 【Balanced Mesh Design】Unlike other cat carrier hard, our cat carrier soft strikes the perfect balance with 40% mesh surface area. This ensures your pet can observe the surroundings and breathe easily while feeling safe and secure at the same time. The cat carrier large is suitable for pets in all kinds of situations.
3. 【Built-in Dual-Sided Cushion】The detachable pad offers two distinct comforts: a cool side for summer and a super-soft, warm side for winter. You can easily flip it to match the season, providing the perfect temperature for your pet in any weather.
4. 【Includes Foldable Bowl】Designed for on-the-go use, our foldable bowl carries 410g of food or 20oz of water. After use, simply collapse it and attach it directly to your pet's collar or leash, perfect for keeping your pet fueled and hydrated anywhere.
5. 【Safe & Durable】Safety is our top priority, and the pet carrier for cat is equipped with a secure buckle to prevent your pet from escaping. The cat carrier soft is made of reinforced snow silk fabric and hard mesh material, ensuring durability and preventing any tearing during long-distance travel.
6. 【Portable & Easy to Store】The cat carrier large is portable and collapsible, making it easy to store when not in use. It comes with a thick fleece mat that can be removed and washed for added convenience. With adjustable straps and a leather handle, it can be used as a handheld or shoulder bag.
7. 【Versatile Travel Companion】Suitable for all types of cats and small animals, the Cat Carrier is the perfect travel companion for cars, trains, airplanes, and more. Please check specific airline regulations before boarding. Our carrier is designed to provide comfort and ease for both you and your pet, making it the perfect choice for pet owners who value safety and convenience.

**Galerie (9 images)** — planche : `planches/com-08-morpilot.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC_CHAT + CONTENU | — | oui : chat tigré couché sur le coussin, porte ouverte | aucune | — | blanc | gamelle pliable + bandoulière montrées |
| 2 | PT01 | DETAIL + PREUVE | Upgraded 2-in-1 Pet Cushion / 2-Sided Cushion: Summer Cool & Winter Warm / COOL SIDE / SUMMER RELIEF / → 3°C Cooler Tech / → Stop Heat Stroke / PLUSH SIDE / WINTER ARMOR / → 5X Insulated Fill / → End Winter Shivers / • 91% Pet Parents Report Calmer Trips / • Reduces Stress Hormones by 63% | chien (corgi) + chat | aucune | — | intérieur (rendu) | coussin réversible ; chiffres non sourcés (91 %, 63 %) |
| 3 | PT02 | CONTENU | Space-Saving Collapsible Pet Bowl / Ideal for Outdoor Adventures) / Collapsed Height: 0.6' / (Built-in Carabiner) / Food capacity: 410g / Water capacity: 20oz | chien (corgi) + chat | aucune | — | extérieur | gamelle offerte |
| 4 | PT03 | PORTE + USAGE | Road Trip / Suitcase Carry / Sling Carry / Car Carry | chien (spitz) en voiture | homme + femme | oui | rue, aéroport, champ, voiture | USAGE = 4 façons de porter |
| 5 | PT04 | CARACTERISTIQUES | New Home for Pets / Leather handle / Adjustable / safety Rope / Auto-Lock / safety Zippers / Front / storage bag | non | aucune | — | intérieur |  |
| 6 | PT05 | DIMENSIONS + TAILLE_CHAT | Measure Your / Pet Before Purchase / LBS / Cats< 20lb / Dogs< 8 lb / Max, / Height: / 10" / Max,Width:10" / Max, Length:16.5" / 34cm/13.4in / 31cm/12.2in / 44cm/17.3in | dessins de chats | aucune | — | uni |  |
| 7 | PT06 | USAGE | Perfect Alternative to Cage | oui : chat assis à côté du sac | famille (femme, homme, 2 enfants) | oui | extérieur (pique-nique) | USAGE = pique-nique ; image de synthèse probable |
| 8 | PT07 | OUVERTURES + USAGE | Interactive Top Opening / Easy for petting & feeding | oui : chaton tête dehors, caressé | femme | oui | extérieur (terrasse de café) | USAGE = café |
| 9 | PT08 | AVION | Airline Approved TSA Friendly / * Please check the airline regulations before boarding | oui : chat dans le sac sous le siège | aucune | — | avion |  |

**Vidéo** : oui — compteur affiché « 15 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « Spacious Comfort: Your Cat’s Mobile Safe Haven » (00:43) — vignette : 5 coloris posés sur l’herbe, titre « Morpilot Soft Cat Carrier »
- « Morpilot Cat Carrier Soft for Large Or Medium Cats » (00:17) — vignette : homme (visage visible) en ville, sac à l’épaule
- « Morpilot Cat Carrier Soft » (04:36) — vignette : femme (visage visible) qui déballe chez elle, style influenceuse
- « morpilot Pet Travel Carrier Bag, Portable Pet Bag » (01:02) — vignette : chat gris dans le sac, dehors

**A+** : Bannière premium « UPGRADE YOUR PET CARRIER, RESPECT THE PLANET » (Climate Pledge) ; carrousels (coussin 2 faces, gamelle, poche, maille, laisse anti-perte, « Vet Visits Made Easy », « Heavy Pet? Soft Touch. No Red Marks. », « Safe & Secure Car Rides ») ; « Holds pets up to 15-18lb » avec tableau ; « Cumulative Global Sales Surpass 5,784,479+ Units! » (mosaïque de photos clients) ; tableau comparatif. Brand story : fondée en 2015, contrôle qualité, couture, femme qui serre son chat.

- [Product description / From the manufacturer · module 1] texte HTML : This cat carrier is a specially designed soft and portable transportation tool for cats and dogs from Morpilot, suitable for pets of various sizes. Let's experience the unparalleled quality and comfort of Morpilot cat carrier soft together. · texte dans l’image (OCR) : Marpilot CAT CARRIER / Joins Amazon's Climate-Pledge Friendly Program / UPGRADE YOUR PET CARRIER, RESPECT / THE PLANET. / CLIMAT / PLEDG / FRIENDLY / ClimatePartner / certified product / climate-id.com/NAITWJ / high quality fabric / 333 / Breathable / No dropping / Quality Control / Foldable
- [Product description / From the manufacturer · module 2] texte HTML : Previous page Next page 1 2 in 1 Soft Mat 2 Compact Travel Solution · texte dans l’image (OCR) : Upgraded 2-in-1 Pet Cushion / Simply flip the mat to adapt to seasonal needs / COOL SIDE / PLUSH SIDE / SUMMER RELIEF / → 3°C Cooler Tech / → Stop Heat Stroke / WINTER ARMOR / → 5X Insulated Fill / → End Winter Shivers // Collapsible Travel / Pet Bowl / Day-Long Adventure Ready: / Stores 3 Meals& Hydration in One / • Max Dry Food: 410g / • Max Wate
- [Product description / From the manufacturer · module 3] texte HTML : Previous page Next page 1 Claw-Proof & Airflow 2 Pet Anti Loss Rope 3 EZ-Access Pockets · texte dans l’image (OCR) : Wide storage pocket / — Easily store phone and other / pet accessories / CIAO / Churu / Recipe / CIAO / Churg / Tuna / Recipe / CIAO / Churi / Tuna th / a Scolic / Recip / Morphint // Breathable design / Solid spandex fabric More resistant to / scratches and not easy to tear / Morpilot / Others // Pet anti loss design / — The internal design includ
- [Product description / From the manufacturer · module 4] texte HTML : Previous page Next page · texte dans l’image (OCR) : Vet Visits Made Easy / Featuring quick-access openings / for stress-free examinations / without removing your pet. // Heavy Pet? Soft Touch. / No Red Marks. / Our Cushioned Handles Protect Your / Palms During Any Walk. // Safe & Secure Car Rides / Built-in safety tether keeps your pet secure, / preventing distractions while you drive.
- [Product description / From the manufacturer · module 5] texte HTML : — · texte dans l’image (OCR) : 13.4" / 12.2" / Holds pets up to 15~18lb / 17.3" / Maximum internal height / Maximum internal length / Maximum load / 12.9" / 16.8" / 15~18lb
- [Product description / From the manufacturer · module 6] texte HTML : — · texte dans l’image (OCR) : Cumulative Global Sales Surpass / 5,784,479 + Units! / Popular with Pet Owners and Their Pets!
- [Product description / From the manufacturer · module 7] produits liés de la marque (cartes / tableau) — More Options Airline-Safe Cat Carrier​ Buying Options Airline-Safe Cat Carrier​ Buying Options Airline-Safe Cat Carrier​ Add to Cart Cat Carrier Soft - XL Add t
- [From the brand · module 1] texte HTML : — · texte dans l’image (OCR) : Marpilot®
- [From the brand · module 2] texte HTML : Morpilot pet series was founded in 2015. Our pet products are made for adventure-seekers and cityslickers alike—those who value pet companionship, style, and utility as much as we do. Designed to enrich your adventures time and again. Since 2024, Morpilot has been certified as a CLIMATE-PLEDGE-FRIENDLY brand by tracking the carbon footprint of its products and taking steps to reduce their impact on the environment. · texte dans l’image (OCR) : Morpilot® / CLIMAT = / PLEDG = / FRIENDLY
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — Cat carriers
- [From the brand · module 4] produits liés de la marque (cartes / tableau) — Dog carriers
- [From the brand · module 5] texte HTML : — · texte dans l’image (OCR) : Morpilot / CLIMATE / PLEDGE / FRIENDEY / Every / Year / 100% Recyable / Material / CO2-Emissions Reduced / 3,388,110 kg / Climate Friendly / Partner / ClimatePartner-ID / NAITWJ-2205-1001
- [From the brand · module 6] texte HTML : Quality is the core values Morpilot QC teams closely monitor each stage to make sure that every finished Morpilot product has a reliable quality.
- [From the brand · module 7] texte HTML : Innovation is the pursuit Morpilot has a professional R&D and design team, who are dedicated to every detail and striving for better function and design.
- [From the brand · module 8] texte HTML : Meeting all your needs Morpilot Pet Series is committed to the ultimate product experience and making travel more comfortable for you and your pet.

**Customers say (mot à mot)** : Customers find the pet carrier to be of good quality, comfortable with included cushioning, and appreciate its portability as it folds for easy storage and is good for travel. The carrier fits securely under airplane seats and works well for both cats and dogs, with one customer reporting success with multiple flights. While some customers find it just big enough for their pets, others note it's not suitable for larger animals. The durability and zipper quality receive mixed reviews - while some say it's durable and the zippers are secure, others report the mesh isn't very durable and the zippers can let go.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 956 | 864 | 92 |
| portability | 368 | 271 | 97 |
| comfort | 288 | 259 | 29 |
| fit | 176 | 135 | 41 |
| functionality | 172 | 152 | 20 |
| size | 391 | 264 | 127 |
| durability | 192 | 88 | 104 |
| zipper quality | 170 | 94 | 76 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (956 mentions, +864 / -92) | ...So tl;dr: Even my shy cat loves it. Great size and great quality. Holds up to angry cats headed to the vet. 5/5 Probably gonna buy a second one! | véto | — | — |
| portability (368 mentions, +271 / -97) | I'm VERY happy w this carrier. It's the best carrier I ever had. Easy to carry. Alot of space. Side pockets. I little dish for water is included.... | — | — | — |
| comfort (288 mentions, +259 / -29) | ...I wanted to make sure I got a bag that was not only comfortable and big enough for my adult cats, but also small enough to fit underneath a seat on... | — | — | — |
| fit (176 mentions, +135 / -41) | I purchased it for my dog. It’s a perfect fit and can’t wait for our first trip to use it! | — | — | — |
| functionality (172 mentions, +152 / -20) | Worked great for transporting some of my cats to get neutered . The carrier was big enough for a full grown cat. The color was great also. | véto | — | — |
| size (391 mentions, +264 / -127) | ...I fortunately purchased this carrier and I am loving it. It’s the perfect size for my 12 lb kitty and the 3 zippered doors make getting him in and... | — | 12 lb | — |
| durability (192 mentions, +88 / -104) | ...One escaped from the carrier within 30 minutes. These are not durable and and are a danger to you pet. | — | — | ...One escaped from the carrier within 30 minutes. These are not durable and and are a danger to you pet. |
| zipper quality (170 mentions, +94 / -76) | ...The zippers are sturdy and I don't feel like my cat would claw his way out if he gets upset while inside. | — | — | — |

---

## com-09-muchl — MuchL — B08JLDQLK8

- URL : https://www.amazon.com/dp/B08JLDQLK8 (relevé 2026-10-29, ASIN parent B0C2T56L5N)
- Prix affiché depuis la Belgique : EUR12.56 · frais d’envoi et d’import : EUR 15.76 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 12.56 AmazonGlobal Shipping EUR 12.74 Estimated Import Charges EUR 3.01 
- Note : 4.4 out of 5 stars · (7,505) notes · répartition 5★→1★ : 73%, 12%, 8%, 3%, 4%
- Badge mensuel sur la fiche : 1K+ bought in past month · enfants vus en recherche : B08JLDQLK8 1000, B08QHCXRSB 300
- Best Sellers Rank : Best Sellers Rank: #3,762 in Pet Supplies (See Top 100 in Pet Supplies) #7 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : MuchL Cat Carrier for Cats Soft-Sided Travel Pat Carrier for Cat with Wooden Padding Board Airline Approved Lightweight Comfortable Cat Bag for Puppy Small Pets (Small, Pink)

**About this item (mot à mot, dans l’ordre)**

1. ✔ CAT CARRIER FIT FOR SMALL ANIMALS - The Pet Bag Size 16”L x7.5” W x 9.5” H , GREAT for Kittens, Cats, Rabbit, Parrot, Squirrel, Guinea Pig, Puppies and other Small Animals. Pet straps are suitable for pets weighing less than 5 pounds, especially those weighing less than 4 pounds. Do reference your pet's length, height and weight in selecting a carrier size. NOTE: Not suitable for large and medium sized dogs. Not suitable for chew-prone animals like rats
2. ✔ HIGH QUALITY FABRIC - Our pet carrier is made of WATERPROOF LIGHT WEIGHT DURABLE polyester materials. Four-Sided Mesh Bring most ventilation for your pets. Let them enjoin their trip with safety and comfortable
3. ✔ IDEA DESIGN: DOUBLE SIDED ACCESS- SIDE ZIPPER OPENING, that is easy to put your pet into it. REFLECTIVE STRIPS at bottom add visibility to keep safe at night
4. ✔ EASY TO CARRY AND STORE - COMFORTABLE FASHIONABLECARRIER Can be as a tote carrier bag or shoulder carrier bag which with an adjustable padded shoulder strap, comfortable hand feel. It is convenient for you to take your cat, puppy, rabbit and small animal to vet or travel
5. ✔ REMIND: It is compliant with most airlines. But please check your airline requirements before traveling with your pet due to different airline approved requirements may vary. Feel free to contact us when you have any question. We will handle your issue as soon as possible

**Galerie (5 images)** — planche : `planches/com-09-muchl.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC_CHAT | — | oui : chaton debout à côté du sac | aucune | — | blanc |  |
| 2 | PT01 | PACK_BLANC_CHAT | — | oui : chaton assis dans l’ouverture | aucune | — | blanc |  |
| 3 | PT02 | CARACTERISTIQUES | Quick access opening to comfort / your pet deliver a treat / Two side windows design / for easy loading pet / Mesh door keeps pet clam and / comfortable | non | aucune | — | blanc |  |
| 4 | PT03 | DETAIL | ventilatedmesh / Durable Zipper / Durable Hook | non | aucune | — | blanc | 3 loupes |
| 5 | PT04 | PACK_BLANC | — | non | aucune | — | blanc | avec bandoulière |

**Vidéo** : aucune vidéo vendeur dans la galerie.

**A+** : A1 visuel à légendes + fillette couchée dans l’herbe avec le sac ; A2 chaton dans le sac ; A3 comparaison des tailles Small / Medium ; tableau des autres produits.

- [Product description / From the manufacturer · module 1] texte HTML : Pet Bag for Outdoor Travel Excellent Ventilation Quick access opening to comfortyour pet deliver a treatTwo side windows desigrfor easy loading petMesh door keeps pet clam andcomfortable Sturdy and Durable VentilatedmeshDurable ZipperDurable Hook Easy to Carry It is convenient for you to take your cat, puppy, rabbit and small animal to vet or travel · texte dans l’image (OCR) : Quick access opening to comfort / your pet deliver a treat / Two side windows design / for easy loading pet / Mesh door keeps pet clam and / comfortable // ventilatedmesh / Durable Zipper / Durable Hook
- [Product description / From the manufacturer · module 2] texte HTML : Product Features Wear-resisting and waterproof.Four side mesh panels, refreshing and breathable, open vision. Two modes of carrying: handheld and single shoulder. Small zipper side pocket for easy storage.The removable insert thickened base plate for support is very strong. Keep the pet from collapsing when standingHalf zipper opening side is convenient for you to reach pets during travel.Fully open zipper for easy access.
- [Product description / From the manufacturer · module 3] texte HTML : Cat Carrier Size Small Cat Carrier is suitable for kittens, small cats and other small animal.Medium Cat Carrier is suitable for kittens, small cats, medium cats, small dogs and other small animal.NOTE：Do not fit for medium large dogs. Please make sure measure your pet before purchase.After receiving the pet bag, please clean it first, and then dry it in a cool and ventilated place
- [Product description / From the manufacturer · module 4] produits liés de la marque (cartes / tableau) — MuchL Pet Carrier Soft-Sided Carriers for Cat Carriers Dog Carrier for Small ... MuchL Pet Carrier Cat Cattier Soft-Sided Carriers for Cat Carriers Dog Carrie..

**Customers say (mot à mot)** : Customers find the pet carrier to be of good quality and suitable for small to medium pets, particularly kittens and guinea pigs. The size and fit receive mixed feedback - while some say it's big enough for 15-pound cats, others find it too small. The sturdiness and zipper quality also get mixed reviews, with some finding it sturdy and the zippers smooth, while others report it's not sturdy enough and the zippers fail. The functionality works well for guinea pigs, and customers note a strong smell to the carrier.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 320 | 266 | 54 |
| suitable for kittens | 116 | 102 | 14 |
| functionality | 82 | 76 | 6 |
| size | 188 | 91 | 97 |
| sturdiness | 139 | 57 | 82 |
| fit | 87 | 59 | 28 |
| zipper quality | 84 | 32 | 52 |
| odor | 69 | 5 | 64 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (320 mentions, +266 / -54) | I bought this carrier for my guinea pig, and it was perfect. However, I probably would not recommend for any animals much bigger than a guinea. | — | guinea pig | — |
| suitable for kittens (116 mentions, +102 / -14) | Great for small pets | — | — | — |
| functionality (82 mentions, +76 / -6) | plastic mesh, but again, you're getting what you pay for.... | — | — | — |
| size (188 mentions, +91 / -97) | they mean SMALL, my 4lb cat barely fit...good for a kitten, or a squirrel. if your pet is 5lbs or bigger I suggest a different carrier | — | 4 lb, 5 lbs, kitten, squirrel | they mean SMALL, my 4lb cat barely fit...good for a kitten, or a squirrel. |
| sturdiness (139 mentions, +57 / -82) | ...need to buy something soft for the animal to lay on also a little flimsy. But it is a nice fabric, and should last for a fairly good amount of time. | — | — | ...need to buy something soft for the animal to lay on also a little flimsy. |
| fit (87 mentions, +59 / -28) | ...and soft so you can fold up when not in use zipper works well it's roomy now for our 5 pound kitten easy to use and pretty sturdy looks safe we may... | — | 5 pound, kitten | — |
| zipper quality (84 mentions, +32 / -52) | ...As I was putting her in my car, the zipper broke and my cat ran off in the vets parking lot. Now my cat is missing. | véto, voiture | — | ...As I was putting her in my car, the zipper broke and my cat ran off in the vets parking lot. Now my cat is missing. |
| odor (69 mentions, +5 / -64) | ...3 stars because of the strong chemical smell. neither of my cats want anything to do with it.... | — | — | ...3 stars because of the strong chemical smell. |

---

## com-10-lekebobor — Lekebobor — B09YYKFLMQ

- URL : https://www.amazon.com/dp/B09YYKFLMQ (relevé 2026-10-29, ASIN parent B0G498BF4D)
- Prix affiché depuis la Belgique : EUR35.94 · frais d’envoi et d’import : EUR 24.75 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 35.94 AmazonGlobal Shipping EUR 21.74 Estimated Import Charges EUR 3.01 
- Note : 4.6 out of 5 stars · (2,080) notes · répartition 5★→1★ : 82%, 10%, 4%, 1%, 3%
- Badge mensuel sur la fiche : 800+ bought in past month · enfants vus en recherche : B09YYKFLMQ 800, B0C69TY58W 300
- Best Sellers Rank : Best Sellers Rank: #4,179 in Pet Supplies (See Top 100 in Pet Supplies) #2 in Dog Carrier Backpacks
- Badges : —

**Titre (mot à mot)** : Cat Carrier Backpack, Expandable Pet Carrier with Sun Shade & Full Front Opening, Breathable Mesh Backpack for Small Dogs & Medium Cats Up to 18 Lbs, Foldable for Hiking, Camping (Grey)

**About this item (mot à mot, dans l’ordre)**

1. MAXIMUM AIR CIRCULATION & MULTIPLE ENTRANCES: Mesh windows on 4 sides for optimal airflow, 4 entrances (sides, front, and back) allow your pet to enjoy the outside scenery and easy entry into the carrier, and 1 expandable soft mat to keep your pet comfy during the journey
2. EXPANDABLE & COLLAPSIBLE: This pet carrier backpack with an expandable back allows your pet to move around more comfortably and reduces the anxiety. And the carrier can collapse flat when not in use. Measures 13x9.8x16.5 inch, easily fits most small/medium-sized pets, weighing up to 18 lbs. Each airline sets their own specific requirements, so it is advised to check with your airline of choice
3. STURDY & SAFETY: Equipped with a durable rod on the top and both sides are fixed with frames to stabilize the structure, plus a firm bottom pad offers solid support for your pets. Also comes with a safety leash to prevent escape, this pet backpack carrier is sturdy and safe for your pets
4. COMFORT DESIGN: Made with quality and water repellent 300D Oxford fabric for long-lasting use. 2 side pockets to store pet supplies and a ROLLER BLIND can be pulled down to protect from the sun. The travel backpack carrier is portable for traveling, camping, hiking, biking, going to the vet, or walking in the park
5. SATISFACTION GUARANTEE: All Lekebobor pet carriers are backed by a 30-180 day solution plan for quality-related issues, as well as friendly customer service

**Galerie (9 images)** — planche : `planches/com-10-lekebobor.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC + EXTENSION | — | non | aucune | — | blanc | extension arrière déployée |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT + EXTENSION | 12.6 in / KG / Product Details / 16.5 in / 12.5in / 11.2 in / 10.2in / 14.1in / Measure Your Pet Before Purchase / Perfect for small dogs and medium cats / Maximum Weight: 18 lbs | chaton + chiot (photo) | aucune | — | uni vert pâle |  |
| 3 | PT02 | DETAIL | Breathable and Not Stuffy / Mesh design for enhanced breathability and / lightweight comfort. | non | aucune | — | uni | ventilation |
| 4 | PT03 | EXTENSION | Expandable Space / Measure Your Pet Before Purchase / 2 | non | mains seules | non | blanc | dépliage en 4 étapes |
| 5 | PT04 | OUVERTURES | 4 Aperture Design / Multiple openings for easy access and exit. | chats (tigré, ragdoll) + chiens | aucune | — | blanc |  |
| 6 | PT05 | PORTE + USAGE + AVION | Multiple Ways to carry / Each airline sets their own specific requirements, so it is / advisedto check with your airline of choice / Carried Over Both Shoulders / hand-held / Fix on the Car Seat / Fit Under the Airline Scat | chat + chiens | personne de dos | non | rue, voiture, avion | USAGE = voiture + avion |
| 7 | PT06 | USAGE | — | chiens + chat | hommes, femmes, enfant, vétérinaire | oui | extérieur + clinique | collage lifestyle sans texte |
| 8 | PT07 | USAGE | Hiking / Travel / Go to the Vet / Camping / Airline Approved Portable Pet Bag | chien + chat | vétérinaire (femme), homme | oui | extérieur + clinique | USAGE = randonnée, voyage, véto, camping |
| 9 | PT08 | CARACTERISTIQUES | Product Details / Honeycomb Mesh Sponge / Adjustable Chest Buckle / reflective tape / Padded sholder Strap / Ventilated Network / Escape-Proof Leash / Front Sun Shade / Buckles to Securethe Zippers | non | aucune | — | uni | 8 loupes |

**Vidéo** : oui — compteur affiché « 18 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « Large Pet Carrier Backpack, It's Easy to Expand and Collapse » (00:48) — vignette : homme (buste, visage hors cadre) qui montre le sac sur une table
- « Pet Backpack  fits up to 18lbs (size L) or 25lbs(size XL) » (00:21) — vignette : homme de dos au bord d’un lac, sac au dos
- « Front Full Opening & Back Expandable Pet Backpack » (00:25) — vignette : teckel dans le sac, intérieur
- « Large Cat Backpack Expandable » (00:22) — vignette : sac déployé sur l’herbe avec un chat

**A+** : Carrousel premium sur fond vert pâle : « Expandable Design Pet Backpack » ; « How to choose the backpack that suits you? » (tableau taille du PORTEUR 150-185 cm) ; « L Size … up to 18 lbs, XL … up to 25lbs » + tableau ; maille « Our vs Others » ; coussin réversible ; 4 ouvertures ; scènes voiture, maison (femme), couple en balade. Brand story : photos type client par coloris (Pink, Grey, Navy, Blue Striped, Dog Carrier on Wheels).

- [Product description / From the manufacturer · module 1] texte HTML : — · texte dans l’image (OCR) : LOK-BOBOR / Expandable Design / Pet Backpack / Better ventilation & better visibility for your pet / Water / Resistant / Expandable / Portable / Zipper Seal
- [Product description / From the manufacturer · module 2] texte HTML : — · texte dans l’image (OCR) : How to choose the backpack that suits you? / Height / cm/inches / Gender / Weight / kg/lb / Backpack / Size / 180cm/ / 70.86" / Male / 70kg/ / 150lb / XXL / 176cm/ / 69.29' / Male / 105kg/ / 231lb / XXL / 171cm/ / 67.32' / Male / 50kg/ / 110lb / L / 165cm/ / 64.96" / Male / 95kg/ / 209lb / 160cm/ / 62.99' / Male / 60kg/ / 132lb / 150cm/ / 59.05' / 
- [Product description / From the manufacturer · module 3] texte HTML : — · texte dans l’image (OCR) : L Size is Ideal for Small to Large Cats / Small to Medium Dogs up to 18 ibs.XL Size fit up to 25ibs / XL / 16.5 in / 17.3 in / 12.6 in / 11.2 in / 14.2 in / Recommended / size selection / Size / L / XL / Pet Weight / < 8KG / 12KG / 11.8 in / Pet Maximum / Height & Width / Height<15in;Width<11in / Height<16in;Width<13in
- [Product description / From the manufacturer · module 4] texte HTML : — · texte dans l’image (OCR) : Breathable and ventilated / Nylon mesh design, breathable and lightweight, not easy to tear / Our / Others / VS / nylon mesh / rubber mesh
- [Product description / From the manufacturer · module 5] texte HTML : — · texte dans l’image (OCR) : Washable Reversible Pad / Upgraded honeycomb board, can support the weight of the pet without collapsing / Short plush / - Nylon fabric / VS / - Black fabric edging l / Short plush / PP board
- [Product description / From the manufacturer · module 6] texte HTML : — · texte dans l’image (OCR) : Front Half Opening / Front Full Opening / Side Door / Back Expandable / Entrance
- [Product description / From the manufacturer · module 7] texte HTML : Previous page Next page
- [From the brand · module 1] texte HTML : Lekebobor Pet Carrier Backpack Lekebobor Large Pet Backpacks are available in single side expansion, three side expansion, double layer and on wheels versions.
- [From the brand · module 2] texte HTML : — · texte dans l’image (OCR) : Front Full Opening
- [From the brand · module 3] texte HTML : — · texte dans l’image (OCR) : Fix on the Car Seat
- [From the brand · module 4] texte HTML : — · texte dans l’image (OCR) : Expandable Cat Backpack
- [From the brand · module 5] texte HTML : — · texte dans l’image (OCR) : Grey Cat Backpack
- [From the brand · module 6] texte HTML : — · texte dans l’image (OCR) : Pink Cat Backpack
- [From the brand · module 7] texte HTML : — · texte dans l’image (OCR) : Dog Carrier on Wheels
- [From the brand · module 8] texte HTML : — · texte dans l’image (OCR) : Blue Striped Pet Backpack
- [From the brand · module 9] texte HTML : — · texte dans l’image (OCR) : Fit Under Seat
- [From the brand · module 10] texte HTML : — · texte dans l’image (OCR) : Navy Pet Backpack
- [From the brand · module 11] produits liés de la marque (cartes / tableau) — Lekebobor Large Pet Backpack

**Customers say (mot à mot)** : Customers love this pet carrier for its spacious design that accommodates cats up to 16 pounds, with plenty of room to stand, sit, or lie down. Moreover, the carrier is praised for its portability, with one customer noting it fits perfectly under JetBlue seats, and its value for money, with customers impressed by its quality relative to price. Additionally, the storage features include multiple zippers that don't get stuck, and one customer mentions it expands to accommodate larger pets. However, opinions about sturdiness are mixed, with some finding it stable while others say it doesn't feel sturdy.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 341 | 326 | 15 |
| size | 192 | 160 | 32 |
| fit | 93 | 74 | 19 |
| portability | 74 | 70 | 4 |
| value for money | 72 | 64 | 8 |
| zipper quality | 69 | 51 | 18 |
| storage | 65 | 55 | 10 |
| sturdiness | 99 | 65 | 34 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (341 mentions, +326 / -15) | Love It.!.! I bought for 2 tea cups, 3.5 & 4.5 lbs. Holds 18lbs. Has lower & higher window view, but able to closer lower.... | — | 4.5 lbs, 18 lbs | — |
| size (192 mentions, +160 / -32) | ...If you’re looking for a spacious, well-built, and comfortable carrier for your cat, this one is a fantastic choice! | — | — | — |
| fit (93 mentions, +74 / -19) | ...reposition, and slid it under our window seat on Frontier and it fit perfectly with no questions asked at the gate.... | avion | — | — |
| portability (74 mentions, +70 / -4) | ...It’s also easy to carry and feels sturdy. Definitely recommend it if you’re a frequent traveler! | — | — | — |
| value for money (72 mentions, +64 / -8) | ...She know when that comes out she gets to go. Great buy. | — | — | — |
| zipper quality (69 mentions, +51 / -18) | Well made, nice construction, great quality, good zippers, well designed, works well. Good compartization. My cat loves it.... | — | — | — |
| storage (65 mentions, +55 / -10) | ...He has plenty of space while the bag is upright & being worn, and if you lay it down. Folding it away isn’t the EEEASIEST but can be done.... | — | — | — |
| sturdiness (99 mentions, +65 / -34) | ...Happy with my purchase! Great value, sturdy, functional, and while technically too big to fly with, it still fit and gave my pup a spacious ride! | avion | pup | — |

---

## com-c1-zanesun — ZaneSun — B07G85P3KJ (complément : #11 du classement)

- URL : https://www.amazon.com/dp/B07G85P3KJ (relevé 2026-10-29, ASIN parent B09D91P2YK)
- Prix affiché depuis la Belgique : EUR13.47 · frais d’envoi et d’import : EUR 16.53 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 13.47 AmazonGlobal Shipping EUR 13.52 Estimated Import Charges EUR 3.01 
- Note : 4.4 out of 5 stars · (14,562) notes · répartition 5★→1★ : 71%, 13%, 8%, 3%, 5%
- Badge mensuel sur la fiche : 1K+ bought in past month · enfants vus en recherche : B07G85P3KJ 1000, B09PRGZ9YV 100
- Best Sellers Rank : Best Sellers Rank #5,105 in Pet Supplies (See Top 100 in Pet Supplies) #11 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : ZaneSun Cat Carrier,Soft-Sided Pet Travel Carrier for Cats,Dogs Puppy Comfort Portable Foldable Pet Bag Airline Approved (Small Blue)

**About this item (mot à mot, dans l’ordre)**

1. [1.Size]:15.7" L x 7.5" W x 10.2" H Inch; 40 L x 19 W x 26 H CM;Perfect for small cats,puppy and small cat,fit perfect for pet lighter than 8lb; ideal for travelling, camping or around the house to provide your pet with a luxurious place to rest.
2. [2.Light weight]:1.17 Pounds :This waterproof breathable pet carrier bag is made of 600D oxford material,giving your pet enough oxygen.At the same time rugged Oxford materials will ensure your use time and the safety of your pet.
3. [3.Convenient design]:There's a side multifunctional pockets for toys or other things,and it also convenient for you to touch your pet.
4. [4.Easy to store&carry]: Carrying handles and adjustable padded shoulder strap, the travel bed is removable for easy washing,This Soft Sided Pet Taxi Easy Be Folded And Well Placed,Perfect for your Trip.

**Galerie (6 images)** — planche : `planches/com-c1-zanesun.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC | — | non | aucune | — | blanc |  |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT | LENGTH / Measure From / your pet's chest to their tall / HEIGHT / Measure From / the floor to the top of your pet's back / 15.7" /40cm / LENGTH / HEIGHT / 10.2"/26cm / 7.5 /19cm / - MAX / 8 LBS | silhouette de chat | aucune | — | blanc |  |
| 3 | PT02 | PACK_BLANC_CHAT | — | oui : chat couché dedans, porte ouverte | aucune | — | blanc |  |
| 4 | PT03 | CARACTERISTIQUES | Comfortable carry strap / Half zip opening / On this end / Mesh panels / for ventilation / Small Zipper / Pocket / Waterproof / Carry on the shoulder | non | aucune | — | blanc |  |
| 5 | PT04 | DETAIL | — | non | aucune | — | blanc | tirettes, breloque patte, anneau, maille |
| 6 | PT05 | PORTE | — | chien (yorkshire) | 2 femmes | oui | extérieur (rue) |  |

**Vidéo** : aucune vidéo vendeur dans la galerie.

**A+** : Bannière bleue « ZaneSun Soft-sided Pet Carrier, Travel with your pets all world » ; gros plans (tirettes, maille, sangle, tapis) ; brand story = mosaïque de photos clients + logo.

- [Product description / From the manufacturer · module 1] texte HTML : ZANESUN AIRLINE APPROVED PET CARRIER SERIES .Fits Underneath Airplant Seat Fits for under-seat dimensions of most airlines,you can take your pet to go everywhere,This pet carrier provides two connecting carrying handles,if you are tired of carrying handles, the adjustable shoulder strap help you hands-free carrying. .CONVENIENT & DURABLE The mat of pet carrier is strong and sturdy, which holds its shape firmly when in use,It’s removable and can b · texte dans l’image (OCR) : ZaneSun / Soft-sided Pet Carrier / Travel with your / pets all world
- [Product description / From the manufacturer · module 2] texte HTML : Fits Underneath airplant seat It’s compliant with most airlines’size restrictions, for carry-on bags for an easier check-in experience at the airport. Breathable Mesh The four side Breathable Mesh,not only provide fresh air,but also easy to take care of your pet. Side Pocket The side pocket is convenient to store treats toys, food and other travel soft Shoulder Strap This cat carrier is easy to carry and store, which has a padded shoulder strap a
- [Product description / From the manufacturer · module 3] texte HTML : Updated Durable Anti-scratch Mesh No more need to worry about your pet bite it. Updated Belt More durable Updated Belt More durable,Support more weight Durable Zipper Upgraded smooth Self-Lock Zippers which are usually used in high-end clothing can prevent pets from escaping. Durable hard board Soft Mat Composed of foam layer and hard board
- [Product description / From the manufacturer · module 4] produits liés de la marque (cartes / tableau) — ZaneSun Calming Round Dog Bed & Cat Cave with Hooded Cover, Plush Fluffy Anti... ZaneSun Calming Dog Bed & Cat Cave with Hooded Cover, Plush Fluffy Anti-Anxie..
- [From the brand · module 1] texte HTML : — · texte dans l’image (OCR) : ZaneSun
- [From the brand · module 2] texte HTML : .Dogs and Cats are not just pets,they are our family members,Our Good friends,who make us happy and not alone,so if you can,give your furry friend a warm and cozy bed,when you go out,just take your pet out,what a nice day with your pets. .ZaneSun is committed to providing high quality and comfortable beds,Pet playpen and travel carrier for pets. · texte dans l’image (OCR) : Zanesun
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — Pet Playpen,Cozy Cat Cave bed
- [From the brand · module 4] produits liés de la marque (cartes / tableau) — Cozy Cat cave bed

**Customers say (mot à mot)** : Customers find the pet carrier comfortable for their animals, particularly noting that puppies can lay on their blankets, and appreciate its appearance, with one mentioning a cute paw charm on the zipper. The carrier is praised for its portability, being perfect for travel on planes, trains, and automobiles. While some customers find it perfect for small pets, others say it's not large enough for adult cats, and while some consider it good value for the price, others find it not worth the money. The sturdiness receives mixed feedback, with some finding it super sturdy while others say it won't last long.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 618 | 513 | 105 |
| appearance | 177 | 169 | 8 |
| portability | 174 | 159 | 15 |
| comfort | 125 | 90 | 35 |
| size | 429 | 270 | 159 |
| value for money | 236 | 161 | 75 |
| sturdiness | 221 | 100 | 121 |
| fit | 156 | 100 | 56 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (618 mentions, +513 / -105) | ...The other one is perfect and the bottom fits fine. The material is good quality other than the bottom not fitting.... | — | — | The material is good quality other than the bottom not fitting.... |
| appearance (177 mentions, +169 / -8) | ...Overall it is a nice bag and cute as well. The price was decent too. Compared to other bags on here it was the cheapest decent looking one I found. | — | — | — |
| portability (174 mentions, +159 / -15) | My 6 pound dog fit perfect, it was easy to carry, he slept in it, and fit under the seat in front of me just right. Had no issues during my travel | avion | 6 pound | — |
| comfort (125 mentions, +90 / -35) | ...to the vet, in stores where pets are allowed... He is safe and comfortable in the bag and I am assured he isn't going to scramble away or fall by... | véto, magasin | — | ...to the vet, in stores where pets are allowed... |
| size (429 mentions, +270 / -159) | Got this for my “emotional support” Pomeranian. Perfect size and looks good quality, sturdy and practical. I like the calm light blue color.... | — | pomeranian | — |
| value for money (236 mentions, +161 / -75) | Needed a cheap but sturdy carrier for my cat. Held up really well and with many areas to unzip it made calming her with pets very easy.... | — | — | — |
| sturdiness (221 mentions, +100 / -121) | Not sturdy. My dog slide to one side while I was carrying her thru the airport. It kept trying to collapse with her inside. | avion | — | Not sturdy. It kept trying to collapse with her inside. |
| fit (156 mentions, +100 / -56) | ...It feels sturdy and secure, and I was able to comfortably fit a nice cozy small blanket in the carrier with my kitten as well.... | — | kitten | — |

---

## com-c2-maskeyon — MASKEYON — B081P14MJD (complément segment « cabine extensible 4 côtés »)

- URL : https://www.amazon.com/dp/B081P14MJD (relevé 2026-10-29, ASIN parent B081P14MJD)
- Prix affiché depuis la Belgique : EUR53.92 · frais d’envoi et d’import : EUR 29.55 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 53.92 AmazonGlobal Shipping EUR 26.54 Estimated Import Charges EUR 3.01 
- Note : 4.5 out of 5 stars · (3,662) notes · répartition 5★→1★ : 77%, 11%, 5%, 2%, 5%
- Badge mensuel sur la fiche : 400+ bought in past month · enfants vus en recherche : B081P14MJD 400
- Best Sellers Rank : Best Sellers Rank: #16,345 in Pet Supplies (See Top 100 in Pet Supplies) #24 in Dog Soft-Sided Carriers #32 in Cat Soft-Sided Carriers
- Badges : —

**Titre (mot à mot)** : Airline Approved Pet Carrier, Large Soft Sided Pet Travel TSA Carrier 4 Sides Expandable Cat Collapsible Carriers with Removable Fleece Pad and Pockets for Cats Dogs and Small Animals

**About this item (mot à mot, dans l’ordre)**

1. Please measure your pet before purchasing： 19.5"L x 12"W x 12"H（43.5"L x 32"W x 12"H after the 4 expandable soft sided).Max load of 20 lbs (9 kg). Fits Pets up to 19"Lx11"H x 11"H.
2. Easy to clean: for the cozy mat, it is detachable and machine-washed.For the pet carrier, just unzip it and easy to clean the inner and outer layers.
3. Pet-friendly design: We increased the top ventilated opening, which make it more convinient to put your cat dog in or out without getting hurt.To increase the stability of the carrier, we added steel strand into the frame. no defrmation and no sag. In addition to the topping way, it has 2 side entrances,easy to access.
4. Multifunctional Carrier: 2 front pockets + 1 sided mesh pocket,will help you to organize small accessies,Pet food,pet toy,container of treats,snacks,calming collars,Pads etc.4 way expansions providing more room for your pets to move around. The mesh extensions give your cat dog a better vision and airflow.
5. Easy to carry: The detachable and adjustable shoulder strap and top handles for either way you'd like to carry them,or slide over luggage handle, or secure it in the car with seatbelt.

**Galerie (9 images)** — planche : `planches/com-c2-maskeyon.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC + EXTENSION | — | non | aucune | — | blanc | 4 extensions dépliées |
| 2 | PT01 | TAILLE_CHAT + DIMENSIONS + EXTENSION | Measure Pet Size Before Purchase / Max Length:19IN/48.2cm / Max load 20LBS/9KG / Max Heigth:11IN/27.9cm / Max Width: 11IN/27.9cm / 12inch/30.4cm / 12inch/30.4cm / 19.5inch/49.5cm / 12inch/30.4cm / 10inch/25.4cm / Note: Please measure the length of the bag from the side or top. / Not the bottom,as the carrier is not a standard rectangle. | chien + chat mesurés | aucune | — | blanc |  |
| 3 | PT02 | DIMENSIONS | Please Note: / • Dimensions shown are external. / • Internal space is reduced by material thickness and the included plush mat. / • Always measure your pet for assurance / 12inch/30.4cm / 19.5inch/49.5cm / 12inch/30.4cm | non | aucune | — | blanc | précise : cotes extérieures |
| 4 | PT03 | USAGE + AVION | Multiple Uses / As Pet House / For Restaurant Rest / To Travel / To Pet Hospital | chiens | femmes (avion, restaurant, clinique) | oui | maison, restaurant, avion, clinique | USAGE = maison, restaurant, avion, véto |
| 5 | PT04 | CARACTERISTIQUES | 2 Pockets for You / Waterproof material / Sturdy Steel Frame / The top does not collapse because of the sturdy frame / Access window and / reflective strips / Mesh pocket with / reflective strips | oui : chat gris posé sur le dessus | aucune | — | blanc |  |
| 6 | PT05 | CARACTERISTIQUES | Name tag for easy identification / The size of top entry window increased / Sturdy metal hooks / Mesh ventilated design / Clip inside for additional security / Non-slip bottom protector / Durable Zipper | non | aucune | — | blanc |  |
| 7 | PT06 | PORTE + USAGE + AVION | 4 Ways To Carry / Fits for under-seat dimensions of most airlines | non | femme (corps) | non | blanc + voiture + avion | USAGE = main, épaule, valise, voiture, avion |
| 8 | PT07 | PLIAGE + DETAIL | Easy to clean / Cozy mat is removable and / machine-washable / Folds flat and stores / away easily / Detachable and adjustable / shoulder strap | non | aucune | — | blanc | lavable, plié à plat |
| 9 | PT08 | EXTENSION | EXPANDABLE PET CARRIER / 1 / 2 / 3 / 4 | chiens + chats (1 à 4 côtés dépliés) | aucune | — | blanc |  |

**Vidéo** : aucune vidéo vendeur dans la galerie.

**A+** : aucun module A+.


**Customers say (mot à mot)** : Customers love this pet carrier for its expandable sides that create a huge space, soft comfortable padding, and ability to fit snugly under airline seats. However, the size receives mixed feedback - while some say it's big enough, others note it's slightly larger than the "allowed" size. The sturdiness and zipper quality also get mixed reviews, with some finding it sturdy while others say it's not sturdy enough, and some report zippers coming apart.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 355 | 309 | 46 |
| comfort | 108 | 95 | 13 |
| space | 96 | 85 | 11 |
| expandability | 95 | 94 | 1 |
| size | 185 | 102 | 83 |
| sturdiness | 131 | 88 | 43 |
| fit | 128 | 87 | 41 |
| zipper quality | 115 | 57 | 58 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (355 mentions, +309 / -46) | ...Love the soft sides, removable met, and so many zippers! I highly recommend for a pet under 15lbs. Fit between our car back seats perfectly. | voiture | 15 lbs | — |
| comfort (108 mentions, +95 / -13) | This is a well-designed carrier and seems sturdy and comfortable. Unfortunately, it had a strong chemical odor and ours cats wouldn’t go near it.... | — | — | Unfortunately, it had a strong chemical odor and ours cats wouldn’t go near it.... |
| space (96 mentions, +85 / -11) | Loved the carrier! Great for my 5 lb Toy Poodle. She had lots of room and was comfy on the Sherpa soft felt bottom.... | — | 5 lb, poodle | — |
| expandability (95 mentions, +94 / -1) | ...The size of this is perfect. Very sturdy and expandable. Had a bit of a new smell to it that the cat did not like.... | — | — | Had a bit of a new smell to it that the cat did not like.... |
| size (185 mentions, +102 / -83) | ...VERY WELL MADE AND ROOMY. THE SIDES AND BACK UNZIP AND EXTEND FOR ROOM. CATS LIKE THEM WHEN I PUT THEM IN!... | — | — | — |
| sturdiness (131 mentions, +88 / -43) | This is a well-designed carrier and seems sturdy and comfortable. Unfortunately, it had a strong chemical odor and ours cats wouldn’t go near it.... | — | — | Unfortunately, it had a strong chemical odor and ours cats wouldn’t go near it.... |
| fit (128 mentions, +87 / -41) | ...It makes me feel better having her in such a small space!! It fit well under the seat, the flight attendants didn’t say anything about it with the... | avion | — | — |
| zipper quality (115 mentions, +57 / -58) | ...Heading to the Veteranarian for the first time, the zipper broke when carrying our kitten to the car, allowing our kitten to jump out and then we... | véto, voiture | kitten | ...Heading to the Veteranarian for the first time, the zipper broke when carrying our kitten to the car, allowing our kitten to jump out and then we... |

---

## com-c3-petmasion — PetMasion — B0D8GLZP3K (complément segment « XL / 2 chats »)

- URL : https://www.amazon.com/dp/B0D8GLZP3K (relevé 2026-10-29, ASIN parent B0D8P6Y8JJ)
- Prix affiché depuis la Belgique : EUR53.92 · frais d’envoi et d’import : EUR 33.46 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 53.92 AmazonGlobal Shipping EUR 30.45 Estimated Import Charges EUR 3.01 
- Note : 4.7 out of 5 stars · (982) notes · répartition 5★→1★ : 88%, 6%, 3%, 1%, 2%
- Badge mensuel sur la fiche : 700+ bought in past month · enfants vus en recherche : B0D8GLZP3K 700, B0D8GNCTH3 200
- Best Sellers Rank : Best Sellers Rank: #8,488 in Pet Supplies (See Top 100 in Pet Supplies) #16 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Extra Large Cat Carrier for 2 Cats, Collapsible Soft Sided Pet XL Crate for Large Mudium Big Cat 20lbs+, Car Travel Portable Bag for Long Trips Ride 24"x16.5"x16.5"

**About this item (mot à mot, dans l’ordre)**

1. Large Capacity and Size: Measuring 24” x 16.5” x 16.5”, this crate is ideal for medium to large cats, or even multiple cats, with a maximum weight capacity of 55 lbs. The spacious interior meets all your cat's needs, ensuring they feel comfortable and at ease. This soft-sided crate acts like a mobile home, whether in the bedroom, car, or on the go.
2. 2024 New Upgrade: This year's upgrades include a waterproof bottom liner to prevent messes during travel, protecting your leather seats. Four safety belt clips provide more secure usage in the car, and dual handles ensure it’s easy for one person to carry, no matter the weight.
3. Breathable and Comfortable: Five-sided breathable mesh walls ensure maximum airflow. Coupled with a comfortable cushion, your cat can enjoy fresh air and feel like they're on a beach vacation. Multiple entrances, when opened, allow your cat the freedom to move about happily, as if in an amusement park.
4. Safety First: Featuring a sturdy metal frame and wear-resistant mesh, the crate ensures durability. Safety clips on each zippered section prevent accidental openings. Four safety belt clips ensure your pet’s safety in the car. The waterproof bottom liner means you don’t have to worry about messy car clean-ups.
5. Design Changes Life: Thoughtfully designed from exterior color to internal details, this crate introduces Van Gogh’s beloved Prussian blue, creating a stunning visual. Its minimalist design meets essential needs without unnecessary features, providing every cat with a special home they will love.

**Galerie (6 images)** — planche : `planches/com-c3-petmasion.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC_CHAT | — | oui : 2 chats ragdoll couchés dedans | aucune | — | blanc |  |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT | I Extra Space for Pets / Collapse-Resistant Metal Support / Pot Masion / 12 lbs / 13 lbs / 24inch H / 16.5inch | oui : 2 chats (13 lbs + 12 lbs) | aucune | — | blanc / gris |  |
| 3 | PT02 | USAGE + CARACTERISTIQUES | 1 2024 Upgraded Safety / Upgraded waterproof bottom, More seat belt / buckles, Secure locking zippers, Safety inner leash | oui : chat dedans | aucune | — | véhicule (banquette arrière) | USAGE = voiture |
| 4 | PT03 | OUVERTURES | 03-Side Loading Options / 1 / Side / PatMasion / 2 / Front / Pet Masion / 3 Top | oui : chats qui entrent par côté, avant, dessus | aucune | — | blanc |  |
| 5 | PT04 | DIMENSIONS + PLIAGE | I Product Size / 3 inch / Pot Masion / 16.5 inch / - 24 inch / Folding Width / 16.5 inch — / 24 inch - / PetMaston / Fits Up to 55 lbs | chat (petit) | aucune | — | blanc |  |
| 6 | PT05 | AUTRE | I Easy Assembly / 1 / 2 / Take out the carrier / Unlock the buckle / 3 / 4 / Raise the metal support arm up / Pull open the handle, align the hole, / push upwards, and pull back the handle | non | mains seules + jambes | non | blanc | AUTRE = notice de montage en 4 étapes |

**Vidéo** : oui — compteur affiché « 4 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « PetMasion Extra Large Cat Carrier Soft Sided Pet Crate » (01:04) — vignette : chat ragdoll couché à côté du sac plié, intérieur

**A+** : A1 « Designed for Pet Comfort » (chat) ; A2 « Basic Soft Sided Crate / COMFORT AND CONVENIENCE » ; A3 tableau « 2024 NEW » contre « 2023 CLASSIC » (4 boucles de ceinture contre 2, garantie 2 ans contre 1) ; A4 carrousel (chats dedans, coffre de voiture, salon, portage dehors) ; A5 4 gros plans (boucle, maille, tirette, laisse) ; A6 « Effortless Setup ».

- [Product description / From the manufacturer · module 1] texte HTML : — · texte dans l’image (OCR) : PetMasion / Pal. Masions / • Designed for Pet Comfort
- [Product description / From the manufacturer · module 2] texte HTML : — · texte dans l’image (OCR) : Blue / Grey / COMFORT AND CONVENIENCE / A pet crate designed for stress-free travel. Featuring a waterproof / bottom, foldable and breathable mesh sides, and a secure safety / zipper. Perfectly crafted to meet all your travel needs. / Basic Soft / Sided Crate / 3) comfort / Breathable / Sturdy / Easy Assembly
- [Product description / From the manufacturer · module 3] texte HTML : — · texte dans l’image (OCR) : 2024 NEW / • Waterproof bottom / • Two handed lifting design / • 4 Seat belt buckles / • Comfortable shoulder straps / • 2-year product quality service / * / 2023 CLASSIC / Waterproof bottom / Two handed lifting design / 2 Seat belt buckles / Comfortable shoulder straps / 1-year product quality service
- [Product description / From the manufacturer · module 4] texte HTML : Previous page Next page 1 Home 2 Shoulder 3 Handheld 4 Backseat 5 Car Trunk · texte dans l’image (OCR) : PuMasion // PaMasion // PalMasion // PedMasion
- [Product description / From the manufacturer · module 5] texte HTML : — · texte dans l’image (OCR) : Auto Seat / Belt Buckle / Quality / Mesh Surface / Safe / Zipper Buckle / Biult-in / Safety Leash
- [Product description / From the manufacturer · module 6] texte HTML : — · texte dans l’image (OCR) : 1 / Effortless Setup / 4 / Set up in seconds! In just six easy steps, you can / pack up and get ready to travel or relax. Perfect for / seamless travel with your pet. / 2 / 5

**Customers say (mot à mot)** : Customers find the pet carrier to be sturdy and spacious, with plenty of room for two cats to spread out comfortably. The carrier is easy to assemble and load, and customers report that their cats sleep well during trips. They appreciate its value for money, with one customer mentioning getting two carriers for the price of one.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 195 | 191 | 4 |
| size | 168 | 151 | 17 |
| sturdiness | 116 | 111 | 5 |
| pet preference | 77 | 73 | 4 |
| assembly | 57 | 46 | 11 |
| value for money | 55 | 48 | 7 |
| comfort | 49 | 47 | 2 |
| fit | 48 | 47 | 1 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (195 mentions, +191 / -4) | Well made. Top zipper and side zipper, 2 handles, one for shoulder and 2 to carry. Came with a cozy pad with waterproof backing.... | — | — | — |
| size (168 mentions, +151 / -17) | ...in other ways this carrier would be a perfect for a long road trip: roomy, sturdy frame, strong fabrics and floor, with a nice removable fleece pad... | voiture | — | — |
| sturdiness (116 mentions, +111 / -5) | ...Great value for the price. Highly recommend. Sturdy and stable design. Cats are safe and sound inside with room to move around and seem comfortable. | déménagement | — | — |
| pet preference (77 mentions, +73 / -4) | ...have room for two cats but my Maine Coon needs the whole space and he loves it. Other than vet trips it is now his most favorite place to chill.... | véto, maison (cachette, sieste) | maine coon | — |
| assembly (57 mentions, +46 / -11) | I'm really happy with this pet carrier. It is well made and easy to put together and take apart to store flat- like 30 seconds easy.... | — | — | It is well made and easy to put together and take apart to store flat- like 30 seconds easy.... |
| value for money (55 mentions, +48 / -7) | ...It’s spacious and comfy. He could see out at all angles. It’s sturdy. Good value I think. | — | — | — |
| comfort (49 mentions, +47 / -2) | This is a great carrier for extra large cats. It is comfortable and it gives them better room. It’s easy to store as well. Because it collapses down.... | — | — | It’s easy to store as well. |
| fit (48 mentions, +47 / -1) | ...FYI, my cats are both around 15 pounds, and the two of them fit in the carrier comfortably on the passage seat of my car.... | voiture | 15 pounds | — |

---

## com-c4-papzer — PAPZER — B0FNBX24QR (complément : #10 Best Sellers Cat Soft-Sided Carriers)

- URL : https://www.amazon.com/dp/B0FNBX24QR (relevé 2026-10-29, ASIN parent B0F8VN1D6Y)
- Prix affiché depuis la Belgique : EUR17.54 · frais d’envoi et d’import : EUR 22.26 Shipping & Import Charges to Belgium Details Shipping & Fee Details Price EUR 17.54 AmazonGlobal Shipping EUR 19.25 Estimated Import Charges EUR 3.01 
- Note : 4.5 out of 5 stars · (211) notes · répartition 5★→1★ : 78%, 11%, 4%, 2%, 5%
- Badge mensuel sur la fiche : 200+ bought in past month · enfants vus en recherche : B0FNBX24QR 200
- Best Sellers Rank : Best Sellers Rank: #6,492 in Pet Supplies (See Top 100 in Pet Supplies) #10 in Cat Soft-Sided Carriers
- Badges : Amazon's Choice

**Titre (mot à mot)** : Cat Carrier for Travel, Soft-Sided, Top Loading, Privacy Curtain, to 20 lbs

**About this item (mot à mot, dans l’ordre)**

1. MEDIUM SOFT-SIDED CARRIER FOR CATS & SMALL DOGS: 18"L x 11"W x 11"H – lightweight, durable fabric carrier designed for medium cats up to 20 lbs and small dogs up to 12 lbs. Perfect for car rides, vet visits, and daily outings. Breathable mesh panels provide steady airflow while the soft interior keeps your pet cozy. Always measure your pet nose-to-tail before purchase
2. PRIVACY ROLLER SHADE FOR ANXIOUS PETS: Calm nervous Siamese cats or anxious Chihuahuas by lowering the side roller shade to create a private, den-like space during car rides, vet visits, or crowded environments. Easily roll it back up when your curious Maltese or teacup dog wants to look out through the reinforced mesh
3. CAR SEAT & LUGGAGE TRAVEL SYSTEM: Unzip the side panel to secure the carrier with a car seat belt or slide it over a rolling luggage handle for hands-free transport through train stations, bus stops, and hotel lobbies. Zip it closed to create a convenient storage pocket for treats, leashes, and small dog or cat supplies
4. UPGRADED DURABILITY & SCRATCH RESISTANCE: Built with heavy-duty 600D Oxford fabric and sturdy mesh to withstand scratching from feisty kittens and Miniature Schnauzers. Reinforced branded straps resist fraying even during energetic movements, making this a long-lasting soft-sided pet carrier
5. ESCAPE-PROOF SELF-LOCKING ZIPPERS: Self-locking zippers on both top and side entries prevent clever Mini Dachshunds or Toy Poodles from nudging their way out from the inside. Ideal for taxi rides, vet waiting rooms, and busy city sidewalks
6. HANDS-FREE CARRYING & STURDY FRAME: Adjustable padded shoulder strap makes it easy to carry this pet travel carrier through vet clinics, train stations, and crowded streets. The rigid internal frame stays upright and won’t collapse, securely supporting pets up to 20 lbs and beyond
7. ALL-SEASON REVERSIBLE COMFORT PAD: Includes a removable, machine-washable cushion with a cozy fleece side for winter warmth and a cooling gel side for summer. The reversible orthopedic pad helps keep your dog or cat comfortable in any climate

**Galerie (9 images)** — planche : `planches/com-c4-papzer.jpg`

| # | variante | type(s) | texte sur l’image (mot à mot) | chat / animal | personne | visage | fond | note |
|---|---|---|---|---|---|---|---|---|
| 1 | MAIN | PACK_BLANC | — | non | aucune | — | blanc |  |
| 2 | PT01 | DIMENSIONS + TAILLE_CHAT | PRODUCT DIMENSION / Sturdy / Durable / Portable / 11" / 18" / 11" / Cats ≤20 lbs / Dogs ≤ 10 lbs | photos de races (chats, chiens) | aucune | — | blanc | sac sur valise en vignette |
| 3 | PT02 | DETAIL | PRIVACY ROLLER SHADE / special design for nervous cats | non | femme (corps) | non | intérieur | rideau occultant |
| 4 | PT03 | DETAIL | REINFORCED / HANDRAILS / •durable & firm• / UPGRATED MESH / - anti-stretch | non | aucune | — | gros plan | poignées, maille |
| 5 | PT04 | DETAIL | STURDY STRUCTURE / rigid frame withstands pets perch- / ing on top without sagging / MAX / MAXIMUM LOAD 25 lbs | chien posé sur le dessus | aucune | — | blanc | structure, charge 25 lbs |
| 6 | PT05 | PORTE | EASY ON THE GO / detachable shoulder strap | chien | femme (corps) | non | blanc |  |
| 7 | PT06 | USAGE | SAFE CAR / DIDES / keeps your pets secure during travel / built-in tether for extra safety | chien | aucune | — | véhicule (voiture) | USAGE = voiture |
| 8 | PT07 | USAGE | — | non | femme | oui | extérieur (plage) | USAGE = voyage ; image de synthèse probable |
| 9 | PT08 | PACK_BLANC | — | non | aucune | — | blanc |  |

**Vidéo** : oui — compteur affiché « 2 VIDEOS » (vendeur + clients/influenceurs). Vidéos vendeur dans la galerie :
- « 18x11x11 American, Delta, United airline approved carrier » (00:10) — vignette : femme (visage visible) à l’aéroport + logos American, Delta, United, texte « TSA-APPROVED PET CARRIER 18"x11"x11" »
- « 18x11x11 carrier for nervous cat - with priviate curtain » (00:15) — vignette : vétérinaire (femme, visage visible) qui ausculte un chihuahua à côté du sac

**A+** : A1 « TSA-APPROVED PET CARRIER WITH PRIVACY ROLLER SHADE / Calm nervous pets during vet visits or flights » (homme + chien en camping) ; A2 « PORTABLE PET CARRIER 18"x11"x11" » (femme à l’aéroport) ; A3 « UPGRATED 600D OXFORD FABRIC » ; A4 « EASY TOP LOADING » ; A5 « PRODUCT PERSPECTIVE » (6 vues) ; A6 « MULTI-FUNCTIONAL - 4 carrying options » ; A7 vétérinaire + chihuahua.

- [Product description / From the manufacturer · module 1] texte HTML : — · texte dans l’image (OCR) : PAPZER / TSA-APPROVED PET / CARRIER WITH PRIVA- / CY ROLLER SHADE / Calm nervous pets / during vet visits or / flights
- [Product description / From the manufacturer · module 2] texte HTML : — · texte dans l’image (OCR) : PORTABLE / PET CARRIER / 18"x11"x11"
- [Product description / From the manufacturer · module 3] texte HTML : — · texte dans l’image (OCR) : UPGRATED 600D OXFORD FABRIC / Keeps your / pet safe durling travel / Claw-Resistant / mesh withstands scratching / Stylish elements in / reinforced handrails
- [Product description / From the manufacturer · module 4] texte HTML : — · texte dans l’image (OCR) : EASY TOP / LOADING / No more struggle to / get your pet inside / Roll-down mesh / window with Velcro
- [Product description / From the manufacturer · module 5] texte HTML : — · texte dans l’image (OCR) : PRODUCT PERSPECTIVE
- [Product description / From the manufacturer · module 6] texte HTML : — · texte dans l’image (OCR) : HAND CARRY / PADDED SHOULDER STRAP / ON TOP OF LUGGAGE / SAFE IN CARSEAT / MULTI-FUCTIONAL - 4 carrying options
- [Product description / From the manufacturer · module 7] texte HTML : —
- [From the brand · module 1] texte HTML : —
- [From the brand · module 2] produits liés de la marque (cartes / tableau) — best choice for your pets
- [From the brand · module 3] produits liés de la marque (cartes / tableau) — best choice for your pets
- [From the brand · module 4] produits liés de la marque (cartes / tableau) — best choice for your pets

**Customers say (mot à mot)** : Customers find this pet carrier to be of great quality, sturdy, and comfortable, with positive feedback about its functionality and portability, particularly for plane rides. The zipper receives positive reviews, with one customer noting its fluid and strong performance. The size and fit receive mixed reactions - while some find it just big enough, others say it's not as expected, and while some appreciate the fit, others mention it's a little snug.

| aspect | mentions | positives | négatives |
|---|---|---|---|
| quality | 44 | 40 | 4 |
| sturdiness | 18 | 16 | 2 |
| comfort | 11 | 10 | 1 |
| portability | 11 | 8 | 3 |
| zipper quality | 11 | 9 | 2 |
| functionality | 9 | 8 | 1 |
| size | 22 | 11 | 11 |
| fit | 13 | 8 | 5 |

**Avis visibles (extraits « Customers say », un par aspect)**

| aspect (compte) | phrase clé, mot à mot | usage | poids / race ou type | plainte |
|---|---|---|---|---|
| quality (44 mentions, +40 / -4) | This is great quality! The carrying straps feel great and it has nice pockets for carrying your paperwork or treats.... | — | — | — |
| sturdiness (18 mentions, +16 / -2) | I love this cat carrier! It’s not only pretty but sturdy and my cats seem to like it. Seems to be well made with quality materials.... | — | — | — |
| comfort (11 mentions, +10 / -1) | ...hard bottom because it allows for extra support but is still comfortable for my pet.... | — | — | — |
| portability (11 mentions, +8 / -3) | Perfect for airline travel. My 14lb. cat and I flew 2 flights with and hour and a half layover and it was a comfortable fit for her. | avion | 14 lb | — |
| zipper quality (11 mentions, +9 / -2) | ...They also fold away neatly and I have no problems with the zippers or anything else about them and they look nice. | — | — | — |
| functionality (9 mentions, +8 / -1) | Works great, sturdy and easier to carry compared to the hard plastic carriers | — | — | — |
| size (22 mentions, +11 / -11) | ...Straps are great, holds well! My dog is roughly 18lbs? Spacious and allows him to turn around, would highly recommend, im takinf him on amtrack I'll... | train/bus | 18 lbs | — |
| fit (13 mentions, +8 / -5) | ...My 12 pound cat fit comfortably inside and the top opening made it easy to get her in and out | — | 12 pound | — |

---
