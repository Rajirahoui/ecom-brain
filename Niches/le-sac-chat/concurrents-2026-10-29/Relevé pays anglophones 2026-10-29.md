# Concurrents anglophones de le-sac-chat.com : offre, panier et checkout

Relevé du **2026-10-29**, depuis une IP belge, sans VPN, dans un Chrome caché (iPhone 13, langue du pays : en-US, en-GB ou en-AU). Aucun e-mail ni aucune adresse n'ont été saisis dans un checkout, rien n'a été payé, je ne suis pas allé plus loin que la première page du checkout. **Aucun 429 sur les 10 passages Shopify.** Même format que le premier relevé (`Niches/le-sac-chat/concurrents-2026-10-29/Relevé concurrents 2026-10-29.md`), sans refaire Travel Cat, Sleepypod, Ibiyaya ni Petkit.

**Légende et méthode**
- **[vu]** : je l'ai vu moi-même le 29-10 (capture et texte dans le dossier du concurrent, voir l'annexe). **[lu]** : je l'ai lu ailleurs le 29-10, source précisée (politique de la boutique lue avec WebFetch, résultat de recherche web). Toutes les valeurs datent du 2026-10-29.
- Classement « best-selling » : `?sort_by=best-selling` comparé à l'ordre par défaut de la même collection. Je ne le lis que si les deux ordres diffèrent.
- Cadence Shopify : au moins 45 s entre deux boutiques (porte automatique `gate.py`), 5 requêtes au plus par passage. Sherpa et Kittyrama ont eu deux passages (5 puis 3 requêtes) parce que le premier lien ne menait pas au bon produit.
- Depuis la Belgique, plusieurs boutiques américaines affichent des **euros** (marché Belgique de Shopify). Je donne le prix en dollars quand je l'ai vu au checkout américain ou lu ailleurs.
- Au checkout, j'ai passé le pays sur celui de la boutique (États-Unis) quand il y avait un sélecteur. Sans adresse, Shopify n'affiche ni mode ni délai de livraison.
- Apple Pay ne peut pas s'afficher dans Chrome : son absence ne prouve rien.
- **Amazon** : Chrome caché de bureau, devise USD ou GBP. Pour voir le délai domestique, j'ai saisi le code postal **10001** (New York) puis **EC1A 1BB** (Londres) dans le sélecteur « Deliver to » d'Amazon : pas de compte, pas de panier, pas de checkout. Sans ce code, Amazon affiche « Deliver to Belgium ».

---

## 1. Tableau de synthèse

| # | Concurrent | Pays | Type | Preuve de ventes [vu sauf mention] | Best-seller : prix (barré) | Livraison : prix / seuil / délai et où il est affiché | Retours | Minuteur panier | Paiement fractionné au checkout |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Lollimeow** (lollimeowpet.com) | USA, livre aussi la Belgique | Marque Amazon (sacs à bulle) avec boutique en direct | Sac « Canvas Bubble Large » **n°2 des ventes de toute la boutique** (1er sac) ; **88 avis** (4,81) ; Amazon US : sac à bulle Lollimeow **400+ achats le mois dernier**, 1,4K notes | **59,99 $** au checkout US (53,95 € affichés depuis la Belgique), pas de barré | Rien sur la fiche ni au panier ; la page « Shipping policy » est vide [lu] ; remboursement si le colis n'est pas livré 45 j après l'expédition [lu] | 30 j, retour payé par le client [lu] | Non | **Non** (carte, PayPal) |
| 2 | **Petsfit** (petsfit.com) | USA, « 10 warehouses » | Marque Amazon avec boutique en direct | Sac à dos WILDPATH **n°1 des ventes de toute la boutique** ; 9 avis (5,0) ; Amazon US : 4 sacs Petsfit dans le top 100 « Cat Carriers » (jusqu'à **1 547 avis**), sac à dos **200+ achats/mois** | **106,99 $**, pas de barré ; **case « Apply 15% coupon »** sous le prix | Gratuite (« Free Shipping to Europe & United States » en bandeau) ; « **delivery within 3-7 business days** » dans un bloc sous la description, loin du bouton | 30 j ; retour payé par le client sauf défaut [lu] | Non | Non mis en avant (carte, PayPal, passerelle « Cards and Local Payment Methods » qui liste Afterpay) |
| 3 | **Sturdi Products** (sturdiproducts.com) | USA (État de Washington) | Marque fabricante | SturdiBag Pro **n°4 des ventes de la boutique** (1er sac) ; **144 avis** (4,6) ; « Wirecutter top pick » (déclaré) | **59 $** au checkout US (taille Cube) ; 53,64 à 90,01 € selon la taille ; **modèle en liquidation** | « Free Shipping over $100 » sous le bouton ; 10 $ en dessous et « up to 7 days » dans la politique [lu] | 30 j, 10 $ de frais, jusqu'à 20 % de remise en stock, soldes non repris [lu] | Non | **Oui** (Shop Pay en plusieurs fois) |
| 4 | **Mr. Peanut's** (mrpeanutspetcarriers.com) | USA (Nevada) | Marque | Gold Series Expandable **n°1 des ventes de la boutique** ; **430 avis** (4,9) | **170,95 €** affichés depuis la Belgique ; **129 $** chez les revendeurs US [lu] ; pas de barré | Gratuite aux USA, « ship the same or following day » [lu] ; rien près du bouton | 30 j, étiquette de retour facturée [lu] | Non | **Oui** (Shop Pay en plusieurs fois) |
| 5 | **Wild One** (wildone.com) | USA | Marque DTC (chien d'abord, sac chien et chat) | Travel Carrier **n°8 des ventes de la boutique** ; **340 avis** (4,5) ; « Back in Stock » | **145 $**, pas de barré | Gratuite dès 90 $ (bandeau) ; « **5-9 business days** » dans l'accordéon fermé « Shipping & Returns » | 30 j si non utilisé ; retour payé par le client, sauf option « Checkout+ » à 2,99 $ | Non | **Oui** (Shop Pay en plusieurs fois) |
| 6 | **Sherpa** (sherpapet.com) | USA | Marque historique du sac cabine | Aucun avis sur la fiche ; le tri des ventes n'est pas appliqué par le site (même ordre en tri par prix) ; Amazon UK : Original Deluxe **12 788 avis** (n°64 des « Cat Carriers ») | **69,99 $**, pas de barré (épuisé en Medium noir) | « **Estimated Delivery: Nov 3 - Nov 7** » juste sous le bouton (une date, pas un nombre de jours) | Non relevé | Non observé (épuisé) | Non observé |
| 7 | **Kittyrama** (kittyrama.com) | Royaume-Uni | Marque design britannique | Aucun avis sur la fiche ; classement illisible (grille chargée en JavaScript) ; Amazon UK : n°31 des « Cat Carriers », **108 avis** | **59,99 £** (variante nommée « Sale », pas de barré) | Rien sur la fiche ; « dispatch orders within 24 hours », Royal Mail suivi [lu] | Non relevé | Non observé (panier resté vide) | Non observé |

**Le-sac-chat (rappel du brief)** : 54,99 à 129,99 €, best-seller à 69,99 € ; livraison gratuite, 8 à 15 j en réalité ; retours 14 j ; garantie 2 ans ; Klarna au checkout. Le premier relevé notait un prix barré (87,49 €) et un minuteur de 10 min au panier.

---

## 2. Fiches par concurrent

### 1. Lollimeow, USA
- **Fiche** : https://lollimeowpet.com/products/canvas-bubble-and-breathable-capsule-portable-pet-backpack-large
- **Preuve [vu]** : classement des ventes : gilet pour chat, puis **ce sac à bulle**, puis le sac à bulle extensible ; l'ordre par défaut est différent. 4,81/5 sur 88 avis (74 à 5 étoiles). Sur Amazon US, le sac à bulle Lollimeow (B092CJTM4D) affiche « 400+ bought in past month » et 1,4K notes.
- **Offre [vu]**
  - 59,99 $ prix seul (Khaki ou DarkGrey), sans barré, sans pack, sans remise sur la quantité, sans cadeau.
  - Newsletter sans remise : « Be the first to know about new collections and exclusive offers. »
  - Vend des pièces détachées : bulle de rechange 12 $, tapis 12 $, mini-ventilateur 14,99 $.
- **Gamme [vu, collection]** : 29,99 $ (sac ventilé) → 36,99 à 39,99 $ (bulle, fenêtre carrée) → 44,99 à 46,99 $ (extensibles, gros chats) → **59,99 $ (ce sac, « holds up to 26lbs »)** → 69,99 $ (sac à roulettes). Ce qui fait monter le prix : le poids du chat, l'extension, les roulettes.
- **Garantie** : rien sur la fiche [vu] ; « You can return it for 100% money back within 30 days of purchase », retour à la charge du client [lu : `/policies/refund-policy`].
- **Accroche au-dessus du bouton [vu]** : aucune (titre, « 88 reviews », « Regular price €53,95 EUR », couleur, quantité). Juste sous le bouton : « 🐱【 LARGE SIZE & ROMMY SPACE】 This pet backpack is designed for small dogs and fat cats. It holds up to 26lbs of pets… Most airline approved under seat. »
- **Livraison** : aucun délai visible [vu] ; politique de livraison vide [lu].
- **Panier [vu]** : fenêtre « Item added to your cart » (thème Dawn) : produit, « View cart (1) », « Check out », « Continue shopping ». Pas de minuteur, pas de vente additionnelle, pas de barre de livraison, pas de réassurance.
- **Checkout [vu, États-Unis]** : express PayPal et Google Pay ; carte (Visa, Mastercard, Amex, Discover, JCB, Diners), PayPal. Pas de paiement fractionné. La Belgique fait partie des 51 pays livrés.

### 2. Petsfit, USA
- **Fiche** : https://petsfit.com/products/petsfit-wildpath-pet-carrier-backpack-for-hiking
- **Preuve [vu]** : classement des ventes : **WILDPATH n°1**, sac à dos souple n°2, sac extensible « airline approved » n°3 ; l'ordre par défaut est différent. 5,0/5 sur 9 avis. Sur Amazon US, Petsfit place 4 sacs dans le top 100 « Cat Carriers » (n°20 : 1 085 avis ; n°52 : 1 547 avis ; n°79 ; n°93) et son sac à dos chien et chat (57,90 $) affiche « 200+ bought in past month ».
- **Offre [vu]**
  - 106,99 $ sans barré, avec **« Coupon: Apply 15% coupon »** à cocher sous le prix (soit 90,94 $ si on coche).
  - **Pop-up contre l'e-mail** : « Unlock an Exclusive 12% off Discount Code, and You'll Be the First to Hear about Giveaways, Promotions… Sign up for PETSFIT now! »
  - Pas de pack sur la fiche, pas de cadeau, pas de remise sur la quantité.
- **Gamme [vu, panier]** : sac à dos extensible chien et chat dès 50,99 $ → sac à dos souple dès 53,65 $ → WILDPATH 106,99 à 114,99 $ (version deux animaux). Ce qui fait monter le prix : l'usage randonnée (rangements, ceinture, base imperméable) et le nombre d'animaux.
- **Garantie [vu]** : « Comprehensive Return Policy. You can request a return within 30 days from the date you received the product. » [lu] « absolute satisfaction guarantee » sans durée ; retour payé par le client sauf défaut.
- **Accroche au-dessus du bouton [vu]** : « Coupon: Apply 15% coupon ». Sous le bouton : « CARRY ALL NECESSITIES FOR THE HIKE IN ONE PACK? »
- **Livraison [vu]** : bandeau « Free Shipping to Europe & United States » ; bloc « Fast & Free Shipping. We ship from 10 warehouses and delivery within 3-7 business days. » sous la description (« Why You'll Love it »).
- **Panier [vu]** : tiroir « 1 product in your cart », **« YOU MAY ALSO LIKE »** (6 sacs de 50,99 à 114,99 $), « Total: $106.99. Tax included. Shipping calculated at checkout. », « VIEW CART », « CHECKOUT ». Pas de minuteur, pas de barre.
- **Checkout [vu, États-Unis]** : express PayPal et Google Pay ; carte, PayPal, « Cards and Local Payment Methods » (+40, dont Afterpay) ; option « Add tip. Show your support for the team at PETSFIT ».

### 3. Sturdi Products, USA
- **Fiche** : https://sturdiproducts.com/products/sturdibagpro
- **Preuve [vu]** : classement des ventes : tige de rechange, coussins, hamac, puis **SturdiBag Pro** (1er sac), puis SturdiBag Pro Luxe ; l'ordre par défaut est différent. 4,6/5 sur 144 avis. La fiche se dit « Wirecutter top pick » (déclaré). [lu] marque fondée en 1993.
- **Offre [vu]**
  - Cube 53,64 €, Medium 56,73 €, Large 64,92 €, XL 90,01 € depuis la Belgique ; **59 $** au checkout américain pour le Cube. Medium et Large épuisées le 29-10.
  - La description dit : « **This clearance item is final sale and not eligible for return or exchange.** » Le modèle est en liquidation (le Pro Luxe est 5e des ventes).
  - **Pack « Add Bundle To Cart »** : sac + litière portable SturdiBox (7,27 €) + gilet et laisse (14,55 €) = **75,46 €, soit exactement la somme des trois prix : 0 % d'économie** (calcul).
  - Sous le bouton : « Only 4 items left in stock! » (stock Shopify, invérifiable).
- **Gamme** : la montée se fait par la **taille** (Cube → XL) ; l'XL n'est pas admis en cabine (« excluding XL and XXL sizes »).
- **Garantie [vu]** : icônes « Free Shipping over $100 · Hassle-Free Returns · Loved By Pets » sous le bouton. [lu] retours 30 j après l'achat, 10 $ de frais retenus, remise en stock jusqu'à 20 %, articles soldés non repris. Page « Warranty » non lue.
- **Accroche au-dessus du bouton [vu]** : « If the color/size you need is sold out please select it and click the Notify Me button to be notified when back in stock! »
- **Livraison** : « Free Shipping over $100 » sous le bouton [vu] ; « Orders under $100 ship for a flat-rate fee of $10.00 », « Ground shipping can take up to 7 days for delivery » [lu : `/policies/shipping-policy`].
- **Panier [vu]** : page panier : produit, « Discount », « Estimated total €53,64 EUR. Taxes and shipping calculated at checkout. », « Check out », « **You may also like** » (laisse 9,08 €, chenil 125,47 €, griffoirs 18 à 23 €). Pas de minuteur.
- **Checkout [vu, États-Unis]** : express PayPal et Google Pay ; carte, **Shop Pay « Pay in full or in installments »**, PayPal.

### 4. Mr. Peanut's, USA
- **Fiche** : https://mrpeanutspetcarriers.com/products/expandable-airline-capable-tote
- **Preuve [vu]** : classement des ventes : **Gold Series Expandable n°1**, Low Profile n°2, alèses n°3 ; l'ordre par défaut est différent (cartes cadeaux en tête). 4,9/5 sur 430 avis.
- **Offre [vu]**
  - 170,95 € affichés depuis la Belgique, sans barré ; 129 $ chez les revendeurs américains [lu : alphapaw.com, reach.dog].
  - Bandeau : « Save Up To 20% on Your Favorite Brands | Discount Auto Applied | Spend > $100 and Get a Free E-Gift Card ».
  - **Cadeau à seuil ajouté tout seul au panier** : une ligne « 🎁 E-Gift (100% off) €0,00 · $10 » (carte cadeau de 10 $ dès 100 $).
  - **Pack « Bundles That Make Cents! Save 15% on Each Item! »** : sac + alèses gel + gourde + gamelle pliable = **191,33 € au lieu de 217,80 €, soit 12,2 % d'économie réelle** (calcul : 26,47 / 217,80), pas 15 %.
  - Au checkout américain, le total de 2 articles affiche 150,90 € barré puis 140,95 € ; l'écart de 9,95 € correspond probablement à la carte cadeau remisée à 100 % (libellé non lisible dans le texte relevé).
  - [lu, recherche web] alèses et gamelle offertes pour tout sac acheté en direct : pas vu sur la fiche le 29-10.
- **Gamme [vu]** : Prints Edition 87,95 € → Gold Series Mini 159,95 € → Gold Series V3.0 164,95 € → Expandable V3.0 170,95 € ; base à roulettes 89,06 € (barré 98,95 €) ; Big Apple XL à 139 $ [lu]. Ce qui fait monter le prix : la taille du chat (Mini → XL), l'extension, les roulettes.
- **Garantie** : rien sur la fiche [vu] ; retours 30 j après l'achat, étiquette facturée au prix coûtant [lu : `/policies/refund-policy`].
- **Accroche au-dessus du bouton [vu]** : encadré « Highly rated by customers for: Product Quality, Cat Comfort, Customer Service Quality » entre les avis et le prix.
- **Livraison** : rien près du bouton, l'onglet « SHIPPING & RETURNS » renvoie à la politique [vu] ; « free ground shipping on all USA orders », « All orders ship the same or following day from Henderson, NV » [lu : `/policies/shipping-policy`].
- **Panier [vu]** : tiroir : carte cadeau offerte, sac, « ADD ORDER NOTE », « Subtotal €170,95. Tax included. Shipping calculated at checkout. », « VIEW CART », « CHECKOUT ». Pas de minuteur, pas de barre.
- **Checkout [vu, États-Unis]** : express PayPal et Google Pay ; carte, **Shop Pay en plusieurs fois**, PayPal, crypto (USDC).

### 5. Wild One, USA
- **Fiche** : https://wildone.com/products/pet-travel-carrier
- **Preuve [vu]** : Travel Carrier **n°8 du classement des ventes**, derrière le harnais, le collier, les sacs à crottes et leur pochette, la laisse, un jouet et des lingettes ; l'ordre par défaut est différent. 4,5/5 sur 340 avis. Bandeau « ✈️ BACK AGAIN: The Travel Carrier », pastille « Back in Stock ».
- **Offre [vu]**
  - 145 $ prix seul, sans barré, un seul coloris (noir).
  - « **Upgrade Your Order** » sous le bouton : harnais 48 $.
  - **Au panier : « Checkout+ · Free return shipping + package protection · $2.99 »**, bouton principal « CHECKOUT+ | $147.99 », et un lien « Checkout without free return shipping & package protection ». L'option est donc pré-sélectionnée.
  - Pas de pack, pas de cadeau, pas de remise de bienvenue vue.
- **Gamme** : un seul sac (145 $).
- **Garantie** : aucune promesse sur la fiche [vu] ; accordéon : « Items may be returned or exchanged within 30 days of delivery if they have not been used » [vu] ; retour à la charge du client, étiquette prépayée seulement avec Checkout+ [lu : `/policies/refund-policy`].
- **Accroche [vu]** : « Back in Stock » au-dessus du bouton ; sous le bouton : « Airline Compliant: Fits comfortably under the seat in front of you / Home Away from Home: Opens into a canopy bed with an interior mat / Designed for Travel: Shoulder strap turned leash for quick transitions » ; visuel « For dogs up to 16 lbs (7 kg) ».
- **Livraison [vu]** : bandeau « 🚚 FREE Shipping on Orders $90+ » ; dans l'accordéon fermé : « Nothing stands between you and your order except 5-9 business days. Need it sooner? … Expedited shipping at checkout for delivery in 2–4 business days. » Le texte de la page contient aussi la barre du tiroir « You are $90.00 away from FREE SHIPPING! » (tiroir non affiché, l'ajout a ouvert la page panier).
- **Panier [vu]** : page panier : produit, « Gift Note », « Estimated total $145.00 », Checkout+ à 2,99 $, **boutons express Shop Pay et Google Pay**. Pas de minuteur.
- **Checkout [vu, États-Unis]** : 147,99 $ pour 2 articles (sac + Checkout+) ; express PayPal et Google Pay ; carte, **Shop Pay en plusieurs fois**, PayPal.

### 6. Sherpa, USA
- **Fiche** : https://sherpapet.com/products/sherpa-original-deluxe-travel-bag-pet-carrier
- **Preuve** : aucun avis sur la fiche [vu]. Sur la collection `sh-all-products`, le tri best-selling, le tri par défaut et le tri par prix croissant donnent le même ordre : le site n'applique pas le tri, je n'en tire rien [vu]. Amazon UK : Original Deluxe n°64 des « Cat Carriers », 4,6/5 sur **12 788 avis**, 53,50 £ [vu].
- **Offre [vu]** : 69,99 $ prix seul ; Medium noir « Sold out » le 29-10 ; pop-up « Lets get in touch! Sign up for our newsletter to hear about exclusive offers! » sans remise ; « You May Also Like ».
- **Gamme [vu]** : To Go 39,99 $ → Lattice Stitch 49,99 $ → Element 54,99 $ → Duffel Backpack 62,99 $ → Luxe Tote 64,99 $ → Original Deluxe 69,99 $ → Elevation Backpack 76,99 $ → Forma Frame crash-testé 117,99 $. Ce qui fait monter le prix : le crash-test et le design.
- **Garantie** : la fiche dit « part of our Guaranteed On Board program » et la photo porte le badge [vu]. [lu, recherche web : presse 2009-2010, The Points Guy 2022] si l'animal est refusé à l'embarquement à cause du sac, la marque rembourse le billet du passager et celui de l'animal, sur formulaire et pour une liste de compagnies.
- **Livraison [vu]** : « **Estimated Delivery: Nov 3 - Nov 7** » juste sous la zone du bouton.
- **Panier et checkout** : non observés : la variante par défaut est épuisée (pas de bouton) et `/checkout` renvoie une page 404. Site multi-marques (FurHaven, SmartyKat, goDog, Sherpa, Treatly).

### 7. Kittyrama, Royaume-Uni
- **Fiche** : https://kittyrama.com/products/kittyrama-slate-cruiser-caravan-cat-carrier-and-hideaway
- **Preuve** : aucun avis sur la fiche et grille de collection chargée en JavaScript : pas de classement lisible [vu]. Amazon UK : « Kittyrama Soft-Sided Cat Carrier with Expandable Hideaway » n°31 des « Cat Carriers », 4,6/5 sur 108 avis, 59,99 £ [vu]. Bandeau « As Seen In VOGUE », « vet approved, award-winning » (déclaré).
- **Offre [vu]** : 59,99 £ prix seul ; le modèle Capri Nights est à 54,99 £ (« NEW ») ; colliers 11,99 à 12,99 £ et médaillon 4,99 £ en « You might also like » ; newsletter sans remise.
- **Accroche au-dessus du bouton [vu]** : « Meet the cat carrier your cat won't hate. This soft-sided 2-in-1 carrier and hideaway comes with four ways in… Our vet recommended carriers are: Airline capable, Easy to clean, Expandable and Foldable. Size: 44 x 28 x 28 cm / 17.3 x 11 x 11 in. Independently tested to carry up to 10 kg / 22 lbs. »
- **Livraison** : rien sur la fiche [vu] ; « We do our best to dispatch orders within 24 hours », Royal Mail suivi [lu : `/policies/shipping-policy`].
- **Panier et checkout** : non observés : le panier est resté vide après le clic dans le Chrome caché.

### Écartés, pas trouvés et repères
- **Royaume-Uni : aucun spécialiste du sac à dos pour chat en direct avec une preuve de ventes.** Le marché passe par Amazon.co.uk, Pets at Home, The Range et ManoMano [lu]. Kittyrama est la seule marque britannique retenue, et elle vend un sac-cabane, pas un sac à dos.
  - **Travfurler** (619 avis Trustpilot, « Southampton, UK ») : le domaine est parqué (redirection vers `/lander`) [vu].
  - **Morpilot**, marque n°1 des sacs sur Amazon UK : son sac à ouverture par le haut (B07MGH27ZS, 27,99 £) a 17,9K avis et 1K+ achats le mois dernier [vu]. Mais morpilot.com est une boutique sans rapport (supports de pompes, mousseurs à lait) [vu].
- **Canada : aucune boutique canadienne spécialisée trouvée.** Les généralistes revendent Travel Cat : Pet Valu (Fat Cat 179,99 $ CA) et Critter's Pet (Fat Cat 199,99 $ CA, livraison gratuite dès 69 $ CA) [lu, recherche web].
- **Australie : Petfection Corner** (petfectioncorner.com.au, Sydney) : animalerie généraliste, dropshipping probable (entrepôt logistique externe à Villawood). Son sac à dos pliable est **15e du classement des ventes de toute la boutique** (l'ordre par défaut est différent) [vu] ; 6 avis ; 37,55 A$ (32,97 à 37,95 A$ selon la couleur) ; **« Sold out » le 29-10**, donc panier non observé. Sur la fiche : « Free Standard Shipping on Eligible Orders of A$59 or More Australia-Wide », « Satisfied or Refund. 30 Days money back guarantee », « Receive 75 points for buying this item », et dans l'accordéon « Delivery and Shipping » : « Standard delivery usually takes 2–8 business days… Express delivery usually takes 1–5 business days » [vu]. [lu, recherche web] les vendeurs australiens affichent Afterpay en 4 fois (Paydaydeals : « Pay in 4 interest-free payments of $12.00 » ; MyDeal : Ibiyaya 85 $ en 4 × 21,25 $).
- **Halinfer** : pas de boutique en direct, seulement Amazon, Chewy et Walmart [lu].
- **Pecute**, n°2 des sacs à dos sur Amazon US et UK : pas de boutique en direct trouvée [vu, DNS].
- **Texsens**, n°1 des sacs à dos sur Amazon US (3K+ achats/mois) : texsens.com (Shopline) vend en direct, mais le lien « bubble backpack » mène à la **bulle de rechange** (8,90 €, 0 avis). La page d'accueil montre une rubrique « BEST SELLERS » choisie par la marque avec 3 sacs à dos de 24,95 à 35,90 €, la pop-up « GET 10% OFF YOUR FIRST ORDER! » et les icônes « Fast Shipping · 30-day returns · Secure payments » [vu]. Le leader d'Amazon vend sur Amazon.
- **Pet Gear** (petgearinc.com, site maison) : vend surtout des poussettes ; sa rubrique « Best Sellers » est choisie par la marque, pas triée (poussettes, rampes, « Pet Gear Car Seat/Carrier » 27 $, « VIEW 360 Pet Carrier and Car Seat » 42,46 $), tout à -28 ou -30 % (« Fall Savings »), aucun sac à dos ; « Order by 11 AM EST Monday - Friday, ships same day. » [vu]. Amazon US : n°86 des « Cat Carriers », 26 avis.
- **Repère de prix UK, Pets at Home** [vu] : la recherche « cat backpack » renvoie 58 résultats et aucun sac à dos dans les 40 premiers (sacs, paniers et caisses de 10 £ à 60 £ : panier MDC 10 £, Moderna 15 £, 3 Peaks 25 £, RAC 36 à 48 £, Catit Cabrio 43 £, Catit PIXI 60 £) ; le sac pliant de la marque coûte 18 £ (max 7 kg) ; « Free standard delivery: over £40 », « Next day delivery mainland UK: order by 8pm ».
- **Repère de prix US, Chewy** [lu, recherche web ; Chewy renvoie un 429 au Chrome caché] : sacs à dos pour chat de 24,99 $ (PetAmi) à 169,99 $ (Travel Cat Transpurrter) ; bulle Frisco (marque de Chewy) environ 33 à 36 $, Frisco extensible 41,99 $ ; un « Chewy Price » affiché à côté d'un « List Price » plus haut.

---

## 3. Amazon.com et Amazon.co.uk : repères de volume

Relevé le 29-10 [vu]. Le badge « X+ bought in past month » est un minimum. Les 5 premiers sacs viennent du classement Best Sellers « Cat Carriers ». Les 5 premiers sacs à dos viennent de la recherche « cat backpack carrier », classés par badge d'achats ; leur rang vient de la catégorie « Dog Carrier Backpacks », où Amazon les range. Délai mesuré depuis le jeudi 29-10, pour le code postal 10001 ou EC1A 1BB.

**Amazon.com : 5 premiers sacs souples**

| Rang « Cat Carriers » | Produit (ASIN) | Achats le mois dernier | Prix (barré) | Note | Avis | Délai affiché | Mis en avant |
|---|---|---|---|---|---|---|---|
| #1 | Vceoa 17.5"x11"x11" Pet Carrier (B07ZPPSR2L) | **10K+** | 19,99 $ | 4,8 | 38 191 | « FREE delivery Tuesday, November 3 » (5 j) au-delà de 35 $ ; Prime : « Tomorrow » ; « Order within 10 hrs 8 mins » | Dimensions dans le titre ; max 16 lbs ; « Fits for under-seat dimensions of most airlines » |
| #2 | Cat Dog Carriers Soft-Sided… up to 16lbs TSA Airline Approved (17x11x11) (B0BTYQZP78) | **10K+** | 17,98 $ (19,98 $) | 4,7 | 5 854 | idem | Poids, « TSA Airline Approved », dimensions |
| #3 | LEHNI Soft-Sided… Up to 16 Lbs, TSA Airline Approved (B0DQ8FDJXG) | **7K+** | 17,99 $ (19,99 $) | 4,6 | 2 271 | idem | Poids, cabine |
| #4 | GAPZER Pet Carrier for Large Cats up to 20lbs (B09MJ131L5) | **2K+** | 29,99 $ ; « Save 5% on 2 select item(s) » | 4,5 | 10 972 | « FREE delivery Tuesday, November 3 » | **Gros chats 20 lbs (9 kg)**, « HIGHER AND WIDER », stores occultants |
| #5 | Henkelion… (Up To 15lbs), TSA Airline Approved (B07JZ31KX9) | **6K+** | 23,48 $ ; « Apply 15% coupon » | 4,6 | 53 376 | idem ; Prime : demain 30 octobre | Cabine, poids |

**Amazon.com : 5 sacs à dos les plus achetés**

| Rang « Dog Carrier Backpacks » | Produit (ASIN) | Achats le mois dernier | Prix (barré) | Note | Avis | Délai affiché | Mis en avant |
|---|---|---|---|---|---|---|---|
| #1 | Texsens Innovative Traveler **Bubble** Backpack (B07KHPLFMS) | **3K+** | 25,64 $ (26,99 $) | 4,6 | 12 535 | mardi 3 novembre ; Prime : demain | Bulle ; « cats up to 18-pounds » ; dimensions |
| #2 | Pecute Cat Backpack, Large Space Cat **Bubble** Backpack (B0F7XJHX9L) | **1K+** | 39,99 $ ; coupons « Save 5% at checkout », « 10% off with qualifying purchase » | 4,7 | 807 | mardi 3 novembre ; Prime : demain | Bulle, grand volume, store anti-UV, fermetures verrouillables |
| #6 | Cat Backpack Carrier Breathable… (B07PWSWR7C) | **900+** | 22,98 $ (24,99 $) | 4,3 | 5 161 | mardi 3 novembre | Bulle transparente, jusqu'à 15 lbs |
| #5 | Cat Backpack… Large Space **Bubble**… up to 15lbs (B0BR7LHM3V) | **800+** | 34,99 $ (37,98 $) ; « Save 5% on 2 » | 4,5 | 1 739 | mardi 3 novembre | Bulle, pliable, poids |
| #4 | Cat Carrier Backpack, **Expandable** … Up to 18 Lbs (B09YYKFLMQ) | **800+** | 39,99 $ ; **« Save 5% on 2 / 8% on 3 / 10% on 5 »** | 4,6 | 2 080 | mardi 3 novembre | Extensible, 18 lbs, 4 entrées |

**Amazon.co.uk : 5 premiers sacs souples** (le n°1 du classement, la caisse rigide Amazon Basics à 27,28 £ et 64 184 avis, n'est pas un sac)

| Rang « Cat Carriers » | Produit (ASIN) | Achats le mois dernier | Prix (barré) | Note | Avis | Délai affiché | Mis en avant |
|---|---|---|---|---|---|---|---|
| #2 | Soft Sided Portable Cat Carrier… Airline Approved (B0DV3R9K31) | **900+** | 12,99 £ (3 offres dès 10,99 £) ; « Save 5% on any 4 » | 4,4 | 389 | « FREE delivery Sunday, 1 November on your first order » (3 j) ; « Order within 3 hrs 38 mins » | Cabine ; **jusqu'à 10 kg** |
| #3 | Soft-Sided Foldable… Airline Approved (B0CC96YXR4) | **700+** | 10,77 £ (17,99 £) ; « Save 5% on any 4 » | 4,4 | 1 221 | dimanche 1er novembre | Cabine ; jusqu'à 10 kg |
| #4 | Soft Sided Foldable… Cat Basket of 17 lbs Airline Approved (B0DBQJ24FP) | **200+** | 15,99 £ ; « Save 5% on any 4 » | 4,4 | 2 230 | dimanche 1er novembre | Poids dans le titre, cabine |
| #5 | pecute Cat Carrier Airline Approved, Extra Stable (B0DF7LC63N) | pas de badge | 21,99 £ (27,99 £) ; « Save 5% at checkout » | 4,3 | 1 515 | dimanche 1er novembre | Liste de compagnies aériennes, armature acier |
| #6 | Soft Sided… Puppy Basket of 16 lbs Airline Approved (B0DY3XTVMD) | **200+** | 15,99 £ ; « Save 5% on any 4 » | 4,6 | 302 | dimanche 1er novembre | Poids, cabine |

**Amazon.co.uk : 5 sacs à dos les plus achetés**

| Rang « Dog Carrier Backpacks » | Produit (ASIN) | Achats le mois dernier | Prix | Note | Avis | Délai affiché | Mis en avant |
|---|---|---|---|---|---|---|---|
| #7 | Conlun Cat Backpack… Fit Up to 7kg, **Expandable** & Foldable (B0F7LN3QFB) | 100+ | 18,99 £ ; « Save 5% on any 4 » | 4,6 | 127 | dimanche 1er novembre | 7 kg, extensible |
| #4 | **Expandable** Cat Carrier Backpack No Tools Required… up to 8KG (B0G3VMK8R9) | 100+ | 28,89 £ | 4,5 | 28 | lundi 2 novembre | 8 kg, extensible |
| #11 | Knupis Cat Carrier Backpack… up to 7 kg (B0H8P82Q8X) | 100+ | 25,99 £ | 4,5 | 63 | mardi 3 novembre | 7 kg, toit enroulable |
| #2 | pecute Cat Backpack Large Space, **Bubble** (B0FVXHTV8Q) | 50+ | 45,99 £ | 4,7 | 1 495 | dimanche 1er novembre ; « Only 13 left in stock. » | Bulle, moins de 5 kg |
| #12 | Morpilot Cat Backpack… 7 kg (B0DNMLDZWY) | 50+ | 27,50 £ | 4,6 | 12 410 | vendredi 6 novembre depuis l'étranger, mardi 3 au plus vite | 7 kg, dimensions |

**Ce que disent ces quatre tableaux**
- **Le sac souple écrase le sac à dos en volume.** Les 5 premiers sacs souples américains totalisent au moins 35 000 achats par mois, les 5 premiers sacs à dos au moins 6 500. Au Royaume-Uni, c'est au moins 2 000 contre 400. Selon ces badges, le marché américain pèse plus de dix fois le britannique.
- **Les prix de volume sont bas** : 17,98 à 29,99 $ pour les sacs, 22,98 à 39,99 $ pour les sacs à dos ; 10,77 à 21,99 £ et 18,99 à 45,99 £ au Royaume-Uni. Le Navigator de Travel Cat, à 159,95 $, ne dépasse pas 200+ achats par mois sur Amazon US (n°74 des « Cat Carriers »).
- **Mis en avant, presque toujours** : le poids maximal du chat (lbs ou kg) et la cabine (« Airline Approved », « 17x11x11 ») dans le titre. La bulle sur les sacs à dos américains (4 sur 5). L'extension apparaît peu chez les sacs (0 sur 5 en tête) et davantage chez les sacs à dos britanniques (2 sur 5).
- **Les remises sont des coupons ou des remises sur la quantité**, pas un barré permanent : 11 annonces sur 20 portent un coupon ou une remise sur la quantité (« Save 5% on any 4 », « 5% on 2 / 8% on 3 / 10% on 5 »), 7 sur 20 un prix catalogue barré.
- **Le délai est une date** sur les 20 annonces (3 à 5 jours, 8 depuis l'étranger, le lendemain avec Prime), souvent avec l'heure limite de commande.

---

## 4. Synthèse

### Ce que les gagnants de ces marchés font tous
**Offre**
1. **Pas de prix barré permanent sur la fiche** : 0 sur 7 boutiques en direct (59,99 $, 106,99 $, 59 $, 170,95 €, 145 $, 69,99 $, 59,99 £). Les remises sont conditionnées : coupon à cocher (Petsfit 15 %), remise appliquée au checkout et carte cadeau dès 100 $ (Mr. Peanut's), remise contre l'e-mail (Petsfit 12 %, Texsens 10 %). Sur Amazon : coupons et remises sur la quantité (11 annonces sur 20).
2. **Retours de 30 jours, payés par le client** : 30 jours chez les 6 boutiques qui l'écrivent (Lollimeow, Petsfit, Sturdi, Mr. Peanut's, Wild One, Petfection Corner) ; retour à la charge du client chez les 5 dont j'ai lu la politique (pas Petfection Corner). Le retour gratuit est soit réservé aux défauts, soit vendu (Wild One, 2,99 $).
3. **Une montée en gamme qui s'explique par le chat ou l'usage** : poids et taille (Lollimeow « up to 26lbs », Sturdi Cube → XL, Mr. Peanut's Mini → Big Apple XL), extension, roulettes, randonnée (Petsfit), crash-test (Sherpa Forma Frame 117,99 $).
4. **Le poids du chat et la cabine écrits en clair** : Kittyrama « Independently tested to carry up to 10 kg », Wild One « up to 16 lbs (7 kg) », Lollimeow « holds up to 26lbs », et les titres Amazon.
5. **Aucune garantie longue affichée** : personne n'affiche 2 ans. Sherpa a mieux que ça côté cabine : le remboursement du billet si l'animal est refusé à bord (« Guaranteed On Board »).

**Panier**
1. **Aucun minuteur** : 0 sur 5 paniers observés, et sur Amazon le seul compte à rebours est l'heure limite de livraison.
2. **D'autres produits proposés au panier chez 2 sur 5** : « YOU MAY ALSO LIKE » (Petsfit, 6 produits) et « You may also like » (Sturdi, 4). Ailleurs, la proposition est sur la fiche (Wild One « Upgrade Your Order », pack de Mr. Peanut's), et Mr. Peanut's ajoute d'office sa carte cadeau au panier. Lollimeow ne propose rien.
3. **Pas de barre de livraison affichée dans les paniers vus** ; Wild One en a une dans son tiroir.

**Checkout**
1. **PayPal et Google Pay en express : 5 sur 5.**
2. **Shop Pay en plusieurs fois : 3 sur 5** (Sturdi, Mr. Peanut's, Wild One). Klarna et Affirm n'apparaissent sur aucun checkout américain vu ; Afterpay n'apparaît que noyé dans la passerelle de Petsfit. **Le paiement fractionné n'est mis en avant sur aucune fiche (0 sur 7).**

### Ce qui diffère de la France
1. **Le volume est sur Amazon, à bas prix.** En France, Zoomalia vend le Timon à 39,99 € et le Dora à 24,99 €. Aux États-Unis et au Royaume-Uni, ce rôle revient à Amazon : sacs à 18-30 $, sacs à dos à 23-40 $, de 10 000 à 800 achats par mois aux États-Unis. Les marques en direct vendent 1,5 à 7 fois plus cher (Lollimeow 59,99 $ face à des sacs à dos à 23-40 $ ; Wild One 145 $ face à des sacs à 18-30 $), avec 9 à 430 avis sur leur site.
2. **Les remises se font par coupon, pas par barré.** Les gagnants du premier relevé n'ont pas de barré non plus, mais leurs remises sont datées (Travel Cat, Zoomalia). Les anglophones utilisent des coupons à cocher et des remises sur la quantité, copiés d'Amazon, et aucune date de fin.
3. **Le délai est plus court et rarement près du bouton.** Les trois gros vendeurs français l'affichent près du bouton ; chez les anglophones, une seule boutique sur sept le fait (Sherpa, avec une date). Les autres le mettent dans un bloc ou un accordéon fermé (3 à 9 jours ouvrés). Amazon impose la date exacte sur 20 annonces sur 20.
4. **Les retours de 30 jours sont la norme**, contre 14 jours chez les dropshippers français, mais toujours payés par le client. Wild One vend le retour gratuit 2,99 $, comme Chatounette son « assurance retour » à 4,90 €.
5. **Shop Pay en plusieurs fois remplace Klarna** aux États-Unis ; en Australie, c'est Afterpay [lu].
6. **Au Royaume-Uni, le sac à dos pour chat est marginal** : Pets at Home n'en montre aucun, les 5 premiers sur Amazon UK font au moins 400 achats par mois au total, et la seule marque britannique trouvée vend un sac-cabane.

### Ce que le-sac-chat devrait copier (vu chez des vendeurs prouvés)
1. **Retirer le minuteur du panier** : aucun des 5 paniers anglophones n'en a, ni aucun des 10 paniers du premier relevé qui prennent des commandes.
2. **Passer les retours à 30 jours**, retour à la charge du client sauf défaut, comme Lollimeow, Petsfit, Sturdi, Mr. Peanut's et Wild One.
3. **Remplacer le barré permanent par une remise que le client déclenche** : coupon à cocher sur la fiche (Petsfit) ou remise sur la quantité (Amazon : « 5% on 2 / 8% on 3 / 10% on 5 »).
4. **Afficher la vraie date de livraison sous le bouton**, comme Sherpa (« Estimated Delivery: Nov 3 - Nov 7 ») et Amazon. Avec 8 à 15 jours réels, cette date sera plus lointaine que la leur, mais elle sera vraie.
5. **Pour un cadeau, prendre le modèle de Mr. Peanut's** : un seuil réel (100 $) et un cadeau ajouté tout seul au panier. Pour un pack, afficher « prix du pack / somme des prix séparés » avec l'économie réelle (Mr. Peanut's : 191,33 € au lieu de 217,80 €, -12 %).
6. **Écrire le poids maximal du chat, les dimensions et « cabine » au-dessus du bouton**, comme Kittyrama (« jusqu'à 10 kg ») et les titres Amazon.
7. **Garder** Klarna au checkout, PayPal et Google Pay en express, un accessoire proposé au panier et la garantie 2 ans, que personne n'affiche.

### À ne pas copier
- « **Only 4 items left in stock!** » (Sturdi) et « **Only 13 left in stock.** » (Amazon) : un stock réel chez eux, un mensonge chez un dropshipper (gate HALAL).
- **L'option payante pré-sélectionnée** de Wild One (Checkout+ à 2,99 $, à décocher par un lien) : elle ne passe pas la règle de transparence.
- « **Save 15% on Each Item!** » quand l'économie réelle du pack est de 12 % (Mr. Peanut's) : annoncer le pourcentage calculé.

---

## Annexe : fichiers de preuve

Dossier : ``. Chaque concurrent a son sous-dossier (`lollimeowpet.com/`, `petsfit.com/`, `sturdiproducts.com/`, `mrpeanutspetcarriers.com/`, `wildone.com/`, `sherpapet.com/`, `kittyrama.com/`, `petfectioncorner.com.au/`, `texsens.com/`, `morpilot.com/`), qui contient :
- `0-arrivee.png`, `1-fiche-top.png`, `2-fiche-bouton.png`, `2b-fiche-sous-bouton.png` : la fiche ;
- `3-panier.png`, `3b-panier-bas.png` : le panier (vide pour Sherpa, Kittyrama et Petfection Corner, voir les fiches) ;
- `4a-checkout-pays-ip.png`, `4-checkout.png` : le checkout, avant et après le passage du pays sur les États-Unis ;
- `fiche-body.txt`, `fiche-atc-context.txt`, `fiche-accordions.txt`, `popup.txt`, `panier.txt`, `checkout.txt` : le texte brut ;
- `bs.html`, `df.html`, `bestselling.txt`, `default.txt` : les deux classements (Sherpa : sous-dossier `sh-all/`, avec `pa.html` pour le tri par prix) ;
- `log.txt` : le journal du relevé, avec le compteur de 429.

Amazon : `amazon/` (classements `us-bs-carriers.json` et `uk-bs-carriers.json`, fiches `us-pdp*.json` et `uk-pdp*.json` avec une capture par ASIN, recherches `us-search-backpack.*` et `uk-search-backpack.*`). Repères : `reperes/` (Pets at Home). Scripts : `shop_en.mjs`, `lists_en.sh`, `gate.py`, `amz_bs.mjs`, `amz_pdp.mjs`, `amz_search.mjs`, `dump_en.mjs`.


> Les captures d'origine étaient dans un dossier temporaire de session. Celles qui sont citées dans `Concurrents et nouvelle offre 2026-10-29` ont été copiées dans ce dossier.
