# Concurrents de le-sac-chat.com : panier, checkout et offre

Relevé du **2026-10-29**, depuis une IP belge, dans un Chrome caché (iPhone 13, fr-FR). Aucun e-mail ni aucune adresse n'ont été saisis, rien n'a été payé, je ne suis pas allé plus loin que la première page du checkout. Aucun blocage 429 pendant le relevé.

**Légende des sources**
- **[vu]** : je l'ai vu moi-même le 29-10 (capture et texte enregistrés dans le dossier du concurrent, voir l'annexe).
- **[lu]** : je l'ai lu ailleurs (recherche web, page de politique lue par un autre outil, benchmark d'août `Obsidian Google/Projets/le-sac-chat/2026-08-21 ...`). La source est précisée à chaque fois.
- Ordre « best-selling » : `?sort_by=best-selling` comparé à l'ordre par défaut de la même collection. Je ne le lis que si les deux ordres diffèrent, ou si un troisième tri (prix croissant) prouve que le paramètre est bien appliqué.
- Les checkouts Shopify s'ouvrent sur la Belgique (à cause de l'IP). Quand il y avait un sélecteur de pays, je l'ai passé sur **France** avant de relever les moyens de paiement. Sans adresse, Shopify n'affiche aucun mode de livraison ni aucun délai : le délai au checkout est donc invisible partout, sauf chez Sleepypod qui l'a écrit dans le titre de la section.
- Apple Pay ne peut pas s'afficher dans Chrome. Si Apple Pay n'apparaît pas dans une ligne, ça ne veut pas dire que le site ne le propose pas.

---

## 1. Tableau de synthèse

| # | Concurrent | Pays | Type | Preuve de ventes [vu sauf mention] | Best-seller : prix (barré) | Livraison : prix / seuil / délai et où il est affiché | Retours | Minuteur panier | Paiement fractionné au checkout |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Travel Cat** (yourcatbackpack.com) | USA, vend en UE (Global-e) | Marque spécialisée chat | Navigator : **355 avis** ; n°2 des ventes de toute la boutique ; « 250,000+ catstomers » (déclaré par la marque) ; CA à 7 chiffres [lu : podcast de 2022, benchmark d'août] | The Navigator **215 €** (pas de prix barré) | Gratuite dès 149 € (Belgique) ; **« In stock · ships within 3 business days » juste sous le bouton** | 20 j, en avoir + bonus de 5 $ ; étiquette de retour à 10 $ | Non | **Oui** (Klarna) |
| 2 | **Zoomalia** (repère de prix) | France | Généraliste animalerie | Zolia Dora **367 avis** (en rupture le 29-10) ; Timon **106 avis** ; trolley Ivy 143 avis | Sac à dos Timon **39,99 €** (pas de barré) | Gratuite dès 49 € en relais, 79 € à domicile ; **« Livraison express le 02/11/2026 si vous commandez dans les 18h et 17min » près du prix** | 14 j légal, à la charge du client [lu : forum Zoomalia] | Non observé (Cloudflare bloque le panier) | Non observé |
| 3 | **LucyBalu** (lucybalu.com) | Allemagne, site en français | Marque design chat | CHECK-IN **42 avis** ; boutique « 4,6/5 sur 3 603 avis » et « Plus de 100 000 clients en Europe » (déclaré) ; **sacs absents du top 24 des ventes** | CHECK-IN **179 €** (pas de barré) | 5,95 € dès 70 €, gratuite dès 150 € ; **« En stock – chez toi en 3–5 jours ouvrés. » juste au-dessus du bouton** | 30 j | Non | **Oui** (Klarna) |
| 4 | **Sleepypod** (sleepypod.com) | USA | Marque spécialisée, crash-testée | Mobile Pet Bed n°2 des ventes de la boutique ; « 20 yrs », certification CPS (déclaré) ; aucun compteur d'avis lisible | Mobile Pet Bed **247,99 $** sur la fiche, **202,99 $** au panier depuis la Belgique | « We process orders within 48 hours » **dans le titre de la livraison au checkout** ; rien près du bouton | Page « Exchanges & Returns » (non lue) ; garantie 1 an | Non | Non (carte + Google Pay) |
| 5 | **Ibiyaya** (us.ibiyaya.com) | Taïwan, boutique USA (livre les USA seulement) | Marque spécialisée transport | JetPaw **37 avis** (4,68) ; n°7 des ventes de la boutique, 1er sac à dos | JetPaw **98 $** (pas de barré) | Non relevé ; rien près du bouton ni au panier | Non relevé | Non | **Oui** (Shop Pay en plusieurs fois, USA) |
| 6 | **Petkit** (petkit.com) | Chine, boutique USA | Marque pet-tech | Breezy 2 **41 avis** ; sacs absents du top 18 (la litière domine) | Breezy 2 **69,99 $** (« Sale price », sans vraie remise) | « You are eligible for free shipping » au panier ; pas de délai | Non relevé | Non | **Oui** (Shop Pay en plusieurs fois) |
| 7 | **Cat-Trotter** (cat-trotter.com) | France (Bordeaux) | Marque spécialisée française | XXL **21 avis** (4,81) ; « Plus de 600 sacs vendus » (déclaré sur la fiche) ; 2 produits seulement, donc le classement ne prouve rien | Sac XXL **149 €** (barré 159 €) | Mondial Relay gratuit en France ; délai (expédition sous 48 h, domicile 2 j ouvrés, relais 3-4 j ouvrés) **dans l'accordéon fermé « Expédition et Retour »** | 14 j | Non | **Oui** (Klarna) |
| 8 | **Chatounette** (chatounette.com, WooCommerce) | France | Boutique chat, dropshipping probable | Multipoches **n°1 en tri « popularité »** (ventes WooCommerce, l'ordre diffère du tri par date) ; **23 avis** datés de 2 à 4 ans | Multipoches **54,90 €** (0-3 kg) / **59,90 €** (0-6 kg) | 4,90 €, gratuite dès 65 € ; délai de 8 à 15 j ouvrés **seulement dans la politique de livraison** | 14 j, retour payé par le client, remboursé en avoir par défaut | Non | Non (carte, PayPal, Bancontact, Google Pay) |
| 9 | **La Boutique du Maine Coon** | France | Boutique chat, dropshipping probable | Grand sac jusqu'à 20 kg **n°1 des ventes de la collection sacs** (tri par défaut = meilleures ventes, le tri par prix fonctionne) ; **15 avis** | Grand sac à dos 20 kg **89,90 €** (Sable, Rose) / **100,90 €** (Gris) | Gratuite dès 50 € ; « Livraison en France en 10 jours environ » **dans la description**, loin du bouton | 14 j | Non | **Non (carte seule, pas même PayPal)** |
| 10 | **Chat Filou** (chatfilou.com) | France | Dropshipping probable | CATBACK **n°3 des ventes** de la boutique ; aucun avis chiffré (« une partie des avis peut provenir de fournisseurs ») ; **checkout fermé le 29-10** | CATBACK **64,90 €** (pas de barré) | Gratuite dès 80 € ; 8 à 20 j ouvrés dans un bloc bas de fiche | 30 j | **Oui, cassé : « PANIER RÉSERVÉ PENDANT (TIMER) MINUTES… »** | Sans objet (« Cette boutique n'est pas encore configurée pour recevoir des commandes ») |
| 11 | **Minouland** (minouland.com) | France | Dropshipping probable (même modèle de FAQ que Chat Filou) | Cocon mobile **22 avis** (4,9), mais **seulement 23e** de la page 1 des ventes | Cocon mobile **69,90 €** (barré 92,90 €, « ÉCONOMISEZ 24% ») | Gratuite dès 50 € ; « expédiée en 48H », aucun délai de livraison | 30 j | Non | Non (carte, PayPal) |
| 12 | **J'aime Vraiment Chat** | France | Boutique cadeaux chat, dropshipping probable | **Sac absent du top 15 des ventes** ; « Plus de 1700 avis clients » et « +10 600 € de dons » (2 % des bénéfices) déclarés pour toute la boutique | Sac à dos hublot **72,90 €** (pas de barré) | Gratuite dès 42 € ; **« (10 à 12 jours) » juste sous le bouton** | 30 j sur la fiche, mais « 14 jours » en pied de page | Non | Non (carte, PayPal) |

**Le-sac-chat aujourd'hui (rappel du brief)** : 69,99 € (barré 87,49 €) ; livraison gratuite ; 5 à 15 j ouvrés dans un accordéon fermé ; retours 14 j ; **minuteur de 10 min au panier, qui le vide** ; Klarna au checkout.

---

## 2. Fiches par concurrent

### 1. Travel Cat (Your Cat Backpack), USA
- **Fiche** : https://yourcatbackpack.com/products/the-navigator-cat-backpack
- **Preuve [vu]** : 355 avis (84 % à 5 étoiles). Classement des ventes `/collections/all` : harnais réfléchissant, puis **Navigator**, gamelle pliable, harnais Day Tripper, **Fat Cat** ; l'ordre par défaut est alphabétique, donc différent. La fiche affiche « 250,000+ catstomers™ can't be wrong ». [lu] CA à 7 chiffres dès 2022 (podcast The Quiet Light, repris du benchmark d'août).
- **Offre [vu]**
  - Prix seul **215 €** (159,95 $ sur le site US), sans prix barré.
  - Packs « Shop Navigator Earth Bundles » : Catventure 275 €, Trailblazer 260 €, Sunset Trekker 250 €, Desert Sky 260 €. En version US, Trailblazer coûte 194,90 $ et Sunset Trekker 184,94 à 189,90 $ selon la taille de harnais, **sans prix barré**. Le contenu n'est pas listé dans le JSON du produit, donc je n'ai pas pu calculer l'économie. [lu] En août, l'économie mesurée sur leurs packs allait de 0 à 13 %.
  - « PEOPLE ALSO ADD » sous le bouton : collier AirTag 25 €, harnais 40 €, litière de voyage 73 €, gamelle 28 €.
  - Promo **datée** dans le bandeau : « Get 10% off our carrier collection. No code needed… Sale ends on 11/02/2026 at 11:59 PM ET. … "The Navigator" Cat Backpack is not included in the discount. »
- **Gamme** : 74,99 $ (Roam With Me) → 119 $ (Fat Cat, gros chats jusqu'à 11,5 kg) → 159,95 $ (Navigator, convertible, avion) → 169,99 $ (Transpurrter) [lu : benchmark d'août ; Navigator vu le 29-10]. Ce qui fait monter le prix : le poids du chat, la conversion du sac, le voyage en avion.
- **Garantie [vu]** : « Satisfaction Guaranteed » (bandeau d'icônes sous le bouton) ; « Exchange or return for store credit within 20 days of receipt (plus a $5 bonus). Mail returns with a free label have a $10 fee. »
- **Accroche au-dessus du bouton [vu]** : « Give your cat a safe space wherever they go. Sturdy, breathable and airline-friendly, from mountain trails to vet visits. »
- **Livraison [vu]** : « Free Belgium Shipping On Orders €149.00+ » ; **« In stock · ships within 3 business days »** juste sous le bouton.
- **Panier [vu]** : tiroir. « You are eligible for free shipping » avec une barre pleine ; produit ; « **Complete with** » (collier AirTag 25 €, litière de voyage 39 €) ; « Add order note » ; « Taxes and shipping calculated at checkout » ; bouton « CHECKOUT · €215,00 ». Pas de minuteur, pas de délai, pas de bouton de paiement express dans le tiroir.
- **Checkout [vu]** : Global-e est le commerçant officiel. Moyens de paiement : carte, PayPal, **Apple Pay, Klarna**.

### 2. Zoomalia, France (repère de prix)
- **Fiches** : https://www.zoomalia.com/animalerie/sac-a-dos-timon-p-10733.html · https://www.zoomalia.com/animalerie/sac-a-dos-pour-chat-ou-petit-chien-zolia-dora-p-67730.html · catégorie : https://www.zoomalia.com/animalerie/sac-a-dos-pour-chat-c-832-g-525-1.html
- **Preuve [vu]** : Zolia Dora 4,8/5 sur **367 avis** (24,99 €, « M'alerter dès son retour en stock ») ; Timon 4,7/5 sur **106 avis** ; trolley Ivy 143 avis ; Zolia Tico 33 avis.
- **Offre [vu]**
  - Timon à **39,99 €** prix seul. La rubrique « LES LOTS & OFFRES PROMOTIONNELLES » est vide pour ce produit.
  - « -10% ET 1000 PTS FIDÉLITÉ OFFERTS SUR VOTRE 1ÈRE COMMANDE » ; points de fidélité en plus si on commande dans l'application.
  - Sur la catégorie, « VENTE FLASH » avec compte à rebours (« 03h18m21s ») sur d'autres sacs, prix barrés (trolley 89,99 € au lieu de 99 €).
- **Gamme** : 14,99 € (porte-chat ventral) → 24,99 à 49,99 € (sacs à dos Zolia, Kangoo, Yoda) → 59,99 à 99,99 € (trolleys, Wouapy, Rocco). Ce qui fait monter le prix : les roulettes, la marque, la taille.
- **Garantie** : rien sur la fiche [vu] ; rétractation de 14 j, retour à la charge du client [lu : forum Zoomalia].
- **Accroche [vu]** : pas de phrase de promesse ; la promo de 1re commande et la livraison occupent la place.
- **Livraison [vu]** : « Livraison offerte dès 49€ en point relais et 79€ à domicile !* » et **« Livraison express le 02/11/2026 si vous commandez dans les 18h et 17min. »** à côté du prix. C'est une date précise avec une heure limite réelle.
- **Panier et checkout** : **non observés**. Le bouton d'ajout n'a pas été trouvé dans le Chrome caché et `/cart` renvoie la vérification Cloudflare.

### 3. LucyBalu, Allemagne (Munich)
- **Fiche** : https://lucybalu.com/fr/products/sac-transport-chat-check-in
- **Preuve [vu]** : 4,48/5 sur 42 avis ; bandeau « Plus de 100 000 clients en Europe vivent avec LucyBalu » et « 4,6 / 5 sur 3 603 avis » pour toute la boutique (déclaré). **Les sacs ne sont pas dans le top 24 des ventes** de la boutique (tapis de litière, litière tofu…), l'ordre diffère du tri par défaut. C'est une marque qui vend beaucoup, mais pas ses sacs.
- **Offre [vu]**
  - **179 €** prix seul, sans barré.
  - « Parfaitement assorti » à cocher sous le bouton : sac à dos HOP-ON + 179 €, snacks lot de 3 + 9,90 €. Aucune remise sur l'ensemble.
  - Pas de cadeau, pas de remise de bienvenue affichée (newsletter « Les nouveautés et les offres avant tout le monde », sans pourcentage).
- **Gamme** : CHECK-IN et HOP-ON tous deux à 179 € ; la montée se fait par le design et la matière, pas par la taille.
- **Garantie [vu]** : « 30 jours pour retourner », « Promesse de qualité » ; l'onglet « Fabricant & garantie » renvoie au « label de garantie de l'UE » (garantie légale) ; pièces de rechange vendues (lien en pied de page).
- **Accroche au-dessus du bouton [vu]** : « Voyager serein, loin de la caisse rigide. »
- **Livraison [vu]** : **« En stock – chez toi en 3–5 jours ouvrés. »** juste au-dessus du bouton ; « Livraison offerte dès 150 € / dès 70 € seulement 5,95 € ».
- **Panier [vu]** : page panier (en allemand pour la Belgique). « Gratisversand », pays de livraison, sous-total, bouton « SICHER ZUR KASSE », puis **réassurance sous le bouton : « 4,6/5 · 3.603 Bewertungen », « 30 Tage Rückgaberecht », « Sicher bezahlen »**, et « Passt dazu » (snacks 3,90 €, bâtonnets 7,90 €, clicker 8,90 €). Pas de minuteur.
- **Checkout [vu]** : express PayPal et Google Pay ; carte, PayPal, **Klarna**.

### 4. Sleepypod, USA
- **Fiche** : https://sleepypod.com/products/sleepypod
- **Preuve [vu]** : n°2 du classement des ventes (derrière un pack harnais), Air n°5, Atom n°6 ; l'ordre par défaut est alphabétique. Pas de compteur d'avis lisible sur la fiche. « 20 yrs », « CPS CERTIFIED », « 30 MPH CRASH-TESTED » (déclaré).
- **Offre [vu]** : prix plein **247,99 $** (11 coloris au même prix) ; au panier depuis la Belgique, **202,99 $** (écart non expliqué, probablement un prix propre au marché international). Pas de pack sur la fiche. Remise militaires et secouristes au panier (vérification GovX). « You might also like » : gamelles 35,99 $, couverture 35,99 $.
- **Gamme** : Atom 139,99 $ → Air 214,99 $ → Mobile Pet Bed 247,99 $ [lu : benchmark d'août pour Atom et Air]. Ce qui fait monter le prix : l'usage (avion pour Atom et Air, voiture et lit pour le Mobile Pet Bed) et la certification crash-test.
- **Garantie [vu]** : « Limited 1-Year Warranty. All products made by Sleepypod carry a limited 1-year warranty. »
- **Accroche [vu]** : « "The Best Nap My Cat Ever Took In The Car!" », puis au-dessus du bouton « Rated to 15 lbs (7 kg) by Center for Pet Safety. »
- **Panier [vu]** : page panier, sous-total, remise militaires, « Tax and shipping calculated at checkout », produits suggérés. Pas de minuteur.
- **Checkout [vu]** : Google Pay en express ; **carte seule** (Visa, Mastercard, Amex, JCB, UnionPay). Titre de la section livraison : « Shipping Method (* We process orders within 48 hours, please account for that when selecting a shipping method ) ».

### 5. Ibiyaya, Taïwan (boutique USA)
- **Fiche** : https://us.ibiyaya.com/products/jetpaw-expandable-in-cabin-pet-carrier-backpack-airline-approved-travel-backpack-for-dogs-cats
- **Preuve [vu]** : 4,68/5 sur 37 avis ; n°7 du classement des ventes (les poussettes passent devant), et 1er sac à dos de ce classement ; l'ordre par défaut est différent.
- **Offre [vu]** : **98 $** prix seul ; bandeau « Welcome! Sign up with your email and enjoy 5% off orders over $75 ».
- **Gamme** : sacs de 70 à 380 $ [lu : benchmark d'août] ; ce qui fait monter le prix : l'usage (avion, extensible, roues, poussette).
- **Garantie** : 2 ans + pièces détachées [lu : benchmark d'août ; la page « Warranty & Replacement Policy » renvoie une 404 le 29-10].
- **Accroche [vu]** : rien au-dessus du bouton (titre, avis, prix) ; juste sous le bouton : « The airline-approved backpack that doubles in space ».
- **Panier [vu]** : tiroir minimal (produit, « Taxes and shipping calculated at checkout », « View cart »). Pas de minuteur, pas de suggestion.
- **Checkout [vu]** : boutique pour les USA seulement. Express PayPal et Google Pay ; carte, **Shop Pay « Pay in full or in installments »**, PayPal.

### 6. Petkit, Chine (boutique USA)
- **Fiche** : https://www.petkit.com/products/breezy-dome-2
- **Preuve [vu]** : 41 avis ; les sacs sont absents du top 18 des ventes (recharges de litière en tête).
- **Offre [vu]** : 69,99 $ affiché comme « Sale price » alors que le prix barré est identique (aucune vraie remise) ; au-dessus du bouton : « Use code: carrier5 at checkout for $5 off the Breezy 2 Cat Carrier » ; limite écrite : « The fan needs a power bank. The power bank is not included. »
- **Panier [vu]** : tiroir, « You are eligible for free shipping. », total, « View cart », « Checkout ». Pas de minuteur.
- **Checkout [vu]** : express PayPal et Google Pay ; carte, **Shop Pay en plusieurs fois**, PayPal.

### 7. Cat-Trotter, France
- **Fiches** : https://www.cat-trotter.com/products/sac-transport-chat (XXL) · https://www.cat-trotter.com/products/sac-a-dos-transport-chat (standard)
- **Preuve [vu]** : XXL 4,81/5 sur 21 avis, dont un avis négatif visible (« pas du tout fait pour un maincoon ») ; « Plus de 600 sacs vendus » (déclaré sur la fiche). Avec 2 produits, le classement des ventes ne prouve rien.
- **Offre [vu]** : prix seul **149 €** barré 159 € (« Economisez €10,00 »). Pas de pack, pas de cadeau, pas de remise sur la quantité.
- **Gamme [vu]** : standard **109 €** (barré 129 €) → XXL **149 €** (barré 159 €, « Pour petits et grands chats », jusqu'à 10 kg). Ce qui fait monter le prix : la taille du chat.
- **Garantie [vu]** : « Satisfait ou remboursé. Tu as 14 jours pour changer d'avis. »
- **Accroche [vu]** : citation client au-dessus du titre, « "Super sac pour chat et pour humain. Mon chat l'adore et moi aussi !" Alexandra », puis 6 puces au-dessus du bouton (« 🐱 Pour petits et grands chats », « 🔒 Fermetures anti-fugue »…).
- **Livraison [vu]** : sous le bouton, « Livraison Gratuite. Livraison Mondial Relay gratuite en France métropolitaine. » Le délai est dans l'accordéon fermé « Expédition et Retour » : « expédiées dans les 48h… Livraison à domicile en 2 jours ouvrés, Livraison en point relais Mondial Relay en 3 à 4 jours ouvrés. »
- **Panier [vu]** : fenêtre « Produit ajouté au panier ! » avec deux boutons, « Panier » et « Passer la commande ». Rien d'autre : pas de minuteur, pas de suggestion, pas de barre de livraison.
- **Checkout [vu, pays passé sur France]** : PayPal en express ; carte (CB), PayPal, **Klarna**.

### 8. Chatounette, France (WooCommerce)
- **Fiche** : https://www.chatounette.com/transport-chat/sac-a-dos-chat/sac-dos-transport-multipoches-chat/
- **Preuve [vu]** : n°1 en `?orderby=popularity` (tri par ventes dans WooCommerce ; `?orderby=date` donne un autre ordre) ; 4,7/5 sur 23 avis, le plus récent date d'il y a 2 ans.
- **Offre [vu]**
  - 54,90 € (0 à 3 kg) / 59,90 € (0 à 6 kg). La montée se fait par le **poids du chat**.
  - Bandeau « -10% Code MONSTER10 jusqu'au 01/11/2026 » (daté).
  - Au panier, « **Assurance retour sérénité 4,90 € » ajoutée et activée par défaut**.
  - Au checkout, deux « OFFRE EXCLUSIVE » à ajouter (traceur GPS 22,90 € → 10,90 € ; laser 24,90 € → 17,90 €) et une option « VIP : Assurance casse vol, perte » à 6,90 €.
- **Gamme [vu]** : de 14,90 à 124,90 € sur 42 sacs.
- **Garantie [vu]** : « 14 jours satisfait ou remboursé » ; [lu : politique de livraison] retour à la charge du client, remboursement en avoir par défaut.
- **Accroche [vu]** : « Vous aimez vous promener avec votre chat ? Si vous recherchez un accessoire pratique pour le transporter, notre sac à dos de transport multipoches pour chat devrait vous intéresser. »
- **Livraison** : sous le bouton, « Livraison gratuite dès 65€ d'achats », « Livraison avec suivi en France, Belgique, Suisse » [vu]. Délai **seulement dans la politique** : préparation en 24 à 48 h, puis « de 8 à 15 jours ouvrés » [lu : https://www.chatounette.com/politique-de-livraison/].
- **Panier [vu]** : tiroir FunnelKit. Barre « Ajoutez des articles d'une valeur supérieure à 5,20€ pour débloquer la livraison offerte » avec 3 paliers verrouillés, « Souvent achetés ensemble » (jouets de 13,90 à 32,90 €), champ code promo, l'assurance retour pré-cochée, « Commander 59,80€ ». Pas de minuteur.
- **Checkout [vu]** : page `/commande/`, « Commande Express » ; livraison suivie 4,90 € ; carte, PayPal, Bancontact, Google Pay.

### 9. La Boutique du Maine Coon, France
- **Fiche** : https://laboutiquedumainecoon.com/products/grand-sac-a-dos-de-transport-pour-chat
- **Preuve [vu]** : n°1 de la collection `sacs-de-transport-chats` (l'ordre best-selling est identique à l'ordre par défaut, et le tri par prix croissant donne un autre ordre : le paramètre est donc bien appliqué et le tri par défaut est « meilleures ventes ») ; 15 avis selon la vignette de la collection.
- **Offre [vu]** : 89,90 € (Sable, Rose) / 100,90 € (Gris), sans barré. Au-dessus du bouton : « OFFRE EXCEPTIONNELLE. A partir de 2 produits achetés, 10 % de remise automatique sur la commande. » Carte cadeau proposée.
- **Gamme [vu]** : 28,90 € (sac têtes de chat) → 59,90 à 74,90 € (sacs XL, capsule) → 89,90 € (grand sac 20 kg) → 130,90 € (hublot coque rigide) → 153,90 € (double compartiment, 2 chats). Ce qui fait monter le prix : le poids du chat, la coque rigide, le nombre de chats.
- **Garantie [vu]** : « Nous proposons le Satisfait ou Remboursé pendant 14 jours après réception des articles ! »
- **Livraison [vu]** : bandeau « Livraison GRATUITE à partir de €50,00 d'achat » ; « Livraison en France en 10 jours environ » dans la description ; « 2 à 3 semaines pour l'Europe » dans « Pourquoi acheter chez nous ».
- **Panier [vu]** : page panier minimale (produit, sous-total, « Vous avez un code promo? il sera appliqué à l'étape suivante », « Passer la commande »).
- **Checkout [vu, France]** : **carte seule** (Visa, Mastercard, Amex, JCB). Pas de PayPal, pas d'express, pas de paiement fractionné.

### 10. Chat Filou, France
- **Fiche** : https://chatfilou.com/products/sac-a-dos-pour-chat-catback
- **Preuve [vu]** : CATBACK n°3 du classement des ventes de la boutique (derrière un filtre et une fontaine), le sac hublot est n°8 ; l'ordre par défaut est alphabétique. Aucun compteur d'avis. Phrase sur la fiche : « Une partie des avis clients peut éventuellement provenir de fournisseurs. »
- **Le 29-10, ce site ne prend pas de commandes** : le checkout affiche « Cette boutique n'est pas encore configurée pour recevoir des commandes. »
- **Offre [vu]** : 64,90 € prix seul ; au panier, paliers « GRATUIT » (livraison dès 80 €), « -15% », « -25% » (montants des paliers de remise non lisibles). Gamme : sac hublot 49,90 € → CATBACK 64,90 €.
- **Garantie [vu]** : « Garantie satisfait ou remboursé 30 jours ».
- **Accroche [vu]** : « Garantie satisfait ou remboursé 30 jours » au-dessus du titre ; « Produit disponible en stock. » au-dessus du bouton.
- **Livraison [vu]** : sous le bouton, seulement « 🚚 Livraison Suivie » ; plus bas, « DÉLAIS DE LIVRAISON : Entre 8 à 20 jours ouvrés ».
- **Panier [vu]** : tiroir avec en haut **« PANIER RÉSERVÉ PENDANT (TIMER) MINUTES… » (le minuteur n'est pas rempli)**, barre à paliers, logos de paiement (Visa, Mastercard, PayPal, Apple Pay, Shop Pay, Google Pay).

### 11. Minouland, France
- **Fiche** : https://minouland.com/products/sac-a-dos-transport-chat-cocon-mobile
- **Preuve [vu]** : 4,9 sur 22 avis, mais le sac n'est que **23e (dernier) de la page 1** du classement des ventes (l'ordre diffère du tri par défaut). Ce n'est pas leur produit phare.
- **Offre [vu]**
  - 69,90 € barré 92,90 € (« ÉCONOMISEZ 24% »).
  - Le titre de l'onglet promet « + Gamelle et jouet 🎁 », mais **rien sur la page** ne mentionne ce cadeau.
  - Pop-up « Recevez 10% de remise sur votre première commande » contre l'e-mail, qui s'ouvre par-dessus le panier.
  - Don de 2 € « pour un chat errant » proposé au panier.
- **Garantie [vu]** : « 100% Satisfait ou Remboursé » ; FAQ : « garantis 100% satisfait ou remboursé pendant 30 jours ». Même FAQ mot pour mot que Chat Filou.
- **Livraison [vu]** : « Livraison OFFERTE à partir de 50€ » ; « Livraison Suivie » sous le bouton ; « expédiée en 48H » dans la FAQ, aucun délai de livraison.
- **Panier [vu]** : tiroir avec « Ancien total 92,90 € / Économie 23,00 € / Total 69,90 € », le don, les logos de paiement. Pas de minuteur.
- **Checkout [vu]** : express PayPal et Google Pay ; carte, PayPal.

### 12. J'aime Vraiment Chat, France
- **Fiche sac** : https://jaime-vraiment-chat.com/products/sac-a-dos-pour-chat-hublot (le panier a été testé avec le n°1 des ventes de la boutique, une bague, car le comportement du panier est le même pour toute la boutique)
- **Preuve [vu]** : sac absent du top 15 des ventes (foulard, jouets, bagues…) ; « Plus de 1700 avis clients » et « 2% des bénéfices +10 600€ de dons grâce à vous » pour toute la boutique (déclaré).
- **Offre [vu]** : 72,90 € prix seul ; « -10% avec le code LOVE10 jusqu'au 30/10 » (daté) ; paliers au panier : « Livraison offerte » (42 €), « Chaussettes offertes », « Pendentif offert » (seuils de ces deux cadeaux non lus).
- **Garantie [vu]** : sous le bouton, « Satisfait ou Remboursé 30j » ; en pied de page, « Vous avez 14 jours pour retourner » (contradiction).
- **Livraison [vu]** : **juste sous le bouton**, « Nos livraisons prennent un peu plus de temps (10 à 12 jours), car nous privilégions un transport bas carbone… ».
- **Panier [vu]** : tiroir « Plus que 12.01 EUR et la livraison est offerte ! » avec les 3 paliers cadeaux, « Procéder au paiement ». Pas de minuteur.
- **Checkout [vu]** : express PayPal et Google Pay ; carte, PayPal.

### Écartés (vérifiés le 29-10, sans fiche)
- **Oscar & Plume** (oscaretplume.com) : son seul sac (« sac à dos respirant pour chien et chat », 86 €) est 25e du classement des ventes, derrière des colliers et des pulls pour chien. Le Chrome caché a été renvoyé vers google.com.
- **Haute Pattes** (hautepattes.com) : animalerie généraliste, aucun sac dans les meilleures ventes (n°1 : un jouet de chien à 0 €).
- **monchouchat.com** : le domaine redirige vers un autre site (boutique fermée).
- **Trixie** : ne vend pas en direct. **Maxizoo, Jardiland, Medor et Cie** : pas relevés, faute de temps ; Jardiland renvoie un 403 Cloudflare.
- **Pas trouvé** de marque britannique, espagnole ou italienne qui vende des sacs pour chat en direct avec une preuve de ventes. Ferplast (Italie) a une boutique Shopify en France, mais je ne l'ai pas relevée.

---

## 3. Synthèse : panier et checkout

Les trois concurrents qui prouvent le plus de ventes **sur le sac lui-même** sont **Travel Cat** (Navigator, 355 avis, n°2 de sa boutique), **Zoomalia** (Dora 367 avis, Timon 106) et **LucyBalu** (42 avis et 100 000 clients déclarés, mais le sac n'est pas un de ses best-sellers). Petkit (41 avis) et Ibiyaya (37 avis) suivent de très près.

**Les trois chiffres demandés**
- **Minuteur de panier : 1 site sur les 11 dont j'ai vu le panier**, et c'est Chat Filou : son minuteur est cassé (« (TIMER) ») et sa boutique ne prend pas de commandes. **Aucun des 10 autres paniers observés n'en a**, ni chez les marques ni chez les dropshippers qui vendent (Chatounette, Maine Coon). Le panier de Zoomalia n'a pas pu être vu. Celui de le-sac-chat, qui vide le panier au bout de 10 minutes, n'a d'équivalent chez aucun concurrent qui vend.
- **Délai affiché près du bouton : 4 sites sur 12** (Travel Cat, LucyBalu, Zoomalia, J'aime Vraiment Chat). Les **trois plus gros vendeurs le font tous**, avec un délai court et précis (« ships within 3 business days », « chez toi en 3–5 jours ouvrés », « Livraison express le 02/11/2026 si vous commandez dans les 18h et 17min »). **Au panier : 0 sur 11.** Au checkout, sans adresse, seul Sleepypod l'écrit (« We process orders within 48 hours »). Cat-Trotter, Chatounette et Chat Filou font comme le-sac-chat : le délai est dans un accordéon ou dans la politique de livraison.
- **Paiement en plusieurs fois au checkout : 5 sur les 10 checkouts qui fonctionnent.** Klarna chez Cat-Trotter, Travel Cat et LucyBalu ; Shop Pay en plusieurs fois chez Ibiyaya et Petkit. **Aucun des 4 dropshippers français** (Maine Coon : carte seule ; Minouland et J'aime Vraiment Chat : carte et PayPal ; Chatounette : carte, PayPal, Bancontact, Google Pay). Aucun ne le met en avant sur la fiche. Le-sac-chat, qui a Klarna, est déjà au niveau.

**Ce que les gros vendeurs font de façon constante et que le-sac-chat ne fait pas**
1. **Pas de pression de temps** : ni minuteur au panier, ni « stock limité » qui clignote sur la fiche. Les seuls comptes à rebours observés ont une vraie fin : vente flash de Zoomalia, heure limite pour la livraison express, promo Travel Cat qui finit le 02/11/2026.
2. **Le délai est donné avant le panier, près du bouton**, avec un chiffre court ou une date. Le-sac-chat ne l'affiche ni près du bouton, ni dans le tiroir, ni au checkout.
3. **Une réassurance qui s'appuie sur des chiffres** : LucyBalu met sa note (« 4,6/5 · 3.603 Bewertungen ») et « 30 Tage Rückgaberecht » juste sous le bouton du panier ; Travel Cat met « 355 reviews » et « 250,000+ catstomers » sur la fiche.

Ce que le-sac-chat fait déjà comme eux : un accessoire proposé dans le panier (Travel Cat « Complete with », LucyBalu « Passt dazu », Sleepypod « You might also like »), des boutons de paiement express, Klarna. Le « Vous avez économisé 17,50 € » ne se voit chez aucun des trois gros (ils n'ont pas de remise) ; seul Minouland affiche « Économie 23,00 € ».

---

## 4. Synthèse : offre

Ce que Travel Cat, Zoomalia et LucyBalu ont en commun sur la fiche du sac qu'ils vendent le plus (tout est [vu] le 29-10, sauf mention) :

1. **Prix plein, sans prix barré permanent** : Navigator 215 €, CHECK-IN 179 €, Timon 39,99 €. Petkit et Ibiyaya non plus n'ont pas de vraie remise. **Le-sac-chat** : 69,99 € barré 87,49 € et bannière « TOUT À -20 % » permanente.
2. **Une remise n'existe que si elle est datée ou conditionnée** :
   - Travel Cat : « Sale ends on 11/02/2026 at 11:59 PM ET », et le Navigator est exclu de la remise ;
   - Zoomalia : -10 % sur la 1re commande, ventes flash avec heure de fin ;
   - LucyBalu : aucune remise.
   - Les codes datés existent aussi chez les petits (Chatounette « jusqu'au 01/11/2026 », J'aime Vraiment Chat « jusqu'au 30/10 »).
3. **Pas de pack « sac + cadeau » barré sur le best-seller** : les packs Travel Cat sac + harnais n'ont pas de prix barré (contenu non vérifiable ce jour ; 0 à 13 % d'économie mesurés en août [lu]) ; LucyBalu et Zoomalia n'ont aucun lot sur ce sac. Ce qu'ils font à la place, c'est **proposer des accessoires à côté**, au prix normal : « People also add » (Travel Cat : 4 accessoires de 25 à 73 €), « Parfaitement assorti » à cocher (LucyBalu). **Le-sac-chat** : Kit Premier Voyage barré 112,48 € avec une gamelle offerte. Aucun des trois gros ne fait ça.
4. **Le délai de livraison fait partie de l'offre**, juste à côté du prix ou du bouton (3 sur 3, voir § 3).
5. **Retours plus longs que le minimum légal chez 2 sur 3** : Travel Cat 20 j (en avoir, bonus de 5 $), LucyBalu « 30 jours pour retourner ». Zoomalia reste au minimum légal de 14 j [lu]. **Le-sac-chat** : 14 j.
6. **La montée en gamme s'explique par le chat ou par l'usage**, et pas par un pourcentage de remise : poids du chat (Travel Cat Fat Cat, Navigator 11,5 kg ; Maine Coon jusqu'à 20 kg ; Chatounette 0-3 kg / 0-6 kg ; Cat-Trotter XXL), avion (Ibiyaya JetPaw, Sleepypod Atom et Air), certification (Sleepypod).

Ce que les trois gros ne font **pas** : pas de remise de bienvenue contre l'e-mail affichée (on la voit chez Minouland, -10 %, et chez Ibiyaya, -5 % dès 75 $), pas de cadeau à seuil (on le voit chez J'aime Vraiment Chat et en août chez Travel Cat [lu]), pas de remise dès le 2e article (on la voit chez Maine Coon, -10 %, et chez Chat Filou, paliers -15 et -25 %), pas de garantie longue écrite sur la fiche. **Le-sac-chat a une garantie de 2 ans, que seul Ibiyaya affiche aussi (2 ans + pièces [lu]) ; Sleepypod donne 1 an.**

**Ce qui manque à le-sac-chat par rapport aux gagnants** :
- un prix sans barré permanent ;
- des remises seulement datées ;
- un délai court affiché près du bouton ;
- des accessoires proposés au prix normal à côté du sac, plutôt qu'un kit barré ;
- un délai de retour de 20 à 30 jours ;
- une preuve chiffrée sur la fiche.

---

## Annexe : fichiers de preuve

Dossier de base : relevé fait dans un dossier temporaire de session (effacé ensuite). Les captures citées dans `Concurrents et nouvelle offre 2026-10-29` ont été copiées dans ce dossier. Chaque concurrent a son sous-dossier (`yourcatbackpack.com/`, `lucybalu.com/`, `chatounette.com/`…) qui contient :
- `1-fiche-top.png`, `2-fiche-bouton.png`, `2b-fiche-sous-bouton.png` : la fiche ;
- `3-panier.png`, `3b-panier-bas.png` : le panier ;
- `4a-checkout-pays-ip.png`, `4-checkout.png` : le checkout, avant et après le passage du pays sur France ;
- `fiche-body.txt`, `panier.txt`, `checkout.txt` : le texte brut ;
- `bestselling.txt`, `default.txt` : les deux classements ;
- `log.txt` : le journal du relevé.

Pour Cat-Trotter, le checkout passé sur France est dans `cat-trotter.com/fr/`. Pour Zoomalia, la fiche Dora est dans `zoomalia-dora/`. Scripts utilisés : `shop.mjs`, `co.mjs`, `lists.sh`, `parse_lists.py`.
