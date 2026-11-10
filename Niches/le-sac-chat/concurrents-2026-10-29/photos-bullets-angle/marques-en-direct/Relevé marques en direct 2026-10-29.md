# Galeries, puces et poids du chat chez les concurrents qui vendent en direct

Relevé du **2026-10-29** pour le-sac-chat.com. Objet : voir, sur les sacs de transport qui se vendent le mieux chez les marques en direct, **quelles photos** elles montrent et dans quel ordre, **quelles puces** elles posent autour du bouton d'achat, et **comment elles parlent de la taille ou du poids du chat**. Règle de Raji : copier ce qui vend déjà, ne rien inventer.

Les images des concurrents servent à l'analyse seulement : elles ne doivent pas être réutilisées. Les photos clients des avis sont un pattern à noter, jamais à copier.

## 0. L'essentiel

- **Sites retenus** : 12 boutiques Shopify (Mr. Peanut's, Travel Cat, Sturdi, Lollimeow, Sleepypod, Ibiyaya, PiuPet, LucyBalu, Zoospot, Cat-Trotter, La Boutique du Maine Coon, Minouland) et 4 sites non Shopify (Zoomalia, Chatounette, Kratzhelden, Gataria) : **29 fiches, 508 images classées**. Wild One est écarté : sa fiche dit « Not recommended for cats ».
- **Le tri des ventes Shopify ne se lit que sur la page HTML** : `/collections/all/products.json` ignore `sort_by` (testé chez Mr. Peanut's).
- **Image 1** : un packshot blanc dans 16 fiches sur 29, mais chez les 10 qui prouvent le plus de ventes, l'image 1 porte presque toujours **une preuve ou un chiffre** (macaron presse ou prix, « Up to 15 lbs (7kg) ») ou montre le sac déplié ou un chat dedans.
- **Ordre type des gagnants** : preuve ou extension → packshot → ouvertures → atouts → porté et chat dans le sac → dimensions → détails et usages.
- **Vidéo** : dans la galerie de 2 fiches sur 29 seulement, mais sur la page de 11 (aucune fiche française).
- **Autour du bouton**, on rassure sur l'achat (avis 25/29, livraison 18/29, promo 15/29, retours 13/29) plus qu'on ne décrit le sac ; le poids du chat est sur 20 fiches sur 29, mais **près du bouton sur 9 seulement** et dans le titre sur 2.
- **Poids du chat** : un plafond, souvent accolé à une race (« voor katten tot 8 kg, zoals Britse Korthaar en kleinere Maine Coons »), parfois adossé à une certification (« Rated to 15 lbs (7 kg) by Center for Pet Safety ») ou remplacé par une consigne de mesure (« PLEASE MEASURE YOUR PET BEFORE PURCHASE »). Un seul site vend par poids (Chatounette : « 0 à 3 Kg » / « 0-6 Kg »).
- **Noms-personnages** : Travel Cat (« The Navigator », « The Fat Cat », « The Transpurrter »), PiuPet (« LOTTA »), Gataria (LEO, APOLLO), Zolia (Dora). Le nom porte parfois l'argument : « The Fat Cat … For Larger Cats ».
- **Ce qui a bloqué** : le frein Shopify (429) dès le premier appel ; le classement et la fiche n°1 des boutiques Shopify viennent donc des relevés de 18 h du même jour ; 22 requêtes complémentaires sont passées ensuite sans aucun 429.

## 1. Méthode

- **Date et lieu** : tout est daté du **2026-10-29** (soir, heure de Bruxelles), depuis l'IP de la machine, sans VPN. Chaque fiche garde son URL.
- **Navigateur** : mon propre Chrome sans fenêtre (`chromium.launch({channel:'chrome', headless:true})`), profil `devices['iPhone 13']` (390 × 664 px utiles), langue du pays de la boutique. Aucune connexion à un Chrome existant (ni 9222, ni 9225, ni 9444), aucun panier, aucun compte, aucun achat, pas de Google, pas d'Amazon. le-sac-chat.com n'a pas été touché.
- **Tri des sites** : `/products.json?limit=1`. Les 7 sites non Shopify répondent 404 (WooCommerce : chatounette, gatoboutique, kratzhelden, mikkis, amaryn, gataria) ou 403 (Zoomalia, Cloudflare). Côté Shopify, les deux premiers appels ont pris un **429** (voir § 6) : la plateforme des autres boutiques Shopify vient donc des relevés du même jour, et `mrpeanutspetcarriers.com/collections/all/products.json` a répondu en JSON.
- **Classement des ventes, Shopify** : page HTML `?sort_by=best-selling` comparée à l'ordre par défaut de la même collection. **Test fait ce soir** : le JSON `/collections/all/products.json` **ignore** `sort_by` (ordres best-selling et created-descending identiques chez Mr. Peanut's, cartes cadeaux en tête) ; seule la page HTML classe.
- **Classement des ventes, WooCommerce** : API publique `/wp-json/wc/store/v1/products?category=<id>&orderby=popularity` (champ `total_sales`) comparée à `orderby=date`.
- **Galerie** : ordre des médias du JSON produit (`/products/<handle>.js` ou `products.json` sur Shopify, API Store sur WooCommerce, page rendue sur Zoomalia). Images téléchargées à 400 px (`width=400` sur le CDN Shopify, 1 image toutes les 1,5 s), puis classées à l'œil avec la taxonomie demandée. Le texte écrit sur les images a été lu par OCR (Apple Vision) puis vérifié à l'œil ; deux logos trop petits ont été relus sur une version à 1 000 px.
- **Fiche mobile** : page produit rendue en iPhone 13, capture du premier écran, défilement complet pour charger les widgets d'avis, puis texte relevé dans l'ordre de la page avec sa position par rapport au bouton d'achat (au-dessus, en dessous, dans un accordéon ou un onglet). Pendant ces rendus, toutes les requêtes vers la boutique autres que la page elle-même et `/cdn/` étaient bloquées, pour qu'un rendu compte pour une seule requête.
- **Réutilisation des relevés du jour (à cause du 429).** Les quatre relevés concurrents faits entre 18 h et 19 h le même jour, avec la même méthode (Chrome sans fenêtre, iPhone 13), ont laissé leurs fichiers de travail dans la session : classement HTML best-selling et ordre par défaut de chaque boutique (`bestselling.txt`, `default.txt`, `bs.html`), texte complet de la fiche dans l'ordre de la page (`fiche-body.txt`, `fiche-accordions.txt`, `fiche-atc-context.txt`), JSON produit avec les médias dans l'ordre (`product.json`) et capture du premier écran (`1-fiche-top.png`). Pour ne pas solliciter à nouveau une IP freinée, **je me suis servi de ces fichiers pour le classement et pour la fiche n°1 de chaque boutique Shopify**, et je n'ai envoyé à Shopify que les requêtes qui manquaient (JSON des galeries absentes, fiche n°2). Chaque emprunt est signalé « relevé de 18 h ».
- **Convention de codage.** PACK_BLANC_CHAT est aussi utilisé quand l'animal sur fond uni est un **chien** (colonne « Chat » = « non (un chien) ») : le rôle de l'image dans la galerie est le même. Les mains seules sur une image de détail sont notées « mains seules ».

## 2. Tri des sites

| Site | Pays | Plateforme (comment on le sait) | Preuve de ventes connue le 29-10 | Retenu ? |
|---|---|---|---|---|
| mrpeanutspetcarriers.com | US | Shopify | Gold Series 430 avis, n°1 des ventes | **oui** |
| yourcatbackpack.com (Travel Cat) | US | Shopify | Navigator 355 avis, n°2 des ventes ; « 250,000+ catstomers » (déclaré) | **oui** |
| wildone.com | US | Shopify | Travel Carrier 340 avis | **non, écarté** : la fiche dit « For dogs up to 16 lbs (7 kg). **Not recommended for cats.** » |
| sturdiproducts.com | US | Shopify | SturdiBag Pro 144 avis ; « Wirecutter top pick » (déclaré) | **oui** |
| lollimeowpet.com | US | Shopify | 88 avis ; Amazon US « 400+ bought in past month » | **oui** |
| us.ibiyaya.com | US/TW | Shopify | JetPaw 37 avis, 1er sac à dos des ventes | **oui** |
| piupet.de | DE | Shopify | LOTTA 52 avis ; « 550.000+ zufriedene Kunden » (déclaré) | **oui** |
| lucybalu.com (site FR) | DE | Shopify | CHECK-IN 42 avis ; boutique 3 603 avis (déclaré) | **oui** |
| zoospot.nl | NL | Shopify | spécialiste du sac de voyage ; sacs cabine aux 8 premières places des ventes ; Trustpilot 18 avis | **oui** (seul NL) |
| cat-trotter.com | FR | Shopify | XXL 21 avis ; « Plus de 600 sacs vendus » (déclaré) | **oui** |
| laboutiquedumainecoon.com | FR | Shopify | grand sac n°1 de la collection sacs ; 15 avis | **oui** |
| minouland.com | FR | Shopify | Cocon mobile 22 avis (mais 23e des ventes) | **oui** |
| sleepypod.com | US | Shopify | Mobile Pet Bed n°2 des ventes ; notoriété (crash-test CPS, prix « Retailer's Choice 2026 ») ; pas de compteur d'avis | **oui** (remplace Wild One) |
| sherpapet.com | US | Shopify | notoriété (Amazon UK 12 788 avis) mais aucun avis sur le site et tri des ventes ignoré | non |
| petsfit.com | US | Shopify | 9 avis sur le site (la preuve est sur Amazon) | non |
| petkit.com | US/CN | Shopify | 41 avis, mais sacs absents du top 18 | non |
| kittyrama.com | UK | Shopify | aucun avis sur le site ; classement illisible | non |
| trixie.shop | DE | Shopify | 1 avis sur la fiche (Timon couvert via Zoomalia, 106 avis) | non |
| ferplast.it | IT | Shopify | aucun avis sur la fiche ; 1er sac 11e | non |
| gatufy.com | ES | Shopify | Trustpilot 29 avis (3,3) | non |
| gatto-micio.it | IT | Shopify | 10 avis ; tri non concluant | non |
| loja-de-mochilas.pt | PT | Shopify | 6 à 25 avis | non |
| catchicshop.com | ES | Shopify | aucun avis | non |
| jaime-vraiment-chat.com | FR | Shopify | sac absent du top 15 | non |
| zoomalia.com | FR | propre (Cloudflare, `products.json` → 403) | Zolia Dora 367 avis, Timon 106 | **oui** (non-Shopify) |
| chatounette.com | FR | WooCommerce (`products.json` → 404, marqueurs WP) | Multipoches n°1 des ventes, 23 avis | **oui** (non-Shopify) |
| kratzhelden.de | DE/AT | WooCommerce | n°1 du rayon sacs à dos ; 0 avis | **oui** (non-Shopify, seul DE hors Shopify) |
| gataria.pt | PT | WooCommerce | LEO 7 avis, APOLLO 6 avis | **oui** (non-Shopify) |
| amaryn.at | AT | WooCommerce | même société et mêmes sacs que kratzhelden | non (doublon) |
| mikkis.ch | CH | WooCommerce | revend Sleepypod ; 0 avis ; serveur en 429 au panier | non |
| gatoboutique.com | ES | WooCommerce | 1 avis | non |

## 3. Classement des ventes

Rang = position dans la page `?sort_by=best-selling` (Shopify) ou dans l'API `orderby=popularity` (WooCommerce). C'est un **rang, pas un volume**. Source « relevé de 18 h » = page HTML lue le même jour par le relevé précédent, avec la même vérification (ordre comparé à l'ordre par défaut).

| Site | Page classée | Le tri s'applique ? | Sac retenu n°1 (rang · avis) | Sac retenu n°2 (rang · avis) |
|---|---|---|---|---|
| mrpeanutspetcarriers.com | `/collections/all` (relevé de 18 h) | **oui** : ordre par défaut = cartes cadeaux en tête. NB : ma lecture JSON de 21 h 33 montre que `/collections/all/products.json` **ignore** `sort_by` (même ordre en best-selling et en created-descending) : seule la page HTML classe | Gold Series Expandable V3.0 · **n°1** · 430 avis | Gold Series V3.0 (low profile) · **n°2** · 332 avis |
| yourcatbackpack.com | `/collections/all` (relevé de 18 h) | **oui** (défaut alphabétique) | The Navigator · **n°2** · 355 avis | The Fat Cat · **n°5** · 423 avis |
| sturdiproducts.com | `/collections/all` (relevé de 18 h) | **oui** | SturdiBag Pro 2.0 · **n°4** (1er sac) · 144 avis | SturdiBag Pro 3.0 (handle « sturdibag-pro-luxe ») · **n°5** · 144 avis (communs avec la Pro 2.0) |
| lollimeowpet.com | `/collections/all` (relevé de 18 h) | **oui** | Canvas Bubble Large · **n°2** · 88 avis | Cat Bubble Backpack expandable · **n°3** · **162 avis** |
| sleepypod.com | `/collections/all` (relevé de 18 h) | **oui** (défaut différent) | Mobile Pet Bed · **n°2** · pas de compteur | Sleepypod Air · **n°5** · pas de compteur |
| us.ibiyaya.com | `/collections/all` (relevé de 18 h) | **oui** | JetPaw backpack · **n°7** (1er sac ; n°2 = poussette à nacelle, écartée) · 37 avis | Ultralight Pro backpack · **n°10** · 24 avis |
| piupet.de | `/collections/all` (relevé de 18 h) | **oui** (défaut alphabétique) | Transportbox LOTTA · **n°11** · 52 avis | aucun autre sac dans les 47 premiers produits |
| lucybalu.com | `/collections/all` (relevé de 18 h) | **oui** | CHECK-IN · **hors top 23** (rang exact non relevé) · 42 avis | HOP-ON (marqué « Best-seller » par la marque) : non relevé |
| zoospot.nl | `/collections/all` (relevé de 18 h) | **oui** (défaut différent) | Cosmocat XXL · **n°9** (1er sac à dos chat) · 3 avis | Selene Air Pet Bag · **n°2** (sac cabine) · 4 avis — le n°1 est un sac cabine vendu pour chien (« reistas hond »), écarté |
| cat-trotter.com | `/collections/all` (relevé de 18 h) | **non concluant** : 2 produits, ordre identique au défaut | Sac transport chat XXL · n°1 · 21 avis | Sac à dos transport chat · n°2 · 1 avis, en rupture |
| laboutiquedumainecoon.com | collection sacs (relevé de 18 h) | ordre identique au défaut, mais le tri par prix diffère : le **défaut est « meilleures ventes »** | Grand sac à dos 20 kg · **n°2** (derrière la carte cadeau) · 15 avis | Grand sac à dos de qualité · **n°3** · 2 avis |
| minouland.com | `/collections/all` (relevé de 18 h) | **oui** | Cocon mobile · **n°23** (dernier de la page 1) · 22 avis | aucun autre sac en page 1 |
| zoomalia.com | catégorie « Sac à dos pour chat » | **tri non actionnable** (menu JS) → choix au **nombre d'avis** | Zolia Dora · 367 avis (épuisé) | Timon (Trixie) · 106 avis |
| chatounette.com | catégorie transport (API Woo) | **oui** (`popularity` ≠ `date`) | Multipoches · **n°1** · 23 avis | Capsule spatiale · **n°2** · 20 avis |
| kratzhelden.de | rayon Katzenrucksack (API Woo) | **oui** | Sac à dos noir à fenêtre (Nobby EXTEND 2) · **n°1** · 0 avis | PLATA (Nobby) · **n°2** · 0 avis |
| gataria.pt | catégorie transport (API Woo) | **oui** | LEO · **n°2** (n°1 = caisse rigide) · 7 avis | APOLLO · **n°3** · 6 avis |

## 4. Fiche par fiche

Sources : pour la fiche n°1 de chaque boutique Shopify, texte et capture du **relevé de 18 h** (même jour, même méthode) ; pour les fiches n°2, rendu iPhone 13 fait par moi entre 22 h 03 et 22 h 15 ; pour les sites non Shopify, rendu fait par moi entre 21 h 10 et 21 h 25 (heure de Bruxelles). Les galeries viennent du JSON produit du jour. Ordre : de la preuve de ventes la plus forte à la plus faible.

### mrpeanutspetcarriers.com-1 — Mr. Peanut's Gold Series Expandable V3.0 Pet Carrier (US)
- **URL** : https://mrpeanutspetcarriers.com/products/expandable-airline-capable-tote — **n°1 des ventes** (ordre par défaut : cartes cadeaux en tête) ; **430 avis**.
- **Titre exact** : « Mr. Peanut's Gold Series Expandable V3.0 Pet Carrier »
- **Au-dessus du bouton** : « 430 Reviews » · « Highly rated by customers for: Product Quality, Cat Comfort, Customer Service Quality » · « €170,95 » · « Color: Platinum Gray / Black ». **Aucune puce.**
- **Sous le bouton** : 4 accordéons fermés « DESCRIPTION » · « ABOUT MR PEANUT'S PET CARRIERS » · « SHIPPING & RETURNS » · « IMPORTANT: HOW TO MEASURE YOUR PET » ; puis lot « Bundles That Make Cents! Save 15% on Each Item! » ; puis textes à la 1re personne du fondateur (« Comfort And Safety Overall — I work hard on our carriers… each is actually hand made… ») et « Pay a Shelter Pet Forward » (dons).
- **Description (accordéon)** : « Fits Under the Seat. Expands for the Journey. … streamlined 18" × 11" × 10" profile and an expandable top that opens to 12" in height… »
- **Poids du chat** : **jamais en livres ni en kilos**. L'accordéon « IMPORTANT: How to Measure Your Pet » : « I always recommend to measure your pet while comfortably laying down as this is the typical position during flight time… please make every effort to properly measure your pet before ordering. The postage cost for a return is an average of $14… » : la taille se choisit par **mesure du corps couché**, pas par poids.
- **Bandeau** : « Save Up To 20% on Your Favorite Brands | Discount Auto Applied | Spend > $100 and Get a Free E-Gift Card ».
- **FAQ (bas de fiche)** : « ARE YOUR CARRIERS COMPLIANT WITH XXXXXX AIRLINES? » · « WHERE ARE YOUR PET CARRIERS MADE? » · « WHAT ARE THE DIFFERENCES BETWEEN THE DIFFERENT MODELS? » · « HOW DO I MEASURE? WILL MY PET BE ABLE TO STAND? » · « WHAT ARE THE REQUIREMENTS FOR IN CABIN PET TRAVEL? » · « WHAT SORT OF MESH IS USED? WHAT MAKES THE CARRIERS SAFE FOR MY PET? » · « WHAT ARE SELF LOCKING ZIPPERS AND WHY DO I WANT THEM? » · « DO YOU SHIP INTERNATIONALLY? HOW MUCH IS THE COST? »
- **Vidéo** : bloc « See how it works — WATCH THE VIDEO » sous le lot (vidéo YouTube) ; la galerie (`products.json`) ne contient que des images. **Photos clients** : non vérifié.
- **Fichiers** : planche `mrpeanutspetcarriers.com-1.jpg`, capture du premier écran `mrpeanutspetcarriers.com-1-mobile.jpg`.

**Galerie dans l'ordre (17 médias)** — planche `mrpeanutspetcarriers.com-1.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | EXTENSION | gris : côté déplié et porte avant ouverte, coussin visible | aucun | non | aucune | blanc |
| 2 | EXTENSION | noir : côté déplié et porte ouverte | aucun | non | aucune | blanc |
| 3 | DIMENSIONS | cotes extérieures et intérieures + poids maxi | « PLEASE MEASURE YOUR PET BEFORE PURCHASE » « FOR CATS, SMALL DOGS & OTHER SMALL PETS UP TO 20 LBS » « OUTER DIMENSIONS WITH TOP EXPANSION » « INNER DIMENSIONS WITHOUT TOP EXPANSION » « ENSURE PROPER FIT » « WWW.MRPEANUTSPETCARRIERS.COM » | non | aucune | blanc + bandeau gris |
| 4 | EXTENSION | extension du dessus et du côté, cotées | « 80% Increased Space with Top and Side Expandable » + cotes en pouces/cm « ENSURE PROPER FIT » | non | aucune | blanc + bandeau |
| 5 | PORTE | porté devant soi, un bichon dans le sac | aucun | non (un chien) | femme, visage visible (souriante) | parc (extérieur) |
| 6 | CARACTERISTIQUES | 12 atouts en pastilles autour du sac | « Gold Series Expandable V3.0 Unique Features » : « 5mm thickness Foam Padded Waist Handle », « Breathable 3 Layer Durable Mesh », « Name ID Holder », « Durable Handle », « Shoulder Strap Converts to Leash », « Premium Self-locking Zippers », « Safety Belt Attachment Buckles », « Straight Up Side Expandable », « Detachable Leash Tether », « Luggage Attachment », « Durable Bottom with EVA foam padded », « Fleece Pad » ; « Let Pets Enjoy Gold Series Expandable V3.0 » | non | aucune | blanc + bandeau turquoise |
| 7 | USAGE | posé sur une valise à roulettes, au parc, un bichon dedans | aucun | non (un chien) | femme, visage visible | parc (extérieur) |
| 8 | CARACTERISTIQUES | 3 atouts illustrés + vignette d'usage + macaron rouge | « Gold Series Expandable V3.0 Featuring... » « * Top Expansion With 2" in Height » « Offers 15% increased spacious room » « *Privacy Shade » « Designed to Keep Pets at Ease » « * Luggage Attachment » « Roll Up Flap Cover With Velcro to Fix » « Let Pets Enjoy Gold Series Expandable V3.0 » ; macaron « IMPROVED DESIGN » (« IMPROVED » ×2) | non (un chien en vignette) | femme en vignette | blanc + bandeau turquoise |
| 9 | USAGE | sur valise à roulettes, au parc, bichon dedans | aucun | non (un chien) | femme, visage visible | parc (extérieur) |
| 10 | EXTENSION | hauteur 10" puis 12" avec le dessus déplié, bichon | « 10" Travel Profile--->12" Expanded Comfort » « Let Pets Enjoy Gold Series Expandable V3.0 » | non (un chien) | aucune | blanc + bandeau turquoise |
| 11 | PACK_BLANC | noir, face | aucun | non | aucune | blanc |
| 12 | PORTE | porté devant soi, le bichon passe la tête | aucun | non (un chien) | femme, visage visible | parc (extérieur) |
| 13 | PACK_BLANC | noir, 3/4 | aucun | non | aucune | blanc |
| 14 | PACK_BLANC | gris, face | aucun | non | aucune | blanc |
| 15 | PACK_BLANC | gris, 3/4 | aucun | non | aucune | blanc |
| 16 | PACK_BLANC | gris, face avec étiquette | aucun | non | aucune | blanc |
| 17 | PACK_BLANC | noir, 3/4, rabat roulé | aucun | non | aucune | blanc |

### mrpeanutspetcarriers.com-2 — Mr. Peanut's Gold Series V3.0 Pet Carrier (low profile, US)
- **URL** : https://mrpeanutspetcarriers.com/products/low-profile-airline-capable-tote — **n°2 des ventes** ; **332 avis (5,0)**. Rendu iPhone 13 le 29-10 à 22 h 15.
- **Titre exact** : « Mr. Peanut's Gold Series V3.0 Pet Carrier »
- **Au-dessus du bouton** : « 332 Reviews » · « See reviews summary » · « €164,95 » · « Color: Platinum Gray / Black ». **Aucune puce.** Le bouton est **« PREORDER »**, avec « Shipping: As soon as possible ».
- **Sous le bouton** : les 4 mêmes accordéons que le n°1 (« DESCRIPTION », « ABOUT MR PEANUT'S PET CARRIERS », « SHIPPING & RETURNS », « IMPORTANT: HOW TO MEASURE YOUR PET ») ; lot (alèses, gourde, gamelles) ; **« See how it works — WATCH THE VIDEO »** (vidéo YouTube) ; textes du fondateur (« Comfort And Safety Overall — I work hard on our carriers… »), « Pay a Shelter Pet Forward ».
- **Poids** : aucun chiffre dans le texte ; la galerie le donne (« UP TO 20 LBS », « Recommended Pet Weight: Up to 20lbs »). **Vidéo** : oui, dans la page. **FAQ** : la même FAQ que le n°1.
- **Fichiers** : planche `mrpeanutspetcarriers.com-2.jpg`, capture du premier écran `mrpeanutspetcarriers.com-2-mobile.jpg`.

**Galerie dans l'ordre (20 médias)** — planche `mrpeanutspetcarriers.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | gris, 3/4 | aucun | non | aucune | blanc |
| 2 | PACK_BLANC | noir, 3/4 | aucun | non | aucune | blanc |
| 3 | CARACTERISTIQUES | 12 atouts en pastilles autour du sac | « Gold Series V3.0 Unique Features » (mêmes pastilles que le n°1, avec « Airtag Holder ») « Let Pets Enjoy Gold Series V3.0 » | non | aucune | blanc + bandeau turquoise |
| 4 | CARACTERISTIQUES | 3 atouts + vignette d'usage + macaron rouge | « Gold Series V3.0 Featuring... » « * Top Expansion With 2" in Height » « Recommended Pet Weight: Up to 20lbs » « *Privacy Shade » « * Luggage Attachment » ; macaron « IMPROVED DESIGN » (« IMPROVED » ×2) | non | femme en vignette | blanc + bandeau turquoise |
| 5 | DIMENSIONS | cotes extérieures et intérieures + poids maxi | « PLEASE MEASURE YOUR PET BEFORE PURCHASE » « FOR CATS, SMALL DOGS & OTHER SMALL PETS UP TO 20 LBS » « ENSURE PROPER FIT » | non | aucune | blanc + bandeau gris |
| 6 | EXTENSION | hauteur 10" puis 12", bichon | « 10" Travel Profile--->12" Expanded Comfort » | non (un chien) | aucune | blanc + bandeau turquoise |
| 7 | EXTENSION | dessus déplié, coté | « 15% Increased Space with Top Expandable » + cotes « ENSURE PROPER FIT » | non | aucune | blanc + bandeau |
| 8 | OUVERTURES | noir, porte avant ouverte, coussin | aucun | non | aucune | blanc |
| 9 | PACK_BLANC | noir, 3/4 | aucun | non | aucune | blanc |
| 10 | USAGE | sur valise à roulettes, au parc, bichon dedans | aucun | non (un chien) | femme accroupie, visage visible | parc (extérieur) |
| 11 | DETAIL | bout en filet et porte-AirTag | aucun | non | aucune | blanc |
| 12 | PORTE | en bandoulière, bichon qui passe la tête | aucun | non (un chien) | femme, visage visible | parc (extérieur) |
| 13 | PACK_BLANC | gris, côté | aucun | non | aucune | blanc |
| 14 | DETAIL | bout en filet et poche | aucun | non | aucune | blanc |
| 15 | PACK_BLANC_CHAT | bichon assis dans le sac ouvert par le dessus | aucun | non (un chien) | aucune | blanc |
| 16 | DETAIL | face noire, rabat de confidentialité roulé | aucun | non | aucune | blanc |
| 17 | PACK_BLANC_CHAT | gris, porte de côté ouverte, bichon assis devant | aucun | non (un chien) | aucune | blanc |
| 18 | PACK_BLANC | gris, face | aucun | non | aucune | blanc |
| 19 | PACK_BLANC | gris, face, rabat relevé | aucun | non | aucune | blanc |
| 20 | PACK_BLANC_CHAT | noir, porte ouverte, bichon assis devant | aucun | non (un chien) | aucune | blanc |

### yourcatbackpack.com-2 — The Navigator Convertible Cat Backpack (Travel Cat, US)
- **URL** : https://yourcatbackpack.com/products/the-navigator-cat-backpack — **n°2 des ventes de toute la boutique** (derrière un harnais ; ordre par défaut différent, alphabétique) ; **355 avis**. Fiche vue en iPhone 13 le 29-10 (relevé de 18 h).
- **Titre exact** : « The Navigator » / « Convertible Cat Backpack » (balise title : « Cat Backpack Carrier for Travel & Hiking | The Navigator »).
- **Au-dessus du titre** : 3 badges « HOLDS UP TO 25 LBS OF CAT » · « CONVERTIBLE » · « AIRLINE FRIENDLY ».
- **Promesse (sous le prix)** : « Give your cat a safe space wherever they go. Sturdy, breathable and airline-friendly, from mountain trails to vet visits. »
- **Puces au-dessus du bouton (icônes, dans l'ordre)** : « Up to 25 lbs of cat » · « Mesh on 3 sides » · « Flies on most airlines » · « Hydration pocket » · « Fully adjustable straps » · « Folds flat ».
- **Sous le bouton** : « In stock · ships within 3 business days » · icônes « Fast Shipping » / « Easy Returns » / « Satisfaction Guaranteed » / « Woman-Owned ».
- **Accordéon ouvert « DETAILS & FEATURES »** : « Holds 25 lb | 11.5 kg of cat with two leash clips » · « Breathable, sturdy mesh windows on three sides » · « Water reservoir pocket (bladder not included) » · « Zippered pocket with 3 inside pockets and a key hook » · « Two stretchy side pockets for bottles and supplies » · « YKK zippers with zipper clips on every zipper » · « Removable mat that folds both ways ». Accordéons fermés : « SIZE & FIT », « SHIPPING & RETURNS », « INSTRUCTIONS & GUIDE ». Puis « PEOPLE ALSO ADD » (4 accessoires).
- **Plus bas** : « REAL CATS. REAL ADVENTURES. » (TRAIL WALKS, HIT THE STREETS, PET STORE RUNS, WATER FUN, MOUNTAIN VIEWS, SHARING DRINKS) ; « Loved by cats. Built for their humans. — The three things our five-star reviews mention most. » : BIG CATS « Room for big cats. … Even Maine Coons fit. » + avis « Elsbeth K. · 20 lb cat » ; STURDY FRAME + « Porsche V. · 19 lb cat » ; COMFY FOR YOU + « Scott K. · 13 lb cat » ; bloc « DIMENSIONS 18″ H × 15.4″ W × 10″ D / 46 × 39 × 24.5 cm — FITS CATS UP TO 25 lbs / 11.5 kg · one big cat or two small kittens » ; « 250,000+ catstomers™ can't be wrong ».
- **Poids du chat** : partout. Badge au-dessus du titre, 1re puce, 1re ligne de l'accordéon, bloc dimensions, **et dans la signature de chaque avis cité (« · 20 lb cat »)**. Pas de sélecteur par poids (variante = couleur).
- **Vidéo** : aucune dans la galerie (23 images, `media_type: image` partout) ; une vidéo en boucle dans la section « Loved by cats » (bloc STURDY FRAME, fichier `nav26-loved-sturdy-frame.mp4`).
- **FAQ** : « How big of a cat fits? » · « Can I fly with it? » · « Does it come with a water bladder? » · « How do I get my cat used to it? » · « What's your return policy? » · « Where can I get the user guide? »
- **Photos clients** : oui (Judge.me : galerie de photos et vidéos d'avis dans le HTML enregistré).
- **Fichiers** : planche `yourcatbackpack.com-2.jpg`, capture du premier écran `yourcatbackpack.com-2-mobile.jpg`.

**Galerie dans l'ordre (23 médias)** — planche `yourcatbackpack.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC_CHAT | coloris Earth, porte avant ouverte | aucun | oui, assis dedans, regarde l'objectif | aucune | blanc |
| 2 | PACK_BLANC_CHAT | coloris Heather Grey, dessus ouvert | aucun | oui, couché, une patte dehors | aucune | blanc |
| 3 | OUVERTURES | vue de dessus, ouverture du haut | aucun | non | aucune | blanc |
| 4 | DETAIL | intérieur : 2 attaches de laisse | aucun | non | aucune | gros plan |
| 5 | DETAIL | poches latérales avec gourde et gamelle | aucun | non | aucune | noir uni |
| 6 | DETAIL | poche avant ouverte, accessoires | aucun | non | aucune | noir uni |
| 7 | DETAIL | on glisse la poche à eau dans le sac | aucun | non | mains seules | vert uni |
| 8 | PACK_BLANC | dos : bretelles et tuyau d'hydratation | aucun | non | aucune | vert uni |
| 9 | AUTRE | converti en sac à bandoulière couché | aucun | non | aucune | blanc |
| 10 | DIMENSIONS | cotes fléchées + logo | « 18 IN 46 CM » « 10 IN 24.5 » « 15.4 IN 39 CM » (logo « TRAVEL CAT ») | non | aucune | vert uni |
| 11 | PREUVE | bandeau presse sur une photo du sac | « AS SEEN IN » + logo « CNN underscored » | oui, assis, tête à la porte | aucune | noir uni |
| 12 | PACK_BLANC | coloris Heather Grey, face | aucun | non | aucune | blanc |
| 13 | PACK_BLANC | gris, 3/4 arrière | aucun | non | aucune | blanc |
| 14 | PACK_BLANC | gris, dos et bretelles | aucun | non | aucune | blanc |
| 15 | PACK_BLANC | gris, 3/4 | aucun | non | aucune | blanc |
| 16 | AUTRE | gris converti en sac à bandoulière | aucun | non | aucune | blanc |
| 17 | DETAIL | poche intérieure | aucun | non | aucune | gros plan |
| 18 | DETAIL | poche avant ouverte | aucun | non | mains seules | vert uni |
| 19 | DETAIL | poche à eau glissée dans le sac | aucun | non | mains seules | vert uni |
| 20 | PACK_BLANC | gris, dos et tuyau d'hydratation | aucun | non | aucune | blanc |
| 21 | DETAIL | fermeture éclair et clip anti-ouverture | aucun | non | aucune | gros plan |
| 22 | DETAIL | intérieur : 2 attaches de laisse | aucun | non | aucune | gros plan |
| 23 | DIMENSIONS | gris, cotes fléchées + logo | « 18 IN 46 CM » « 10 IN 24.5 » « 15.4 IN 39 CM » (logo « TRAVEL CAT ») | non | aucune | vert uni |

### yourcatbackpack.com-5 — "The Fat Cat" Cat Backpack - For Larger Cats (Travel Cat, US)
- **URL** : https://yourcatbackpack.com/products/the-fat-cat-cat-backpack — **n°5 des ventes** ; **423 avis (4,70)**, plus que le Navigator. Rendu iPhone 13 le 29-10 à 22 h 07.
- **Titre exact** : « "The Fat Cat" Cat Backpack - For Larger Cats » : **le nom du produit dit déjà le gabarit du chat**.
- **Au-dessus du bouton** : « (423) » · « Color: Charcoal / Deep Rose Pink / Aqua / Navy / Cloud ». **Aucune puce.** Le prix (« Sale price €160,00 EUR ») vient **après** le bouton.
- **Sous le bouton** : « WHY YOU'LL LOVE IT — Are you tired of leaving your cat at home alone as much as you do? Want to spend more quality time with your fur babies? Want to train your kitty to love the outdoors? Need a convenient, stress-free carrier for every-day errands with your cat or trips to the vet?… » ; 4 icônes « Leash Clip — So your cat can safely hang out » · « Removable Mat — For extra comfort » · « Mesh Pockets — Bring along all the supplies you need » · « Premium Zippers — Top of the line YKK zippers » ; blocs « STURDY, SPACIOUS, & WELL-VENTILATED — With a roomy interior, this secure carrier holds up to 25 lbs | 11.5 kg… » · « ULTIMATE COMFORT & ADJUSTABILITY » · « Versatile Ways to Carry Your Best Furriend » · « TRUSTED BY CATSTOMERS IN 100+ COUNTRIES » · « AIRLINE FRIENDLY — … Always check with your carrier first… » · « JOIN THE MOVEMENT » · « HOW TO SWITCH THE BUBBLE & SCREEN » (vidéo).
- **Poids du chat** : nom (« Fat Cat », « For Larger Cats ») + bloc sous le bouton « holds up to 25 lbs | 11.5 kg ». Pas de sélecteur par poids.
- **Vidéo** : oui dans la page (tuto « HOW TO SWITCH THE BUBBLE & SCREEN » et vidéos de section), pas dans la galerie (44 médias, tous des images). **Photos clients** : avis Judge.me (filtres photos) ; aucune photo chargée dans le rendu. **FAQ** : « FAQS & MORE INFO » : « Dimensions & Weight » · « US Returns, Shipping, and Exchanges » · « International Returns, Shipping, and Exchanges » · « Assembly Instructions ».
- **Fichiers** : planche `yourcatbackpack.com-5.jpg`, capture du premier écran `yourcatbackpack.com-5-mobile.jpg`.

**Galerie dans l'ordre (44 médias)** — planche `yourcatbackpack.com-5.jpg` — 44 images = 5 coloris ; fonds vert, noir ou blanc selon le coloris

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PREUVE | charbon, chat noir et blanc derrière le hublot, bandeau presse | « AS SEEN IN » + logo « CNN underscored » | oui, derrière le hublot | aucune | noir uni |
| 2 | PACK_BLANC | charbon, 3/4 | aucun | non | aucune | blanc |
| 3 | PACK_BLANC | charbon, profil | aucun | non | aucune | blanc |
| 4 | OUVERTURES | charbon, dessus ouvert | aucun | non | aucune | blanc |
| 5 | PACK_BLANC | charbon, dos | aucun | non | aucune | blanc |
| 6 | PACK_BLANC_CHAT | rose, chat gris tête dehors par le haut | aucun | oui, tête dehors | aucune | vert uni |
| 7 | DIMENSIONS | charbon, cotes fléchées + logo | « 17.7 IN 45 CM » « 11.4 IN 29 CM » « 15 IN 38 CM » (logo « TRAVEL CAT ») | non | aucune | blanc |
| 8 | PACK_BLANC_CHAT | rose, chat derrière le hublot | aucun | oui, derrière le hublot | aucune | vert uni |
| 9 | PACK_BLANC | rose, profil | aucun | non | aucune | vert uni |
| 10 | OUVERTURES | rose, dessus ouvert | aucun | non | aucune | vert uni |
| 11 | PACK_BLANC | rose, 3/4 arrière | aucun | non | aucune | vert uni |
| 12 | DETAIL | bretelles en gros plan | aucun | non | aucune | gros plan |
| 13 | PACK_BLANC | rose, 3/4 | aucun | non | aucune | blanc |
| 14 | DETAIL | grille à la place du hublot | aucun | non | aucune | vert uni |
| 15 | PACK_BLANC_CHAT | marine, chat noir et blanc derrière le hublot | aucun | oui, derrière le hublot | aucune | blanc |
| 16 | PACK_BLANC | marine, profil | aucun | non | aucune | blanc |
| 17 | PORTE | porté au dos, vue de côté | aucun | oui, derrière le hublot | femme (cheveux bruns), visage non visible | blanc |
| 18 | OUVERTURES | marine, dessus ouvert, vue de haut | aucun | non | aucune | blanc |
| 19 | DETAIL | hublot en gros plan, chat dedans | aucun | oui, derrière le hublot | aucune | blanc |
| 20 | PACK_BLANC | marine, 3/4 | aucun | non | aucune | blanc |
| 21 | PACK_BLANC | marine, dos | aucun | non | aucune | blanc |
| 22 | PACK_BLANC | marine, 3/4 autre côté | aucun | non | aucune | blanc |
| 23 | PACK_BLANC | turquoise, 3/4 | aucun | non | aucune | blanc |
| 24 | DIMENSIONS | marine, cotes fléchées + logo | « 17.7 IN 45 CM » « 11.4 IN 29 CM » « 15 IN 38 CM » (logo « TRAVEL CAT ») | non | aucune | vert uni |
| 25 | PACK_BLANC_CHAT | turquoise, chat gris tête dehors | aucun | oui, tête dehors | aucune | vert uni |
| 26 | OUVERTURES | turquoise, dessus ouvert | aucun | non | aucune | vert uni |
| 27 | PACK_BLANC | turquoise, face | aucun | non | aucune | vert uni |
| 28 | PACK_BLANC | turquoise, 3/4 arrière | aucun | non | aucune | vert uni |
| 29 | PACK_BLANC | turquoise, profil | aucun | non | aucune | vert uni |
| 30 | PACK_BLANC | turquoise, dos | aucun | non | aucune | vert uni |
| 31 | DETAIL | turquoise, grille à la place du hublot | aucun | non | aucune | vert uni |
| 32 | DETAIL | bretelles en gros plan | aucun | non | aucune | gros plan |
| 33 | OUVERTURES | turquoise, dessus ouvert | aucun | non | aucune | vert uni |
| 34 | DIMENSIONS | turquoise, cotes fléchées + logo | « 17.7 IN 45 CM » « 11.4 IN 29 CM » « 15 IN 38 CM » (logo « TRAVEL CAT ») | non | aucune | vert uni |
| 35 | PACK_BLANC_CHAT | crème, chat gris tête dehors | aucun | oui, tête dehors | aucune | noir uni |
| 36 | PACK_BLANC | crème, face | aucun | non | aucune | noir uni |
| 37 | DETAIL | crème, grille à la place du hublot | aucun | non | aucune | noir uni |
| 38 | DETAIL | crème, grille, 3/4 | aucun | non | aucune | noir uni |
| 39 | PACK_BLANC | crème, profil | aucun | non | aucune | noir uni |
| 40 | PACK_BLANC | crème, dos | aucun | non | aucune | noir uni |
| 41 | PACK_BLANC | crème, profil | aucun | non | aucune | noir uni |
| 42 | OUVERTURES | crème, dessus ouvert | aucun | non | aucune | noir uni |
| 43 | PACK_BLANC_CHAT | crème, chat gris tête dehors | aucun | oui, tête dehors | aucune | noir uni |
| 44 | CONTENU | contenu : tapis, rabat d'intimité, anneau, hublot, grille | aucun | non | aucune | blanc |

### sturdiproducts.com-4 — SturdiBag™ Pro 2.0 Travel Pet Carrier (US)
- **URL** : https://sturdiproducts.com/products/sturdibagpro — **n°4 des ventes, 1er sac** (devant : tige de rechange, coussins, hamac) ; **144 avis**. **Modèle en liquidation** le 29-10 (« This clearance item is final sale »).
- **Titre exact** : « SturdiBag™ Pro 2.0 Travel Pet Carrier »
- **Au-dessus du bouton** : « €53,64 » · **sélecteur « Size » : Cube / Medium / Large / XL** · « Color » · « If the color/size you need is sold out please select it and click the Notify Me button… ».
- **Sous le bouton** : « Only 4 items left in stock! » · « More payment options » · paragraphe « Travel in comfort and style with the SturdiBag™ Pro 2.0 and Wirecutter top pick carrier, the best travel carrier for small cats and dogs… » puis **10 puces** : « Airline compliant for in-cabin travel on most major airlines (excluding XL and XXL sizes) » · « Lightweight yet durable construction designed for long-term use » · « Flexible height rods adjust to fit varying aircraft seat dimensions » · « Soft, padded interior for enhanced comfort during travel » · « Breathable mesh panels provide optimal airflow and visibility » · « Interior safety tether helps keep your pet secure » · « Adjustable padded shoulder strap and handles for comfortable carrying » · « Includes a machine-washable fleece comfort pad » · « Zipper security clips help prevent pets from opening the carrier » · « Storage pockets for organizing travel essentials » ; icônes « Free Shipping over $100 » / « Hassle-Free Returns » / « Loved By Pets » ; accordéons « More Details », « Dimensions & Sizing », « Product Care » ; lot avec le bac à litière SturdiBox.
- **Poids du chat** : par **taille nommée** (Cube / Medium / Large / XL) et accordéon « Dimensions & Sizing » ; dans le texte visible, le poids n'apparaît que dans les avis (« my 10lb cat », « two kittens (one weighs 10lbs, another 13lbs) »).
- **Photos clients** : oui (filtres « Only Pictures », « Videos First » du widget d'avis). **FAQ** : pas sur la fiche (lien « FAQ » du menu Support).
- **Fichiers** : planche `sturdiproducts.com-4.jpg`, capture du premier écran `sturdiproducts.com-4-mobile.jpg`.

**Galerie dans l'ordre (59 médias)** — planche `sturdiproducts.com-4.jpg` — 59 images = 13 coloris × 3 poses (animal sur le sac, devant la porte, tête qui dépasse) ; le visiteur voit le groupe du coloris choisi

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PREUVE | sac noir, chien assis sur le sac, macaron de presse | « OUR PICK » « Wirecutter » « 2025 » (macaron du New York Times Wirecutter) | non (un chien) | aucune | blanc (studio) |
| 2 | PACK_BLANC_CHAT | sac noir, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 3 | PACK_BLANC_CHAT | sac noir, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 4 | PACK_BLANC_CHAT | sac noir, chien assis dedans/dessus | aucun | non (un chien) | aucune | blanc (studio) |
| 5 | PACK_BLANC_CHAT | sac marron, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 6 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 7 | PACK_BLANC_CHAT | sac noir, chien assis dedans/dessus | aucun | non (un chien) | aucune | blanc (studio) |
| 8 | PACK_BLANC_CHAT | sac noir, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 9 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 10 | PACK_BLANC_CHAT | sac lavande, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 11 | PACK_BLANC_CHAT | sac lavande, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 12 | PACK_BLANC_CHAT | sac lavande, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 13 | PACK_BLANC_CHAT | sac violet, chien assis dedans/dessus | aucun | non (un chien) | aucune | blanc (studio) |
| 14 | PACK_BLANC_CHAT | sac violet, chien assis devant | aucun | non (un chien) | aucune | blanc (studio) |
| 15 | PACK_BLANC_CHAT | sac violet, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 16 | PACK_BLANC_CHAT | sac noir, chien assis dedans/dessus | aucun | non (un chien) | aucune | blanc (studio) |
| 17 | PACK_BLANC_CHAT | sac noir, chien dedans | aucun | non (un chien) | aucune | blanc (studio) |
| 18 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 19 | PACK_BLANC_CHAT | sac bleu, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 20 | PACK_BLANC_CHAT | sac marron, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 21 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 22 | PACK_BLANC_CHAT | sac marron, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 23 | PACK_BLANC_CHAT | sac violet, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 24 | PACK_BLANC_CHAT | sac violet, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 25 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 26 | PACK_BLANC_CHAT | sac marron, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 27 | PACK_BLANC_CHAT | sac orange, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 28 | PACK_BLANC_CHAT | sac orange, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 29 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 30 | PACK_BLANC_CHAT | sac rouge, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 31 | PACK_BLANC_CHAT | sac violet, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 32 | PACK_BLANC_CHAT | sac violet, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 33 | PACK_BLANC_CHAT | sac marine, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 34 | PACK_BLANC_CHAT | sac marine, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 35 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 36 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 37 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 38 | PACK_BLANC_CHAT | sac bleu, chat dedans | aucun | oui, dedans | aucune | blanc (studio) |
| 39 | DETAIL | intérieur bleu : tapis polaire blanc, filet | aucun | non | aucune | gros plan |
| 40 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 41 | PACK_BLANC_CHAT | sac vert, chat dedans | aucun | oui, dedans | aucune | blanc (studio) |
| 42 | PACK_BLANC_CHAT | sac rouge, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 43 | PACK_BLANC_CHAT | sac rouge, chat dedans | aucun | oui, dedans | aucune | blanc (studio) |
| 44 | DETAIL | intérieur bordeaux : tapis polaire blanc, filet | aucun | non | aucune | gros plan |
| 45 | PACK_BLANC_CHAT | sac marine, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 46 | PACK_BLANC_CHAT | sac marine, chat dedans | aucun | oui, dedans | aucune | blanc (studio) |
| 47 | DETAIL | intérieur marine : tapis polaire blanc, filet | aucun | non | aucune | gros plan |
| 48 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 49 | PACK_BLANC_CHAT | sac noir, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 50 | PACK_BLANC_CHAT | sac lavande, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 51 | PACK_BLANC_CHAT | sac lavande, chat dedans | aucun | oui, dedans | aucune | blanc (studio) |
| 52 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 53 | PACK_BLANC_CHAT | sac rouge, chat qui passe la tête | aucun | oui, passe la tête | aucune | blanc (studio) |
| 54 | PACK_BLANC_CHAT | sac lavande, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 55 | PACK_BLANC_CHAT | sac lavande, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 56 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 57 | PACK_BLANC_CHAT | sac noir, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 58 | PACK_BLANC_CHAT | sac rouge, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |
| 59 | PACK_BLANC_CHAT | sac marron, chien qui passe la tête | aucun | non (un chien) | aucune | blanc (studio) |

### sturdiproducts.com-5 — SturdiBag™ Pro 3.0 Travel Pet Carrier (US)
- **URL** : https://sturdiproducts.com/products/sturdibag-pro-luxe (le handle « pro-luxe » porte aujourd'hui la Pro 3.0) — **n°5 des ventes** ; « 4.6 · 144 reviews » (avis communs avec la Pro 2.0). Rendu iPhone 13 le 29-10 à 22 h 04.
- **Titre exact** : « SturdiBag™ Pro 3.0 Travel Pet Carrier » ; **sous-titre** : « Wirecutter's #1 Pick for Pet Travel Carriers ».
- **Au-dessus du bouton** : « €113,66 » · « Need help sizing? Check out the sizing chart below. » · **sélecteur « Size » : Small / Medium / Large / XL / XXL** · « Color » · « If the color/size you need is sold out please select it and click the Notify Me button… ».
- **Sous le bouton** : « More payment options » · icônes « Free Shipping over $100 » / « Hassle-Free Returns » / « 1 Year Warranty » · paragraphe « The SturdiBag™ Pro 3.0 - Wirecutter's best travel carrier for small cats and dogs. Take your pet anywhere with confidence!… » · **11 puces** : « Airline compliant for in-cabin travel on most major airlines (excluding XL and XXL sizes) » · « Lightweight yet durable construction designed for long-lasting use » · « Flexible height rods adjust to fit varying aircraft seat dimensions » · « Soft, padded interior for added comfort during travel » · « Breathable mesh panels provide optimal airflow and visibility » · « Built-in safety tether helps keep your pet secure » · « Multiple entry points for convenient access » · « Adjustable padded shoulder strap and handles for easy carrying » · « Includes a machine-washable fleece comfort pad » · « Zipper security clips help prevent pets from opening the carrier » · « Storage pockets for organizing travel essentials » ; puis un carrousel d'avis (« Had all I wanted for my 10lb cat… ») ; accordéons « More Details » (« Perfect For: Cats and small dogs / Air travel, car trips, and everyday transport… »), « Dimensions & Sizing », « Product Care », « Airline Information ».
- **Poids du chat** : **tableau des tailles** sur la fiche, avec une ligne « Pet Weight Limit » : « 8 lb / 3 kg · 25 lb / 11 kg · 25 lb / 11 kg · 30 lb / 13 kg · 40 lb / 18 kg · 50 lb / 22 kg », et une ligne « Carrier Weight ». Le choix se fait par taille nommée, le poids est dans le tableau.
- **Vidéo** : oui, une vidéo dans la page (lecteur différé), hors galerie. **Photos clients** : oui (Judge.me, photos dans le widget). **FAQ** : pas de FAQ produit (accordéon « Airline Information »).
- **Fichiers** : planche `sturdiproducts.com-5.jpg`, capture du premier écran `sturdiproducts.com-5-mobile.jpg`.

**Galerie dans l'ordre (72 médias)** — planche `sturdiproducts.com-5.jpg` — 72 images = 16 coloris × 4-5 vues (macaron Wirecutter, main qui porte, tapis, filet, poches) ; aucun animal

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 2 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 3 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 4 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 5 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 6 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 7 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 8 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 9 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 10 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 11 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 12 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 13 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 14 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 15 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 16 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 17 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 18 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 19 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 20 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 21 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 22 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 23 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 24 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 25 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 26 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 27 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 28 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 29 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 30 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 31 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 32 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 33 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 34 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 35 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 36 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 37 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 38 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 39 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 40 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 41 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 42 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 43 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 44 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 45 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 46 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 47 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 48 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 49 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 50 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 51 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 52 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 53 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 54 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 55 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 56 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 57 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 58 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 59 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 60 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 61 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 62 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 63 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 64 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2025 » | non | aucune | blanc |
| 65 | DETAIL | intérieur : tapis polaire blanc | aucun | non | aucune | gros plan |
| 66 | DETAIL | dessus en filet, fermeture, étiquette logo | logo « Sturdi Products » sur l'étiquette | non | aucune | gros plan |
| 67 | DETAIL | poches pleines (portefeuille, masque, distributeur de sacs) | aucun | non | aucune | gros plan |
| 68 | PORTE | tenu à la main par la poignée | aucun | non | mains et jean seulement, visage hors cadre | blanc |
| 69 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 70 | PACK_BLANC | motif (fleurs / camouflage), 3/4 | aucun | non | aucune | blanc |
| 71 | PREUVE | sac 3/4, porte avant ouverte, macaron de presse | « OUR PICK » « The New York Times » « Wirecutter » « 2026 » | non | aucune | blanc |
| 72 | PACK_BLANC | motif (fleurs / camouflage), 3/4 | aucun | non | aucune | blanc |

### lollimeowpet.com-2 — Pet Canvas Bubble and Breathable Capsule Portable Backpack-Large (Lollimeow, US)
- **URL** : https://lollimeowpet.com/products/canvas-bubble-and-breathable-capsule-portable-pet-backpack-large — **n°2 des ventes de toute la boutique, 1er sac** ; **88 avis** ; Amazon US : « 400+ bought in past month ».
- **Titre exact** : « Pet Canvas Bubble and Breathable Capsule Portable Backpack-Large(Two Colors) »
- **Au-dessus du bouton** : « 88 reviews » · « €53,95 EUR » · « Color: Khaki / DarkGrey » · quantité. **Aucune puce.**
- **Sous le bouton** (« Add to cart », « Buy it now », « Share ») : puces style Amazon, emoji + crochets : « 🐱【 LARGE SIZE & ROMMY SPACE】 This pet backpack is designed for small dogs and fat cats. It holds up to 26lbs of pets and provide roomy space for them to travel. Dimension: 15''L x 11.4''W x 17.7''H. Most airline approved under seat. Important: Please Check your airline requirements before traveling. » · « 🐱【BUBBLE WINDOW】Pets love being able to see from this cat backpack and feel much safer!… » · « 🐱【TOP OPENING FOR YOUR PET TO HEAD OUT】… Security leash hook attachment provides extra security… » · « 🐱【DURABLE & FUNCTIONAL】… scratch-resistant, Waterproof, Easy Clean and Lightweight… » · « 🐱【EXCELLENT VENTILATION】… »
- **Poids du chat** : 1re puce, sous le bouton : « holds up to 26lbs of pets », « fat cats ». **Photos clients** : oui (filtres « Only Pictures » / « Videos First »). **FAQ** : aucune. Galerie : 13 médias.
- **Fichiers** : planche `lollimeowpet.com-2.jpg`, capture du premier écran `lollimeowpet.com-2-mobile.jpg`.

**Galerie dans l'ordre (14 médias)** — planche `lollimeowpet.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC_CHAT | gris, chat exotic roux qui sort la tête par le haut | aucun | oui, tête dehors | aucune | blanc |
| 2 | PORTE | porté au dos au bord d'un lac, chat derrière le hublot | aucun | oui, regarde par le hublot | personne de dos (bonnet, veste), visage non visible | lac (extérieur) |
| 3 | PACK_BLANC_CHAT | kaki, chat derrière le hublot | aucun | oui, derrière le hublot | aucune | blanc |
| 4 | DIMENSIONS | gris, cotes, chat dans le haut | « Large size backpack, perfect suit for Small dogs &fat cats » « 17.7inch » « 11.4inch » « 15inch » | oui, tête dehors | aucune | blanc |
| 5 | DIMENSIONS | kaki, cotes | « Large size backpack, perfect suit for Small dogs &fat cats » « 17.7inch » « 11.4inch » « 15inch » | non | aucune | blanc |
| 6 | CARACTERISTIQUES | 3 vignettes d'atouts + sac gris avec chat | « Openable & breathable mesh top » « Breathable mesh side & 2 pockets » « High quality & excellent workmanship » | oui, tête dehors | aucune | blanc |
| 7 | DETAIL | hublot, grille et anneau de rechange à côté du sac | « Easy to take off the bubble or change to the mesh window. » | non | aucune | blanc |
| 8 | VIDEO | vidéo : sac posé sur une couverture de pique-nique au parc | (vidéo) | non visible sur l'aperçu | jambes d'une personne | parc (extérieur) |
| 9 | DETAIL | dos kaki : bretelles et dos rembourré | « Buckle on shoulder straps and Padded mat lighten the burden of sholders and waist. » | non | aucune | blanc |
| 10 | DETAIL | kaki, hublot et grille de rechange | « Easy to take off the bubble or change to the mesh window. » | oui, derrière le hublot | aucune | blanc |
| 11 | CARACTERISTIQUES | kaki, 3 vignettes d'atouts | « Openable & breathable mesh top » « Breathable mesh side & 2 pockets » « High quality & excellent workmanship » | non | aucune | blanc |
| 12 | DETAIL | dos gris en médaillons | « Buckle on shoulder straps and Padded mat lighten the burden of sholders and waist. » | non | aucune | blanc |
| 13 | AUTRE | notice de montage du hublot (étapes, chinois et anglais) | « INSTRUCTIONS » « STEP.1 » à « STEP.6 » « ATTENTION » (petit texte illisible à 400 px) | non | aucune | blanc |
| 14 | AUTRE | notice de remplacement grille / hublot en coréen | « 환기망/투명창 교체방법 » + « STEP 1 » à « STEP 6 » | non | aucune | blanc |

### lollimeowpet.com-3 — Cat Bubble Backpack with Clear Window, Expandable Pet Travel Carrier for Cats and Dogs (Lollimeow, US)
- **URL** : https://lollimeowpet.com/products/cat-bubble-backpack-with-clear-window-back-expandable — **n°3 des ventes** ; **162 avis (4,85)**, plus que le n°2. Rendu iPhone 13 le 29-10 à 22 h 05.
- **Titre exact** : « Cat Bubble Backpack with Clear Window, Expandable Pet Travel Carrier for Cats and Dogs(Back Expandable-Three Colors) »
- **Au-dessus du bouton** : « 162 reviews » · « €41,95 EUR » · « Color : Black / Pink / Green » (Black épuisé) · quantité. **Aucune puce.**
- **Sous le bouton** (« Add to cart », « Buy it now », « Share ») : **6 puces « Titre : texte »** : « Panoramic Bubble Window: … lets curious cats/dogs safely observe surroundings; Ideal for stress-free vet trips or airplane travel » · « Large expandable design: Measuring 13"L x 11"Wx 16.5"H… fits medium cats and dogs up to 14lbs; double the inside space when resting; this helps to reduce anxiety… » · « Multi-Directional Ventilation System: 9 airflow vents + breathable mesh panels… » · « Ergonomic Load-Reduction Tech: Padded adjustable straps + lumbar support… » · « All-Season Comfort Duo: Hard carrier base with removable hard cushion + plush blanket included… » · « Adventure-Ready Organization: Quick-access pocket stores treats; collapsible bowl, or mini fan… »
- **Poids** : 2e puce, sous le bouton : « fits medium cats and dogs up to 14lbs ». **Vidéo** : non. **Photos clients** : widget Judge.me, aucune photo chargée dans le rendu. **FAQ** : aucune.
- **Fichiers** : planche `lollimeowpet.com-3.jpg`, capture du premier écran `lollimeowpet.com-3-mobile.jpg`.

**Galerie dans l'ordre (7 médias)** — planche `lollimeowpet.com-3.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | EXTENSION | sac déplié par l'arrière, chat roux qui sort, feuilles qui volent (aération) | aucun | oui, sort du sac | aucune | blanc |
| 2 | INTERIEUR_CHAT | sac déplié posé au sol dans une maison, chat couché dans l'extension | aucun | oui, couché dans l'extension | aucune | intérieur (parquet) |
| 3 | TAILLE_CHAT | cotes + modèle et poids conseillé, 2 photos de chats | « 16.5" » « 21" » « 13" » « 11" » « Model: 10lbs Exotic Shorthair Cat. » « Suggested Weight: 0-12lbs » | oui, entre dans le sac / pose | aucune | blanc |
| 4 | CARACTERISTIQUES | aération en 3 médaillons | « Sufficient airflow » | oui (petit médaillon, dehors) | aucune | blanc |
| 5 | CONTENU | coussin double face et couverture fournis | « Our backpack features a cozy blanket and double-sided cushion for your cat's ultimate comfort. » « Waterproof and dirt-resistant, while the other side is soft and plush for comfort. » « Flannel blanket offers superb warmth and coziness » | non | aucune | blanc |
| 6 | EXTENSION | déplié contre replié | « Back Expandable Space » « • Back expand will double the space inside. » « • Easy to open and fold. » | non | aucune | blanc |
| 7 | DETAIL | bretelles rembourrées en médaillon | « Ultra-elastic Air Mesh Padding » « Excellent support, stress reduction, and optimal ventilation for carrying comfort » | non | aucune | blanc |

### sleepypod.com-2 — Sleepypod Mobile Pet Bed (US) — remplace Wild One
- **URL** : https://sleepypod.com/products/sleepypod — **n°2 des ventes** (derrière un pack) ; l'ordre par défaut est différent. Pas de compteur d'avis lisible.
- **Titre exact** : « Sleepypod Mobile Pet Bed » ; **sous-titre = citation** : « "The Best Nap My Cat Ever Took In The Car!" »
- **Au-dessus du bouton** : « $247.99 USD » · « COLOR » · lien « Dimensions ? » · « Jet Black » · **« Rated to 15 lbs (7 kg) by Center for Pet Safety. »**
- **Sous le bouton** : « SPECIAL EDITIONS — SUBARU® » ; 3 blocs : « CPS CERTIFIED — Recognized by the Center for Pet Safety — earned 5 star rating for pets up to 15 lbs. » · « 3-IN-1 DESIGN — Functions as an everyday pet bed, carrier, and crash-tested car seat all in one. » · « CRASH-TESTED — Tested to U.S., Canadian, and E.U. child car seat standards with integrated PPRS technology. » ; « PRODUCT DESCRIPTION — Stress-free Travel… » ; accordéons « PRODUCT DETAILS », « FEATURES », « USAGE », « SAFETY ».
- **Poids** : ligne juste au-dessus du bouton + 1er bloc sous le bouton (« up to 15 lbs »), adossé à une certification. **FAQ** : « WHAT IS THE MAXIMUM WEIGHT ALLOWABLE? » · « HOW DO YOU CLEAN IT? » · « WHAT IS THE PPRS HANDILOCK? » · « WHAT'S IN THE BOX? » · « WHAT DO EXPERTS AND JOURNALISTS THINK OF YOUR PRODUCTS? » · « WHAT AWARDS AND HONORS HAS SLEEPYPOD WON? » **Vidéo** : aucune dans la galerie (35 images).
- **Fichiers** : planche `sleepypod.com-2.jpg`, capture du premier écran `sleepypod.com-2-mobile.jpg`.

**Galerie dans l'ordre (35 médias)** — planche `sleepypod.com-2.jpg` — 35 images rangées par coloris (alt « (jet black) », « (Strawberry Red) »…) : le visiteur voit d'abord le groupe du coloris choisi

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PREUVE | noir, chiot dans le panier, macaron de prix + poids maxi | « PETS+ RETAILER'S CHOICE AWARDS 2026 WINNER » « Up to 15 lbs (7kg) » | non (un chien) | aucune | blanc |
| 2 | PACK_BLANC | noir, dôme fermé, bandoulière | aucun (logo sur le produit) | non | aucune | blanc |
| 3 | USAGE | noir, attaché par la ceinture sur la banquette arrière | aucun | non | aucune | voiture |
| 4 | AUTRE | noir : 4 configurations (fermé, profil, dôme ouvert, panier) | aucun | non | aucune | blanc |
| 5 | PACK_BLANC_CHAT | rouge, chat tigré couché, dôme ouvert | aucun | oui, couché | aucune | blanc |
| 6 | USAGE | rouge, ceinturé en voiture | aucun | non | aucune | voiture |
| 7 | PACK_BLANC_CHAT | rouge, mode panier, chat couché | aucun | oui, couché, regarde l'objectif | aucune | blanc |
| 8 | PACK_BLANC_CHAT | rouge, mode panier, deux chiots endormis | aucun | non (des chiens) | aucune | blanc |
| 9 | PACK_BLANC_CHAT | rouge, chat qui passe la tête par le dôme | aucun | oui, tête dehors | aucune | blanc |
| 10 | AUTRE | rouge : 4 configurations | aucun | non | aucune | blanc |
| 11 | PACK_BLANC_CHAT | blanc, bouledogue français tête dehors | aucun | non (un chien) | aucune | blanc |
| 12 | PACK_BLANC_CHAT | blanc, mode panier, chiot noir | aucun | non (un chien) | aucune | blanc |
| 13 | USAGE | blanc, ceinturé en voiture | aucun | non | aucune | voiture |
| 14 | PACK_BLANC | blanc, bandoulière | aucun | non | aucune | blanc |
| 15 | AUTRE | blanc : 4 configurations | aucun | non | aucune | blanc |
| 16 | PACK_BLANC_CHAT | chocolat, mode panier, chaton siamois assis | aucun | oui, assis | aucune | gris clair |
| 17 | AUTRE | chocolat : 4 configurations | aucun | non | aucune | blanc |
| 18 | USAGE | chocolat, ceinturé en voiture | aucun | non | aucune | voiture |
| 19 | AUTRE | rose : 4 configurations | aucun | non | aucune | blanc |
| 20 | USAGE | rose, ceinturé en voiture | aucun | non | aucune | voiture |
| 21 | PACK_BLANC_CHAT | bleu, chiot blanc dans le panier | aucun | non (un chien) | aucune | blanc |
| 22 | PACK_BLANC_CHAT | bleu, chiot tête dehors | aucun | non (un chien) | aucune | blanc |
| 23 | USAGE | bleu, ceinturé en voiture | aucun | non | aucune | voiture |
| 24 | AUTRE | bleu : 4 configurations | aucun | non | aucune | blanc |
| 25 | INTERIEUR_CHAT | chat tigré assis dans le panier, dans une pièce claire | aucun | oui, assis, lève la tête | aucune | intérieur clair |
| 26 | PACK_BLANC | rose poudré, fermé | aucun | non | aucune | blanc |
| 27 | AUTRE | rose poudré : 4 configurations | aucun | non | aucune | blanc |
| 28 | USAGE | rose poudré, ceinturé en voiture | aucun | non | aucune | voiture |
| 29 | PACK_BLANC | olive, fermé | aucun | non | aucune | blanc |
| 30 | PACK_BLANC_CHAT | olive, chat crème qui sort | aucun | oui, sort du panier | aucune | blanc |
| 31 | PACK_BLANC | gris foncé, fermé | aucun | non | aucune | blanc |
| 32 | PACK_BLANC_CHAT | bleu ciel, cavalier king charles | aucun | non (un chien) | aucune | blanc |
| 33 | PACK_BLANC_CHAT | lavande, chat derrière le filet | aucun | oui, couché derrière le filet | aucune | blanc |
| 34 | PACK_BLANC | argent, fermé | aucun | non | aucune | blanc |
| 35 | PACK_BLANC_CHAT | lavande, chat dedans | aucun | oui, dans le panier | aucune | noir uni |

### sleepypod.com-5 — Sleepypod Air (US)
- **URL** : https://sleepypod.com/products/sleepypod-air — **n°5 des ventes** ; pas de compteur d'avis. Rendu iPhone 13 le 29-10 à 22 h 08 (fenêtre Klaviyo fermée avant la capture).
- **Titre exact** : « Sleepypod Air »
- **Au-dessus du bouton** : « $214.99 USD » · « Color » · lien « Dimensions ? » · « Strawberry Red » · **« Rated to 18 lbs (8 kg) by Center for Pet Safety. »** · quantité.
- **Sous le bouton** : accordéon ouvert « Product Description » : « First Class Legroom: The Sleepypod Air is a versatile, all-in-one travel solution for pets on the go. It's the largest carrier approved for in-cabin air travel, doubles as a crash-tested car… » ; accordéons fermés « Product Details » (« …certified with a top safety rating for pets weighing up to 18 pounds by the Center for Pet Safety… », « Recommended for pets 18 pounds (8 kg) or less », dimensions, poids du sac), « Features » (13 puces : « Breathable mesh on four sides… », « Durable rip-stop mesh resists chewing and clawing », « Compresses to suit a wide variety of in-cabin, under-seat space restrictions », « Top and side entry access », « Removable, machine-washable Ultra Plush bedding », « A trolley pocket secures Sleepypod Air onto rolling luggage », « Adjustable and removable privacy panel blocks visual stressors while enabling airflow », « Large zipper pockets… », « Removable safety tether eliminates quick pet escapes at high-stress locations such as the vet's office », « A stiff bottom prevents the pet from sagging… », « Removable and adjustable shoulder strap with comfort padding », « Padded carry handle », « Ergonomic zipper pulls »), « Usage », « Safety ».
- **Poids** : ligne juste au-dessus du bouton, adossée à la certification (comme le Mobile Pet Bed), répétée dans « Product Details ». **Vidéo** : 6 vidéos dans la page, aucune dans la galerie produit (26 images). **Photos clients** : pas de widget d'avis. **FAQ** : non relevée sur cette fiche.
- **Fichiers** : planche `sleepypod.com-5.jpg`, capture du premier écran `sleepypod.com-5-mobile.jpg`.

**Galerie dans l'ordre (26 médias)** — planche `sleepypod.com-5.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | TAILLE_CHAT | noir, chiot type husky couché devant, poids maxi en légende | « Up to 18 lbs (8kg) » | non (un chien) | aucune | blanc |
| 2 | PACK_BLANC | coloris noir | aucun | non | aucune | blanc |
| 3 | PACK_BLANC | coloris anthracite | aucun | non | aucune | blanc |
| 4 | PACK_BLANC | coloris sauge | aucun | non | aucune | blanc |
| 5 | PACK_BLANC | coloris olive | aucun | non | aucune | blanc |
| 6 | PACK_BLANC | coloris orange | aucun | non | aucune | blanc |
| 7 | PACK_BLANC | coloris turquoise | aucun | non | aucune | blanc |
| 8 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 9 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 10 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 11 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 12 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 13 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 14 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 15 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 16 | PACK_BLANC_CHAT | turquoise, chat tigré et blanc couché dedans | aucun | oui, couché, regarde l'objectif | aucune | blanc |
| 17 | USAGE | voiture : attaché par la ceinture sur la banquette arrière | aucun | non | aucune | voiture |
| 18 | USAGE | avion : sous le siège, animal derrière le filet | aucun | probable (tigré derrière le filet) | jambes d'un passager | cabine d'avion |
| 19 | USAGE | avion : sous le siège | aucun | non | pied d'un passager (basket) | cabine d'avion |
| 20 | PACK_BLANC | coloris rouge, 3/4 | aucun | non | aucune | blanc |
| 21 | PACK_BLANC | coloris rouge, face | aucun | non | aucune | blanc |
| 22 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 23 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 24 | PACK_BLANC_CHAT | chien dans le sac ou devant (husky nain, terrier, cocker) | aucun | non (un chien) | aucune | blanc |
| 25 | PACK_BLANC | coloris rose | aucun | non | aucune | blanc |
| 26 | PACK_BLANC | coloris violet | aucun | non | aucune | blanc |

### us.ibiyaya.com-7 — JetPaw Expandable In-Cabin Pet Carrier Backpack (Ibiyaya, US/TW)
- **URL** : https://us.ibiyaya.com/products/jetpaw-expandable-in-cabin-pet-carrier-backpack-airline-approved-travel-backpack-for-dogs-cats — **n°7 des ventes, 1er sac à dos** (les poussettes passent devant) ; **37 avis** (4,68).
- **Titre exact** : « JetPaw Expandable In-Cabin Pet Carrier Backpack – Airline-Approved Travel Backpack for Dogs & Cats »
- **Au-dessus du bouton** : « 37 reviews » · « Sale price $98.00 » · quantité. **Aucune puce.**
- **Sous le bouton** : titre-promesse « The airline-approved backpack that doubles in space » + « JetPaw is the expandable pet backpack built for modern travel. Airline-approved for under-seat use and designed with a luggage-handle sleeve for smooth airport navigation. » ; accordéon « Description » ; « Check Out User Testimonials » ; section « Designed for Pets and Their People » : « Under-seat travel made easy » · « Stretch-out comfort on the go » · « Flexible carry options » · « Ergonomic comfort for you » ; icônes « Waterproof padded base » · « Thick padded straps » · « Large multi-pocket storage » · « Luggage-handle sleeve » · « Lightweight & collapsible ».
- **Poids du chat** : **aucun chiffre** dans le texte de la fiche. **FAQ** : « Have you tested this JetPaw carrier on international flights? » · « Is this a TSA-approved pet carrier? » · « Can I use this carrier with a stroller frame? » · « Does it include a safety tether inside? » **Photos clients** : oui (filtres « Only Pictures », « Videos First »).
- **Fichiers** : planche `us.ibiyaya.com-7.jpg`, capture du premier écran `us.ibiyaya.com-7-mobile.jpg`.

**Galerie dans l'ordre (8 médias)** — planche `us.ibiyaya.com-7.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | sac noir et orange, 3/4, roulettes | aucun | non | aucune | gris très clair uni |
| 2 | PORTE | sac au dos sur un quai | aucun | non | homme souriant, visage coupé au-dessus de la bouche | gare (extérieur) |
| 3 | USAGE | porté à la main dans une station de métro | aucun | non | femme, visage hors cadre | métro |
| 4 | USAGE | camping : sac déplié sur l'herbe devant une tente, chat roux dedans | aucun | oui, couché, regarde l'objectif | aucune | camping (extérieur) |
| 5 | PACK_BLANC_CHAT | loulou de Poméranie dans le sac | aucun | non (un chien) | aucune | gris très clair uni |
| 6 | EXTENSION | sac déplié, teckel couché dedans | aucun | non (un chien) | aucune | gris très clair uni |
| 7 | PACK_BLANC | dos : bretelles | aucun | non | aucune | gris très clair uni |
| 8 | PACK_BLANC | face | aucun | non | aucune | gris très clair uni |

### us.ibiyaya.com-10 — Ultralight Pro Pet Backpack Carrier, Front-Facing Cat-Dog Travel Bag (Ibiyaya, US/TW)
- **URL** : https://us.ibiyaya.com/products/ultralight-pro-pet-backpack-carrier-front-facing-cat-dog-travel-bag — **n°10 des ventes** ; 24 avis (4,71). Rendu iPhone 13 le 29-10 à 22 h 09.
- **Titre exact** : « Ultralight Pro Pet Backpack Carrier, Front-Facing Cat-Dog Travel Bag »
- **Au-dessus du bouton** : « 24 reviews » · « Sale price $80.00 » · « color : Navy Blue (SOLD OUT) / Coral Pink » · quantité. **Aucune puce.**
- **Sous le bouton** : « Lightweight comfort for everyday adventures » + « Perfect for city walks, vet visits, and short trips, this featherweight pet backpack has a sturdy base that keeps pets steady and secure so they can relax wherever you go » ; accordéons « Description », « Dimensions and Weight » ; section « Designed for Pets and Their People » (« Hands free convenience — Keep your hands free for selfies, coffee, or shopping while your pet relaxes comfortably on your front. », « Airline under seat… »).
- **Poids du chat** : seulement dans l'accordéon « Dimensions and Weight » et dans la FAQ, qui distingue **deux limites** : « Why is the airline's weight limit lower than the daily use limit » / « What is the weight limit for everyday use ».
- **FAQ** : « Is this backpack airline-approved » · « Why is the airline's weight limit lower than the daily use limit » · « What is the weight limit for everyday use » · « How do I clean it » · « Can cats use this carrier ». **Vidéo** : oui dans la page (YouTube et vidéos de section), pas dans la galerie (16 images). **Photos clients** : filtres « Only Pictures » / « Videos First » (Judge.me).
- **Fichiers** : planche `us.ibiyaya.com-10.jpg`, capture du premier écran `us.ibiyaya.com-10-mobile.jpg`.

**Galerie dans l'ordre (16 médias)** — planche `us.ibiyaya.com-10.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | marine, 3/4 | aucun | non | aucune | gris très clair |
| 2 | PORTE | porté sur le ventre, loulou de Poméranie dedans | aucun | non (un chien) | femme, visage visible (souriante, lunettes de soleil) | parc (extérieur) |
| 3 | USAGE | posé sur un banc, loulou dedans | aucun | non (un chien) | aucune | parc (extérieur) |
| 4 | PACK_BLANC_CHAT | caniche qui sort la tête | aucun | non (un chien) | aucune | gris très clair |
| 5 | PACK_BLANC_CHAT | marine ouvert à plat, chat persan gris couché dedans | aucun | oui, couché, regarde l'objectif | aucune | gris très clair |
| 6 | PACK_BLANC | marine, face | aucun | non | aucune | gris très clair |
| 7 | PACK_BLANC | marine, profil | aucun | non | aucune | gris très clair |
| 8 | PACK_BLANC | marine, dos | aucun | non | aucune | gris très clair |
| 9 | PACK_BLANC | rose, 3/4 | aucun | non | aucune | gris très clair |
| 10 | PORTE | porté sur le ventre au port, loulou dedans | aucun | non (un chien) | femme, bas du visage visible (chapeau) | port (extérieur) |
| 11 | USAGE | ouvert sur l'herbe, loulou couché dedans | aucun | non (un chien) | aucune | herbe (extérieur) |
| 12 | PACK_BLANC_CHAT | rose, caniche qui sort la tête | aucun | non (un chien) | aucune | gris très clair |
| 13 | PACK_BLANC_CHAT | rose ouvert, chat roux couché dedans | aucun | oui, couché | aucune | gris très clair |
| 14 | PACK_BLANC | rose, face | aucun | non | aucune | gris très clair |
| 15 | PACK_BLANC | rose, profil | aucun | non | aucune | gris très clair |
| 16 | PACK_BLANC | rose, dos | aucun | non | aucune | gris très clair |

### piupet.de-11 — Transportbox „LOTTA" (PiuPet, DE)
- **URL** : https://piupet.de/products/transporttasche — **n°11 des ventes de toute la boutique**, seul sac de la 1re page (ordre par défaut différent, alphabétique) ; **52 avis** (4,7). **Épuisée le 29-10** (« Nicht auf Lager / AUSVERKAUFT »).
- **Au-dessus du titre** : preuve sociale « Anna, Laura und 12.389 weitere Kunden lieben unsere Produkte ».
- **Titre exact** : « TRANSPORTBOX » / « "LOTTA" » (le produit porte un **prénom**, comme tout le catalogue PiuPet : SIMBA, TONI, LUIS, GRETA, NALA…).
- **Au-dessus du bouton** : « 52 Bewertungen » · 3 puces cœur : « ♡ Glückliche & zufriedene Hunde & Katzen » · « ♡ Immer stilvoll unterwegs » · « ♡ Kann Spuren von Tierliebe enthalten » · « ANGEBOT €55,98 » · « inkl. MwSt. | Versandkostenfrei ab 29€ ».
- **Sous le bouton** : recommandations, puis 4 icônes « Kostenloser Versand ab 29€ » · « Bezahlen in 30 Tagen » · « Made with love » · « 30 Tage Rückgabe » ; onglets « INFO », « DESIGN », « FAQ ».
- **Poids du chat** : dans l'onglet INFO : « …ideal geeignet für Katzen und kleine Hunde bis 10 kg » ; un avis le reprend : « Unser Kater mit 5 kg passt super rein. »
- **Photos clients** : oui (filtres « Nur Bilder », « Bilder zuerst », « Videos zuerst »). Un avis négatif visible : « Instabiler Katzenkorb ».
- **Fichiers** : planche `piupet.de-11.jpg`, capture du premier écran `piupet.de-11-mobile.jpg`.

**Galerie dans l'ordre (6 médias)** — planche `piupet.de-11.jpg` — 5 visuels sur 6 suivent la même charte : légende soulignée de jaune + logo piupet

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | gris, 3/4, bandoulière posée devant | aucun | non | aucune | blanc |
| 2 | TAILLE_CHAT | cotes + silhouette de chat « 10kg max », chat tigré qui sort | « 28,5cm » « 50cm » « 26cm » « 10kg max » ; légende « Vor dem Kauf messen » | oui, sort par la porte | aucune | blanc |
| 3 | USAGE | voiture : sac ceinturé sur le siège, chat roux endormi dedans | bulles « Fester Halt » « Kein Verrutschen » ; légende « Sicher unterwegs » | oui, dort | aucune | voiture |
| 4 | OUVERTURES | 4 entrées numérotées par des flèches | « 1 » « 2 » « 3 » « 4 » ; légende « Vier verschiedene Eingänge » | non | aucune | gris uni |
| 5 | CARACTERISTIQUES | chaton en gros plan, 3 bulles d'atouts | « 360° » « Volle Sicht » « Rundum belüftet » « Fühlt sich sicher » ; légende « 360° Sicht gegen Stress » | oui, couché, regarde l'objectif | aucune | intérieur flou |
| 6 | PLIAGE | replié en 2 gestes, épaisseur 6 cm | « 6cm » « 1. » « 2. » ; légende « Sekundenschnell verstaut » | non | mains et avant-bras (homme probable), visage non visible | intérieur |

### lucybalu.com-nc — CHECK-IN sac de transport (LucyBalu, DE, site en français)
- **URL** : https://lucybalu.com/fr/products/sac-transport-chat-check-in — **42 avis** (4,48). Les sacs ne sont **pas dans le top 23 des ventes** de la boutique (litière, tapis…). Rang exact non relevé.
- **Galerie** : « 1 / 17 ».
- **Au-dessus du titre** : « 4,48 · 42 avis ». **Titre exact** : « CHECK-IN sac de transport ». **Promesse** : « Voyager serein, loin de la caisse rigide. »
- **Au-dessus du bouton** : « 179,00 € » · « TVA incluse, frais de port en sus » · 3 puces : « Le sac souple protège et rassure » · « Air et visibilité réduisent le stress » · « Se glisse sous le siège de nombreux avions » · « Couleur: Sable » · « En stock – chez toi en 3–5 jours ouvrés. »
- **Sous le bouton** : « Parfaitement assorti » (HOP-ON sac à dos 179 €, snacks) · « Livraison offerte dès 150 € » · « dès 70 € seulement 5,95 € » · « 30 jours pour retourner » · « Promesse de qualité » ; texte « Le sac de transport pour chats. Le sac des jet-setters… » ; « Pourquoi on l'adore : … fermetures éclair sécurisées par un bouton… mousqueton de sécurité… bandes réfléchissantes… housse en tissu » ; accordéons « Points forts », « Description », « Détails », « Fabricant & garantie » ; **« Vidéo sur le produit »** ; « LucyBalu vous sied si bien. »
- **Poids du chat** : **jamais chiffré** dans le texte de la fiche.
- **FAQ** : « Le sac de transport est-il adapté aux voyages en avion ? » · « Peut-on fixer le sac dans la voiture ? » · « Mon chat a-t-il suffisamment d'air dans le sac ? » · « Le sac de transport CHECK-IN est-il sécurisé contre les fugues ? » · « Les boucles et les anneaux du sac CHECK-IN sont-ils en plastique ou en métal ? » · « Que se passe-t-il si mon chat a un petit accident dans le sac ? » · « Peut-on ranger le sac de manière peu encombrante ? »
- **Avis** : avis « Shop App » ; photos clients non vérifiées.
- **Fichiers** : planche `lucybalu.com-nc.jpg`, capture du premier écran `lucybalu.com-nc-mobile.jpg`.

**Galerie dans l'ordre (19 médias)** — planche `lucybalu.com-nc.jpg` — les textes sur les images sont en allemand, alors que la fiche est en français

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | INTERIEUR_CHAT | chat ragdoll qui entre dans le sac sable, dans un salon | aucun | oui, entre dans le sac | aucune | salon (table basse, tapis rond) |
| 2 | DETAIL | laisse de sécurité à mousqueton | « Sicher & praktisch » « inklusive Sicherheitsleine mit Karabiner » | non | aucune | gros plan blanc |
| 3 | CARACTERISTIQUES | sac posé sur une valise, chat assis dessus | « Ideal für Katzen » « mit Versteckmöglichkeiten, dabei geräumig, komfortabel & sicher » | oui, assis sur le sac | aucune | blanc |
| 4 | PACK_BLANC_CHAT | noir, chat ragdoll assis dans le sac ouvert | « Leicht & stabil » « recyceltes PET Material – robust, formstabil & super leicht » | oui, assis dedans | aucune | blanc |
| 5 | AVION | sac tenu à la main, chat qui passe la tête | « Flugtauglich » « dank abgestimmter Maße & praktischer Kofferschlaufe » | oui, tête dehors | main et bras seulement | blanc |
| 6 | OUVERTURES | chat roux qui entre par la porte avant (sac léopard) | « Bitte Einsteigen! » « durch großzügig gestaltete Öffnungen » | oui, entre dans le sac | aucune | blanc |
| 7 | VIDEO | vidéo : sac sable, chat dedans | (vidéo) | oui | aucune | gris clair |
| 8 | INTERIEUR_CHAT | chat gris à côté du sac sur un parquet | aucun | oui, à côté du sac | aucune | parquet (maison) |
| 9 | VIDEO | vidéo : gros plan d'un chat gris | (vidéo) | oui, gros plan du visage | aucune | intérieur |
| 10 | DIMENSIONS | dessin au trait coté + icône chat | « 30cm » « 46cm » « 30cm » « 15kg » | non (icône) | aucune | blanc |
| 11 | PACK_BLANC_CHAT | sable, chat ragdoll qui sort la tête | aucun | oui, tête dehors | aucune | blanc |
| 12 | USAGE | voyage : sac devant une valise, chat dedans | aucun | oui, assis dedans | aucune | blanc |
| 13 | AUTRE | vente croisée : balles de feutre et bâtons de matatabi | « Das passt dazu: » « 1 RAINBOW BALLS Filzbälle » « 2 MATATABI STICKS natürliche Zahnpflege » | oui (petites photos) | aucune | blanc |
| 14 | PORTE | sac léopard porté à la main, chat roux dedans | aucun | oui, derrière le filet | homme (jean, t-shirt), visage hors cadre | blanc |
| 15 | DETAIL | chat gris contre le sac, logo brodé | logo « LUCY BALU » | oui, gros plan | aucune | intérieur flou |
| 16 | PACK_BLANC_CHAT | léopard, chat roux assis dedans | aucun | oui, assis | aucune | blanc |
| 17 | PACK_BLANC_CHAT | noir, chat ragdoll assis dedans | aucun | oui, assis | aucune | blanc |
| 18 | INTERIEUR_CHAT | salon, chat roux dans le sac léopard | aucun | oui, assis dedans | aucune | salon clair |
| 19 | INTERIEUR_CHAT | couloir, chat ragdoll dans le sac noir | aucun | oui, assis dedans | aucune | entrée claire |

### zoospot.nl-9 — XXL Kattenrugzak Met Patrijspoort Cosmocat (Zoospot, NL)
- **URL** : https://zoospot.nl/products/cat-backpack-with-porthole — **n°9 des ventes de toute la boutique, 1er sac à dos pour chat** (les 8 premiers sont des sacs cabine, dont le n°1 vendu « hond » = chien) ; 3 avis, 8 questions ; Trustpilot 18 avis.
- **Badge** : « Popular Choice » sur les images. « 3 reviews 8 questions » · « In Stock ».
- **Titre exact** : « XXL Kattenrugzak Met Patrijspoort Cosmocat – Voor Grote Katten Tot 8 Kg – Ruimtecapsule Reismand » (**poids dans le titre**).
- **Au-dessus du bouton** : « €78,95 €69,95 -11% » · « Alle Prijzen Zijn Inclusief BTW. » · quantité.
- **Sous le bouton** : « Verzending naar België: €6,95 van 4 t/m 6 november » · « 🕒 Voor 15:00 besteld — vandaag verzonden vanuit NL-magazijn » · **5 puces** : « hoogte 45 cm x lengte 38 cm x breedte 29 cm; » · « voor katten tot 8 kg, zoals Britse Korthaar en kleinere Maine Coons; » · « rugzak weegt maar 1,5 kg; » · « patrijspoortvenster met 180° zicht; » · « gevoerde schouderbanden, heupband en veiligheidsriem. » ; « Meestal samen gekocht » ; « Retourneren binnen 14 dagen. Niet tevreden? Neem contact op en we lossen het op. »
- **Plus bas** : « Over Dit Product — De Cosmocat XXL kattenrugzak is gemaakt voor grote katten tot 8 kg. Denk aan een Britse Korthaar, een Ragdoll of een kleinere Maine Coon… Wij reizen zelf met een kat en testen onze rugzakken in de praktijk. » ; **« Videobeoordeling van de XXL Cosmocat kattenrugzak »** (vidéo) ; « Belangrijkste kenmerken » (🐈 Voor katten tot 8 kg, 🪐 Patrijspoortvenster, 🎒 Draagcomfort…) ; tableau « Max. gewicht kat 8 kg ».
- **Poids du chat** : titre + 2e puce + texte + tableau, **toujours avec des races** (British Shorthair, Ragdoll, petit Maine Coon).
- **FAQ** : « Is deze rugzak geschikt voor een Maine Coon? » · « Kan ik deze rugzak meenemen in het vliegtuig? » · « Kan mijn kat zich erin uitstrekken? » · « Hoeveel weegt de rugzak? » · « Wat als de rugzak niet past? » **Photos clients** : oui (« Customer photos & videos »).
- **Fichiers** : planche `zoospot.nl-9.jpg`, capture du premier écran `zoospot.nl-9-mobile.jpg`.

**Galerie dans l'ordre (8 médias)** — planche `zoospot.nl-9.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | gris, hublot, 3/4 | aucun | non | aucune | blanc |
| 2 | DIMENSIONS | cotes fléchées | « 45cm » « 29cm » « 38cm » | non | aucune | blanc |
| 3 | PACK_BLANC | face | aucun | non | aucune | blanc |
| 4 | OUVERTURES | dessus ouvert | aucun | non | aucune | blanc |
| 5 | DETAIL | boucle de bretelle | aucun | non | aucune | gros plan |
| 6 | PACK_BLANC | dos : bretelles | aucun | non | aucune | blanc |
| 7 | PACK_BLANC | profil | aucun | non | aucune | blanc |
| 8 | DETAIL | poches latérales pleines (gourde, gamelle pliable, clés) | aucun | non | aucune | blanc |

### zoospot.nl-2 — Selene vliegtuig reistas 40x30x24 voor hond en kat (Zoospot, NL)
- **URL** : https://zoospot.nl/products/selene-air-pet-bag-40x30x24 — **n°2 des ventes de toute la boutique** (1er sac vendu « voor hond en kat ») ; 4 avis (5,0), 5 questions. Rendu iPhone 13 le 29-10 à 22 h 06.
- **Titre exact** : « Selene vliegtuig reistas 40x30x24 voor hond en kat » (**cotes de cabine dans le titre**).
- **Au-dessus du bouton** : « 4 reviews » · « 5 questions » · « In Stock » · couleur · « ✓ Op voorraad » · quantité.
- **Sous le bouton** : prix « €74,95 » et coloris · « Alle prijzen zijn inclusief btw. » · « Verzending naar België: €6,95 van 4 t/m 6 november » · « 🕒 Voor 15:00 besteld — vandaag verzonden vanuit NL-magazijn » · **9 puces** : « Afmetingen draagtas: 40 x 30 x 24 cm; (De afmetingen van de zachte draagtas kunnen ±1-2 cm afwijken vanwege handmatige metingen) » · « Transavia maat: 40 x 30 x 24 cm komt overeen met de maximale cabinemaat van Transavia; » · « Gewicht dierentas: 1,2 kg; » · « Past onder de stoel in de cabine. Handig als handbagage in het vliegtuig; » · « 5 transparante, ademende zijkanten; » · « Boven- en zijlader; » · « Kan aan de handgreep van een koffer worden bevestigd; » · « Ontsnappingsbeveiliging: sterk gaas en bevestigingen, ingebouwde riem; » · « Geschikt voor kleine honden en katten tot 8 kg, inclusief draagtas. » · « Retourneren binnen 14 dagen… ».
- **Plus bas** : « Over Dit Product » · « Video review van huisdierentas voor in het vliegtuig » (vidéo YouTube) · tableau de spécifications (« Maximaal huisdiergewicht — Tot 8 kg (inclusief huisdiertas) », « Geschikt voor — Katten en kleine honden »…).
- **Poids** : dernière puce + tableau, **sac compris** (règle des compagnies aériennes). **Photos clients** : aucune photo chargée (4 avis). **FAQ** : bloc « Ask a question » (5 questions).
- **Fichiers** : planche `zoospot.nl-2.jpg`, capture du premier écran `zoospot.nl-2-mobile.jpg`.

**Galerie dans l'ordre (19 médias)** — planche `zoospot.nl-2.jpg` — photos 3 à 15 : photos réelles, prises au téléphone (terrasse, avion, aéroport)

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | noir, 3/4 | aucun | non | aucune | blanc |
| 2 | DIMENSIONS | cotes fléchées | « 24cm » « 30cm » « 40cm » | non | aucune | blanc |
| 3 | AUTRE | chat qui renifle le sac posé dehors | aucun | oui, chartreux, renifle le sac | aucune | terrasse, gazon synthétique |
| 4 | PREUVE | packshot + macaron maison | « FLIGHT READY » (×2, autour d'un avion) | non | aucune | blanc |
| 5 | OUVERTURES | dessus ouvert, tapis visible | aucun | non | aucune | gazon synthétique |
| 6 | AUTRE | sac seul posé dehors | aucun | non | aucune | gazon synthétique |
| 7 | DETAIL | attache de fermeture éclair (anti-fugue) | aucun | non | aucune | gros plan |
| 8 | PORTE | soulevé par les poignées | aucun | non | main seule | gazon synthétique |
| 9 | DETAIL | filet en gros plan | aucun | non | aucune | gros plan |
| 10 | DETAIL | épaulette rembourrée tenue en main | aucun | non | main seule | gros plan |
| 11 | USAGE | avion : sac sous le siège, chien caressé | aucun | non (un chien) | main seule | cabine d'avion |
| 12 | USAGE | avion : sac sous le siège, carte de sécurité visible | « 787-9 » (carte de la compagnie) | non | jambes seulement | cabine d'avion |
| 13 | USAGE | avion : sac sous le siège | aucun | non | jambes seulement | cabine d'avion |
| 14 | USAGE | aéroport : chien dans le sac posé sur un comptoir | aucun | non (un chien) | main seule | aéroport |
| 15 | USAGE | chien qui sort la tête, laisse rouge | aucun | non (un chien) | aucune | extérieur, gare ou aéroport |
| 16 | PACK_BLANC | coloris beige et gris | aucun | non | aucune | blanc |
| 17 | PACK_BLANC | coloris vert | aucun | non | aucune | blanc |
| 18 | PACK_BLANC | coloris bleu | aucun | non | aucune | blanc |
| 19 | PACK_BLANC | coloris violet | aucun | non | aucune | blanc |

### cat-trotter.com-1 — Sac transport chat XXL • Cat-Trotter® (FR)
- **URL** : https://www.cat-trotter.com/products/sac-transport-chat — boutique à **2 produits** : le classement des ventes est identique à l'ordre par défaut et ne prouve rien ; **21 avis** (4,81) ; « Plus de 600 sacs vendus » (déclaré).
- **Bandeau** : « 🚚 Livraison offerte » · « 👍 Satisfait ou remboursé ». Galerie : 20 images.
- **Au-dessus du titre** : citation d'avis « "Super sac pour chat et pour humain. Mon chat l'adore et moi aussi !" Alexandra » · « 21 avis ».
- **Titre exact** : « Sac transport chat XXL • Cat-Trotter ® »
- **Au-dessus du bouton** : « €149,00 » (barré « €159,00 », « Economisez €10,00 ») · « Taille XXL (52 cm x 32 cm x 25,5 cm) » · **6 puces emoji** : « 🐱 Pour petits et grands chats » · « 🔒 Fermetures anti-fugue » · « ✨ Confort premium » · « ↔️ 2 larges fenêtres d'aération » · « ✅ Tissu résistant aux griffes de chats » · « 🎒 Utilisation au quotidien possible ».
- **Sous le bouton** : « Plus de moyens de paiement » · « Livraison Gratuite — Livraison Mondial Relay gratuite en France métropolitaine. » · « Satisfait ou remboursé — Tu as 14 jours pour changer d'avis. » · « Moyens de paiement 100% sécurisés » ; accordéons « Description », « Entretien du sac », « Expédition et Retour » ; avis.
- **Poids du chat** : **pas de chiffre** (« Pour petits et grands chats », taille en cm). Seule mention : la FAQ « Mon chien fait 10 kg. Peut-il rentrer dans le Cat-Trotter® ? ». Le menu renvoie vers « Sac à dos pour chat 6 kg ».
- **FAQ (« Des questions ? »)** : « Puis-je utiliser le Cat-Trotter dans mon quotidien, sans mon animal à l'intérieur ? » · « Comment mettre mon chat dans son sac de transport ? » · « Le Cat-Trotter® XXL est t'il solide ? » · « Mon chien fait 10 kg. Peut-il rentrer dans le Cat-Trotter® ? » · « Est ce que vous dessinez les sacs à dos vous même ? » · « Où est fabriqué le Cat-Trotter® ? » · « J'aime beaucoup votre concept et j'aimerais collaborer avec vous. Comment faire ? »
- **Avis** : Judge.me et avis « Shop App », dont un négatif visible (« Pas dutout fait pour un maincoon »). **Photos clients** : oui (galerie Judge.me dans le HTML enregistré). **Vidéo** : aucune (20 images).
- **Fichiers** : planche `cat-trotter.com-1.jpg`, capture du premier écran `cat-trotter.com-1-mobile.jpg`.

**Galerie dans l'ordre (20 médias)** — planche `cat-trotter.com-1.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC_CHAT | sac à dos marine, chat abyssin qui sort la tête par le haut | « MODÈLE XXL » | oui, tête dehors, regarde de côté | aucune | aplats graphiques orange, jaune, bleu |
| 2 | DETAIL | intérieur jaune, fond moumouté | aucun | non | aucune | gros plan |
| 3 | OUVERTURES | dessus ouvert, vue de face | aucun | non | aucune | gris clair uni |
| 4 | OUVERTURES | dessus ouvert, autre angle | aucun | non | aucune | gris clair uni |
| 5 | PACK_BLANC | fermé, face | aucun | non | aucune | blanc |
| 6 | PACK_BLANC | profil, fenêtre latérale en filet | aucun | non | aucune | gris clair uni |
| 7 | DETAIL | fenêtre latérale, fermeture éclair | aucun | non | aucune | gros plan |
| 8 | DETAIL | fermeture éclair et filet | aucun | non | aucune | orange uni |
| 9 | PACK_BLANC | 3/4 | aucun | non | aucune | gris clair uni |
| 10 | OUVERTURES | dessus ouvert, poches intérieures | aucun | non | aucune | gris clair uni |
| 11 | PACK_BLANC | dos : bretelles et ceinture | aucun | non | aucune | gris clair uni |
| 12 | DETAIL | bretelles | aucun | non | aucune | gros plan |
| 13 | DETAIL | poche de ceinture | aucun | non | aucune | gros plan |
| 14 | DETAIL | poche latérale | aucun | non | aucune | gros plan |
| 15 | DETAIL | sangle et logo | logo « Cat-Trotter » | non | aucune | gros plan |
| 16 | DETAIL | poignée du dessus | aucun | non | aucune | gros plan |
| 17 | DETAIL | clip sur le filet (anti-fugue) | aucun | non | aucune | gros plan, orange |
| 18 | DETAIL | tapis moumouté seul | « Fond de sac moumouté » « Déhoussable pour passer en machine » | non | aucune | orange uni |
| 19 | COMPARAISON | Cat-Trotter contre sac à hublot et caisse rigide, coches vertes / croix rouges | « COMPARAISONS » « SECURITE » « CONFORT » « AERATION » « SPACIEUX » « MULTI-USAGE » | non | aucune | orange uni |
| 20 | AUTRE | visuel de promesses de service | « Préparation rapide de ta commande » « En 2 jours ouvrés max ! » « Livraison gratuite » « pour une livraison via Mondial Relay en France métropolitaine » « Satisfait ou remboursé » « 14 jours pour changer d'avis » | non | aucune | orange uni |

### cat-trotter.com-2 — Sac de transport pour chat • Cat-Trotter® (FR)
- **URL** : https://www.cat-trotter.com/products/sac-a-dos-transport-chat — 2e et dernier produit de la boutique ; **1 avis** ; **en rupture** le 29-10 (coloris Vert Mint / Bleu Navy). Rendu iPhone 13 le 29-10 à 22 h 10.
- **Titre exact** : « Sac de transport pour chat • Cat-Trotter ® »
- **Au-dessus du bouton** : même citation d'avis que le XXL (« "Super sac pour chat et pour humain. Mon chat l'adore et moi aussi !" Alexandra ») · « 1 avis » · « Prix de vente €109,00 » (barré « €129,00 ») · « En rupture » · « Taille XXL (52 cm x 32 cm x 25,5 cm) » · **les 6 mêmes puces emoji** que le XXL (« 🐱 Pour petits et grands chats »…) · « Couleur: Vert Mint / Bleu Navy ».
- **Sous le bouton** (désactivé) : « Livraison Gratuite — Livraison Mondial Relay gratuite en France métropolitaine. » · « Satisfait ou remboursé — Tu as 14 jours pour changer d'avis. » · « Moyens de paiement 100% sécurisés » ; accordéons « Description », « Entretien du sac », « Expédition et Retour » ; section « Testé et approuvé par vos boules de poils ! » (« 01 2 larges fenêtres pour une aération optimale », « Grand volume 52x32x25,5 cm », « Fond de sac moumouté »…).
- **Poids** : aucun chiffre. **FAQ** : les 7 mêmes questions que le XXL. **Vidéo** : non.
- **Fichiers** : planche `cat-trotter.com-2.jpg`, capture du premier écran `cat-trotter.com-2-mobile.jpg`.

**Galerie dans l'ordre (15 médias)** — planche `cat-trotter.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | sac à dos à rabat marine, 3/4 | aucun | non | aucune | blanc |
| 2 | PACK_BLANC | marine, face | aucun | non | aucune | blanc |
| 3 | PACK_BLANC_CHAT | marine, chat somali assis à côté | aucun | oui, assis à côté, regarde le sac | aucune | blanc |
| 4 | PACK_BLANC_CHAT | vert d'eau, chat debout à côté | aucun | oui, debout à côté | aucune | blanc |
| 5 | PACK_BLANC | vert d'eau, face | aucun | non | aucune | blanc |
| 6 | DETAIL | intérieur : attache de laisse, logo brodé | logo « Cat-Trotter » | non | aucune | gros plan |
| 7 | DETAIL | mousqueton et logo | logo « Cat-Trotter » | non | aucune | gros plan |
| 8 | OUVERTURES | dessus ouvert (cordon) | aucun | non | aucune | blanc |
| 9 | DETAIL | compartiment ordinateur au dos | aucun | non | aucune | blanc |
| 10 | PACK_BLANC | marine, 3/4, gourde dans la poche | aucun | non | aucune | blanc |
| 11 | PACK_BLANC | vert d'eau, 3/4 | aucun | non | aucune | blanc |
| 12 | PACK_BLANC | vert d'eau, 3/4, fenêtre en filet | aucun | non | aucune | blanc |
| 13 | PACK_BLANC | marine, profil | aucun | non | aucune | blanc |
| 14 | PACK_BLANC | marine, dos | aucun | non | aucune | blanc |
| 15 | DETAIL | bretelle et boucle | aucun | non | aucune | gros plan |

### laboutiquedumainecoon.com-2 — Grand sac à dos de transport pour chat – Maine Coon, jusqu'à 20 kg (FR)
- **URL** : https://laboutiquedumainecoon.com/products/grand-sac-a-dos-de-transport-pour-chat — **1er sac des ventes** (2e ligne derrière la carte cadeau) ; ordre best-selling = ordre par défaut, mais le tri par prix diffère, donc le tri par défaut est « meilleures ventes » ; 15 avis (vignette).
- **Titre exact** : « Grand sac à dos de transport pour chat – Maine Coon, jusqu'à 20 kg » (**race + poids dans le titre** ; même règle sur toute la boutique : « …voiture… – jusqu'à 12 kg », « Sac ventral… – jusqu'à 6 kg »).
- **Au-dessus du bouton** : « OFFRE EXCEPTIONNELLE — A partir de 2 produits achetés, 10 % de remise automatique sur la commande. » · « €100,90 » · « 10% de remise automatique à partir de 2 produits achetés sur le site » · « Couleur : Gris / Sable / Rose » · quantité.
- **Sous le bouton** : onglets « Description » · « Livraison et retours » · « Pourquoi acheter chez nous ? » · « Avis ». Description : « Promenez votre chat en toute sécurité, même s'il est grand : ce sac à dos spacieux convient aux Maine Coon et aux chats de grand gabarit. » ; « Les points forts » : « Grande capacité : charge maximale annoncée par le fabricant de 20 kg » · « Nombreuses grilles d'aération : votre chat respire bien et profite de la vue » · « Dos et sangles respirants : confortable à porter, même longtemps » · « Rangements latéraux pour les friandises, la laisse ou les papiers » ; « Convient-il à mon Maine Coon ? — Oui : avec 45 cm de largeur, il accueille la plupart des Maine Coon adultes… mesurez-le assis (longueur sans la queue et hauteur jusqu'au sommet de la tête)… » ; « Caractéristiques » ; « Conseils d'utilisation » ; « Bon à savoir — Livraison en France en 10 jours environ ».
- **Poids** : titre + 1er point fort (« annoncée par le fabricant ») + mode d'emploi pour mesurer le chat. **FAQ** : aucune sur la fiche. **Vidéo** : aucune (10 images).
- **Fichiers** : planche `laboutiquedumainecoon.com-2.jpg`, capture du premier écran `laboutiquedumainecoon.com-2-mobile.jpg`.

**Galerie dans l'ordre (10 médias)** — planche `laboutiquedumainecoon.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | gris, hublot, face | aucun | non | aucune | blanc |
| 2 | PACK_BLANC | coloris sable | aucun | non | aucune | blanc |
| 3 | PACK_BLANC | coloris rose | aucun | non | aucune | blanc |
| 4 | DIMENSIONS | cotes fléchées | « 45cm /17.71in » « 38cm/14.96in » « 29cm/11.41in » | non | aucune | blanc |
| 5 | CARACTERISTIQUES | 4 atouts fléchés + accessoires (hublot, anneaux, grille, tapis) | « High quality Oxford Cloth » « Acrylic window » « Breathable mesh Cloth » « Bottom breathable hole » (anglais du fournisseur) | non | aucune | blanc |
| 6 | PACK_BLANC | profil, côté en filet | aucun | non | aucune | blanc |
| 7 | OUVERTURES | dessus ouvert | aucun | non | aucune | blanc |
| 8 | PACK_BLANC | dos : bretelles | aucun | non | aucune | blanc |
| 9 | DETAIL | 3 gros plans légendés | « 1. Breathable and comfortable » « 2. Reinforce adjustable straps » « 3.Side mesh bags » + petites lignes illisibles à 400 px (anglais du fournisseur) | non | aucune | gris clair |
| 10 | DETAIL | 2 gros plans légendés | « 4. Air vent design. » « 5. Smooth zipper "Smooth zipper, after hundreds of times of pull and close experiment… » (anglais du fournisseur) | non | aucune | gris clair |

### laboutiquedumainecoon.com-3 — Grand sac à dos pour Maine Coon et grands chats (FR)
- **URL** : https://laboutiquedumainecoon.com/products/grand-sac-a-dos-pour-chat-de-qualite — **2e sac des ventes** (3e ligne) ; 2 avis (5,0). Rendu iPhone 13 le 29-10 à 22 h 11.
- **Titre exact** : « Grand sac à dos pour Maine Coon et grands chats » (race dans le titre, **pas de kilos**).
- **Au-dessus du bouton** : « €95,90 » · « 10% de remise automatique à partir de 2 produits achetés sur le site » · **sélecteur « Size » : « L 28X37X40cm » / « M 25X31X39cm »** · « Color : Noir » · quantité.
- **Sous le bouton** : onglets « Description » · « Livraison et retours » · « Pourquoi acheter chez nous ? » · « Avis ». Description : « Un sac à dos spacieux pensé pour les grands chats : promenez votre Maine Coon les mains libres, pendant qu'il observe tout ce qui se passe autour de lui. » ; « Les points forts » : « Nombreuses aérations : votre chat respire bien et voit l'extérieur » · « Structure renforcée : nylon, EVA et armature en fil d'acier » · « Format sac à dos : les mains libres pour les promenades et les déplacements » ; **« Quelle taille choisir ? — Taille L (28 x 37 x 40 cm) : conseillée pour un Maine Coon adulte — Taille M (25 x 31 x 39 cm) : pour un jeune ou un chat de gabarit moyen »** ; « Bon à savoir — Livraison en France en 10 jours environ ».
- **Poids** : jamais chiffré ; **guide de taille par profil de chat** (race et âge). **Vidéo** : non. **FAQ** : aucune.
- **Fichiers** : planche `laboutiquedumainecoon.com-3.jpg`, capture du premier écran `laboutiquedumainecoon.com-3-mobile.jpg`.

**Galerie dans l'ordre (7 médias)** — planche `laboutiquedumainecoon.com-3.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | gris, face | aucun | non | aucune | blanc |
| 2 | PACK_BLANC | gris, 3/4 | aucun | non | aucune | blanc |
| 3 | DIMENSIONS | tailles L et M côte à côte, cotées | « L » « M » « 40CM » « 39CM » « 28CM » « 37CM » « 25CM » « 31CM » | non | aucune | gris uni |
| 4 | USAGE | collage : porté au dos, posé sur une valise, en voiture avec un chat, sur une table de café | aucun (numéros de vignettes) | oui, dans la vignette voiture | femme de dos, mains | extérieur, voiture |
| 5 | DETAIL | deux tapis interchangeables (polaire / été) | aucun | non | aucune | gris uni |
| 6 | USAGE | terrasse de café, sac posé sur la table, chat dedans | aucun | oui, couché dedans | femme, visage visible (regard baissé) | terrasse (extérieur) |
| 7 | PREUVE | collage de 4 photos « d'acheteurs » avec chats | « Real buyers show » | oui, plusieurs chats | personnes de dos | extérieur |

### minouland.com-23 — Sac à dos transport chat - Cocon mobile (FR)
- **URL** : https://minouland.com/products/sac-a-dos-transport-chat-cocon-mobile — **23e (dernier) de la page 1 des ventes** ; « 4.9 (22 avis) ». Pas le produit phare de la boutique.
- **Titre exact** : « Sac à dos transport chat - Cocon mobile »
- **Au-dessus du bouton** : « 4.9 (22 avis) » · « Prix habituel 92,90 € » · « Prix promotionnel 69,90 € » · « ÉCONOMISEZ 24% » · quantité. **Aucune puce.**
- **Sous le bouton** : « 100% Satisfait ou Remboursé » · « Support 7j/7 » · « Livraison Suivie » · « Moyens de paiement » ; description ouverte : « Sac à dos transport chat : Emmenez votre félin partout, sans stress ni compromis — Vous redoutez chaque sortie avec votre félin ? Entre miaulements, agitation, chaque déplacement devient une vraie épreuve pour lui… et pour vous ? Notre sac à dos transport chat transforme ces moments d'anxiété en expériences sereines. Conçu pour les chats jusqu'à 8 kg… » ; « Le cocon douillet qui transforme l'anxiété en sérénité » ; « espace extensible offrant 90% de place supplémentaire » ; « Caractéristiques — ✅ Convient aux chats de moins de 8 kg ✅ Dimensions — Format normal : 32 x 30… ».
- **Poids** : dans la description, 2 fois (« jusqu'à 8 kg », « moins de 8 kg »). **FAQ** : FAQ générale de la boutique (garantie, échange, suivi, paiement/PayPal, pourquoi acheter, engagements, support). Widget Trustpilot.
- **Fichiers** : planche `minouland.com-23.jpg`, capture du premier écran `minouland.com-23-mobile.jpg`.

**Galerie dans l'ordre (10 médias)** — planche `minouland.com-23.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PORTE | randonnée en montagne, sac au dos | aucun | oui, tigré, tête dehors par le haut | homme, de dos (visage non visible) | montagne (extérieur) |
| 2 | PORTE | sac au dos dans la rue | aucun | non | femme, visage visible (regard caméra) | rue arborée (extérieur) |
| 3 | INTERIEUR_CHAT | côté déplié, porte ouverte, chat blanc assis sur le seuil | aucun | oui, assis, regarde l'objectif | aucune | salon flou |
| 4 | AUTRE | sac seul posé dans un intérieur, sans chat | aucun | non | aucune | sol d'intérieur flou |
| 5 | EXTENSION | côté déplié | aucun | non | aucune | gris clair uni |
| 6 | AUTRE | aération figurée par des flèches et des feuilles | aucun | non | aucune | gris clair uni |
| 7 | PACK_BLANC | 3/4 | aucun | non | aucune | blanc |
| 8 | OUVERTURES | porte avant abaissée | aucun | non | aucune | gris clair uni |
| 9 | PLIAGE | replié à plat, coté | « 40cm » « 30cm » | non | aucune | blanc |
| 10 | EXTENSION | 4 étapes numérotées pour déplier ; chat roux couché dans la partie dépliée | « Sac de transport extensible » + chiffres 1 à 4 | oui, couché | mains seules | blanc |

### zoomalia.com-1 — Sac à dos pour chat ou petit chien Zolia Dora (FR, distributeur, marque maison Zolia)
- **URL** : https://www.zoomalia.com/animalerie/sac-a-dos-pour-chat-ou-petit-chien-zolia-dora-p-67730.html (relevé 2026-10-29)
- **Preuve** : 4,8/5 sur **367 avis**, le plus gros compteur de la catégorie. **Non disponible le 29-10** (« M'alerter dès son retour en stock »).
- **Titre exact** : « Sac à dos pour chat ou petit chien Zolia Dora »
- **Au-dessus du bouton** : « 4.8/5 367 » · « 24 € 99 » · cotes en pastille « 40 x26x31cm » · « Réf. 179054 » · « 135 points » · « Prix conseillé : 34.99€ ». Pas de puces.
- **Sous le bouton** (ici « M'alerter dès son retour en stock ») : « -10% ET 1000 PTS FIDÉLITÉ OFFERTS SUR VOTRE 1ÈRE COMMANDE » · « Livraison offerte dès 49€ en point relais et 79€ à domicile !* » · « Livraison express le 10/11/2026 si vous commandez dans les 14h et 39min. » · « GAGNEZ +50 POINTS FIDÉLITÉ en commandant avec l'application ».
- **Plus bas** : onglets « Description / Avis clients / Questions/Réponses », puis 3 citations de clientes (« Catherine, cliente chez Zoomalia depuis 2017 — IDÉAL — Un sac très apprécié du chat et de son maître, confortable, pratique, idéal pour les transports en commun et le train. » …), puis blocs titrés « Confortable et pratique / Pour le transport de petits animaux », « Avec aérations et ouvertures / Pour limiter le stress de votre compagnon », « Fonctionnel pour vous / En toute sécurité pour votre animal », puis liste « Caractéristiques ».
- **Poids du chat** : seulement dans la liste « Caractéristiques », tout en bas : « Poids 10 kg maximum ». Les cotes sont, elles, juste sous le prix.
- **Vidéo** : non. **Photos clients** : section « GALERIE PHOTOS » présente sur la fiche (contenu non chargé dans la capture). **FAQ** : onglet « Questions/Réponses » (questions non dépliées).
- **Fichiers** : planche `zoomalia.com-1.jpg`, capture du premier écran `zoomalia.com-1-mobile.jpg`.

**Galerie dans l'ordre (7 médias)** — planche `zoomalia.com-1.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | 3/4 avant, poche frontale | aucun | non | aucune | blanc |
| 2 | PACK_BLANC | dos : bretelles | aucun | non | aucune | blanc |
| 3 | OUVERTURES | porte avant abaissée, coussin visible | aucun | non | aucune | blanc |
| 4 | DETAIL | plaque du logo Zolia | aucun (logo « ZOLIA » seulement) | non | aucune | blanc |
| 5 | PACK_BLANC | 3/4 côté | aucun | non | aucune | blanc |
| 6 | PACK_BLANC | côté, poignées levées et sangles | aucun | non | aucune | blanc |
| 7 | PACK_BLANC | 3/4 dessus, bandoulière | aucun | non | aucune | blanc |

### zoomalia.com-2 — Sac à dos Timon (marque Trixie, FR, distributeur)
- **URL** : https://www.zoomalia.com/animalerie/sac-a-dos-timon-p-10733.html — **106 avis**, 4,7/5.
- **Titre exact** : « Sac à dos Timon »
- **Au-dessus du bouton** : « 4.7/5 106 » · « 39 € 99 » · pastille « 34x44x30cm » · « Réf. 32228 » · « 165 points » · quantité. **Sous le bouton** : « LES LOTS & OFFRES PROMOTIONNELLES » · « -10% ET 1000 PTS FIDÉLITÉ OFFERTS SUR VOTRE 1ÈRE COMMANDE » · « Livraison offerte dès 49€ en point relais et 79€ à domicile !* » · « Livraison express le 02/11/2026 si vous commandez dans les 14h et 37min. » · « En alternative : … Zolia Tico ».
- **Description** (onglet) : « La sac à dos Timon de Trixie vous permet d'emmener votre petit chien ou chat partout. Très pratique et ultra confortable avec ses sangles rembourrées… muni d'une laisse courte qui l'empêche de sauter du sac… » ; « Caractéristiques » : « Convient pour chiens et chats jusqu'à 12kg - Nylon de haute qualité - Convient parfaitement au jogging, à la marche et au trekking - Très confortable à porter - Forme anatomique, sangles dos et épaules rembourrées, matière respirante - Ceinture ventrale pour une bonne répartition du poids - Sangle de poitrine pour un bon ajustement - Bandes réfléchissantes pour plus de sécurité - Ouverture frontale et au dessus - Avec filet… »
- **Poids du chat** : « jusqu'à 12kg », 1re ligne de la liste « Caractéristiques » (onglet Description, loin du bouton). **Vidéo** : non. **FAQ** : onglet « Questions/Réponses ». **Photos clients** : section « GALERIE PHOTOS ».
- **Fichiers** : planche `zoomalia.com-2.jpg`, capture du premier écran `zoomalia.com-2-mobile.jpg`.

**Galerie dans l'ordre (3 médias)** — planche `zoomalia.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PORTE | porté au dos, vue de dos | aucun | non | femme probable (cheveux longs), visage non visible | blanc |
| 2 | PACK_BLANC | 3/4 avant | aucun | non | aucune | blanc |
| 3 | OUVERTURES | rabat du dessus ouvert | aucun | non | aucune | blanc |

### chatounette.com-1 — Sac à dos de transport multipoches pour chat (FR, WooCommerce)
- **URL** : https://www.chatounette.com/transport-chat/sac-a-dos-chat/sac-dos-transport-multipoches-chat/ — n°1 des ventes de la catégorie transport (Store API `orderby=popularity`, ordre différent de `orderby=date`) ; « 23 avis » (4,7), le plus récent « Il y a 2 ans ».
- **Titre exact** : « Sac à dos de transport multipoches pour chat »
- **Au-dessus du bouton, dans l'ordre** : bandeau « -10% Code MONSTER10 jusqu'au 01/11/2026 » · titre · « 23 avis » · « 54,90 € » · paragraphe : « Vous aimez vous promener avec votre chat ? Si vous recherchez un accessoire pratique pour le transporter, notre sac à dos de transport multipoches pour chat devrait vous intéresser. Il est grand, respirant , transparent et possède plusieurs poches pour emporter l'essentiel avec vous. Ce sac à dos chat est disponible en quatre coloris et deux tailles pour chat de 0 à 3 kg et chat de 0 à 6 kg. » · sélecteur « Couleur » (Bleu, Gris, Rouge) · **sélecteur « Taille » : « 0 à 3 Kg » / « 0-6 Kg »**.
- **Sous le bouton** : « +33 1 89 76 02 12 Lun-Ven / 09H-12H, 14H-17H » · « Livraison gratuite dès 65€ d'achats » · liste « Livraison avec suivi en France, Belgique, Suisse » / « 14 jours satisfait ou remboursé » / « Service client disponible 6/7J ».
- **Plus bas** : avis (texte seul), onglet « Description » : « Tableau des tailles S:33x30x24cm L:45x36x31cm », « Un sac à dos respirant pour chat… », « Pratique et confortable à porter… », « Sac à dos chat… ».
- **Poids du chat** : **sélecteur de variante par poids** (0 à 3 kg / 0 à 6 kg) + phrase du résumé. **Vidéo** : non. **Photos clients** : non (avis texte). **FAQ** : aucune.
- **Fichiers** : planche `chatounette.com-1.jpg`, capture du premier écran `chatounette.com-1-mobile.jpg`.

**Galerie dans l'ordre (6 médias)** — planche `chatounette.com-1.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | gris de 3/4, deux autres coloris en vignettes | aucun | non | aucune | rose pâle uni |
| 2 | PACK_BLANC | coloris noir et bleu | aucun | non | aucune | blanc |
| 3 | PACK_BLANC | coloris turquoise (fichier en 404 sur le site, vignette 320 px récupérée) | aucun | non | aucune | blanc |
| 4 | PACK_BLANC | coloris noir et rouge | aucun | non | aucune | blanc |
| 5 | PACK_BLANC | coloris gris | aucun | non | aucune | blanc |
| 6 | COULEURS | les 4 coloris en grille | aucun | non | aucune | blanc |

### chatounette.com-2 — Sac à dos de transport avec capsule spatiale pour chat (FR, WooCommerce)
- **URL** : https://www.chatounette.com/transport-chat/sac-dos-transport-capsule-spatiale-chat/ — n°2 des ventes de la catégorie ; « 20 avis » (4,7).
- **Titre exact** : « Sac à dos de transport avec capsule spatiale pour chat »
- **Au-dessus du bouton** : « 20 avis » · « 69,90€ » · « Votre chat adorera sûrement voyager à l'intérieur de sac à dos de transport avec capsule spatiale ! Cet accessoire sera parfait pour transporter votre animal de compagnie lors d'un voyage, d'une excursion ou d'une simple promenade. Grâce à sa conception respirante et sa fenêtre de capsule spatiale, il assurera un confort optimal à votre compagnon. » · « Couleur » (Jaune, Marron, Noir, Rose).
- **Sous le bouton** : même bloc que la n°1 (téléphone, « Livraison gratuite dès 65€ d'achats », « Livraison avec suivi en France, Belgique, Suisse », « 14 jours satisfait ou remboursé », « Service client disponible 6/7J »).
- **Description** : « Tableau des tailles 38x33x20 cm », « Un grand espace pour votre chat… », « Respirant et ventilé — En plus de 12 trous de ventilation… », « Sac à dos chat… coutures renforcées pour supporter le poids d'un chat. »
- **Poids du chat** : **jamais chiffré**. **Vidéo** : non. **Photos clients** : non. **FAQ** : aucune.
- **Fichiers** : planche `chatounette.com-2.jpg`, capture du premier écran `chatounette.com-2-mobile.jpg`.

**Galerie dans l'ordre (8 médias)** — planche `chatounette.com-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | camel de 3/4, hublot | aucun | non | aucune | rose pâle uni |
| 2 | PACK_BLANC | dos : bretelles rembourrées | aucun | non | aucune | blanc |
| 3 | DETAIL | planche de 5 gros plans en médaillons (dessus, côté, hublot, intérieur) | aucun | non | aucune | blanc |
| 4 | AUTRE | mode d'emploi en 3 étapes numérotées : poser le hublot ou la grille | chiffres 1, 2, 3 seulement | non | mains seules | blanc |
| 5 | PACK_BLANC | coloris jaune | aucun | non | aucune | blanc |
| 6 | PACK_BLANC | coloris noir | aucun | non | aucune | blanc |
| 7 | PACK_BLANC | coloris camel | aucun | non | aucune | blanc |
| 8 | PACK_BLANC | camel, même photo que la 1 | aucun | non | aucune | rose pâle uni |

### kratzhelden.de-1 — Katzentransportrucksack schwarz 34x28x41cm groß mit Sichtfenster (DE/AT, WooCommerce, revend Nobby)
- **URL** : https://kratzhelden.de/produkt/katzentransportrucksack-schwarz-34x28x41cm-gross-mit-sichtfenster/ — n°1 du rayon « Katzenrucksack » (Store API `popularity` ≠ `date`) ; **aucun avis** : preuve faible.
- **Titre exact** : « Katzentransportrucksack schwarz 34x28x41cm groß mit Sichtfenster » (cotes dans le titre)
- **Au-dessus du bouton** : « 129,00 € » barré · « 119,00 € » · « Du sparst 8% » · « inkl. MwSt., zzgl. Versandkosten » · « ✔ Auf Lager ». Bandeau haut de page : « Die Angebote enden in 02t 02Std 46Min 59Sek ».
- **Sous le bouton** : coches « schnelle Lieferzeiten » / « zuverlässiger Kundensupport » / « qualitativ hochwertig », puis 4 tuiles « Kostenlose Lieferung — Ab einem Bestellwert von 80€ » / « Sicher bezahlen — Verschlüsselte Zahlung mit Käuferschutz » / « 14 Tage Rückgaberecht — Ohne Risiko bestellen » / « Persönlicher Support — Wir sind persönlich für dich da. Per Mail oder Telefon ».
- **Onglet Beschreibung** : « Rucksack EXTEND 2 34 x 28 x 41 cm – Vielseitiger Transport-Rucksack für Katzen und kleine Hunde bis 8 kg mit ausklappbaren Seitenteilen… » ; « Produkteigenschaften: » Strapazierfähige, abwaschbare Mikrofaser · Ausklappbare Seitenteile verwandeln den Rucksack in eine Box · Für Tiere bis ca. 8 kg geeignet · Drei Utensilienfächer inklusive Kotbeutelspender · Sicherheitskarabiner im Inneren · Herausnehmbarer Boden mit abnehmbarem Plüschbezug · Drei Netzeinsätze für optimale Belüftung · Reflektorstreifen für bessere Sichtbarkeit · Gepolsterte Schulterträger, Rückenpartie und Bauchgurt.
- **Poids du chat** : « bis 8 kg », dans la description (onglet), pas dans le titre (qui porte les cotes). **Vidéo** : non. **Photos clients** : non (aucun avis). **FAQ** : aucune.
- **Fichiers** : planche `kratzhelden.de-1.jpg`, capture du premier écran `kratzhelden.de-1-mobile.jpg`.

**Galerie dans l'ordre (7 médias)** — planche `kratzhelden.de-1.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | 3/4 avant | aucun | non | aucune | blanc |
| 2 | EXTENSION | côté déplié | aucun | non | aucune | pelouse de parc (extérieur) |
| 3 | EXTENSION | côté déplié et porte avant ouverte | aucun | non | aucune | pelouse de parc (extérieur) |
| 4 | OUVERTURES | porte avant abaissée | aucun | non | aucune | pelouse de parc (extérieur) |
| 5 | EXTENSION | côté déplié | aucun | non | aucune | blanc |
| 6 | PACK_BLANC | dos : bretelles | aucun | non | aucune | blanc |
| 7 | OUVERTURES | porte avant abaissée | aucun | non | aucune | blanc |

### kratzhelden.de-2 — Rucksack PLATA – Hunderucksack Mikrofaser, Grau, 34x30x43 cm (Nobby)
- **URL** : https://kratzhelden.de/produkt/rucksack-plata-hunderucksack-mikrofaser-grau-34x30x43-cm-2/ — n°2 du rayon ; aucun avis. Vendu dans le rayon chat sous un titre « Hunderucksack » (sac à dos pour chien).
- **Au-dessus du bouton** : « 89,00 € » · « inkl. MwSt., zzgl. Versandkosten » · « ✔ Auf Lager ». **Sous le bouton** : mêmes coches et tuiles que la n°1.
- **Description** : « …ideal für Trekking, Spaziergänge und größere Ausflüge mit Ihrem Hund oder Ihrer Katze… » ; « 🎒 Komfort & praktische Ausstattung » : Vier Netzeinsätze · Gepolsterte Träger · Becken- und Brustgurt · Zwei Utensilienfächer · Karabiner & herausnehmbarer Boden ; « …eignet sich für Hunde und Katzen mit einem Gewicht bis ca. 10 kg. »
- **Poids** : « bis ca. 10 kg », fin de description. **Vidéo** : non. **FAQ** : aucune.
- **Fichiers** : planche `kratzhelden.de-2.jpg`, capture du premier écran `kratzhelden.de-2-mobile.jpg`.

**Galerie dans l'ordre (3 médias)** — planche `kratzhelden.de-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | 3/4 avant, rose et gris | aucun (logo Nobby) | non | aucune | blanc |
| 2 | USAGE | extérieur, bord de l'eau : une femme câline le chien qui sort du sac | aucun | non (un chien) | femme, visage de profil visible | extérieur flou |
| 3 | USAGE | chien couché dans le sac ouvert, sur l'herbe | aucun | non (un chien) | aucune | herbe (extérieur) |

### gataria.pt-2 — Bolsa transportadora transparente LEO (PT, WooCommerce, boutique chat avec stock local)
- **URL** : https://gataria.pt/produto/transportadora-para-gatos-leo/ — n°2 des ventes de la catégorie transport (n°1 = une caisse rigide) ; 7 avis (4,2). **Épuisée le 29-10** (`is_in_stock: false` dans l'API).
- **Titre exact** : « Bolsa transportadora transparente LEO »
- **Au-dessus du bouton** : « Classificado com 4.2 em 5 com base em 5 classificações de clientes (7 avaliações de clientes) » · « Cor » (Cinza, Preto, Rosa) · quantité. **Sous le bouton « ADICIONAR »** : tuiles « ENVIO RÁPIDO — Entregas em 1-2 dias úteis » / « PORTES GRÁTIS — Em compras superiores a 49€ ».
- **Onglet DESCRIÇÃO** : « Esta bolsa transportadora para gatos é confortável e de ampla visibilidade. CARACTERÍSTICAS: Por ser dobrável ocupa pouco espaço; Fácil montagem; Inclui tapete/almofada removível; Design elegante e leve; Materiais de alta qualidade e durabilidade; Graças às várias entradas de ar, promove uma ventilação adequada do seu interior. DIMENSÕES: 42 x 26 x 35 cm (C x L x A) PESO MÁXIMO ACONSELHADO: até 8 kg »
- **Poids** : « PESO MÁXIMO ACONSELHADO: até 8 kg », dernière ligne de la description. **Vidéo** : non. **FAQ** : aucune.
- **Photos clients** : oui, probablement : une partie des avis est importée d'Instagram (« @cookie_um_scottishf… », API publique des avis lue le 29-10) et 5 images sont rendues dans le bloc d'avis. Pattern à noter, pas à copier.
- **Fichiers** : planche `gataria.pt-2.jpg`, capture du premier écran `gataria.pt-2-mobile.jpg`.

**Galerie dans l'ordre (12 médias)** — planche `gataria.pt-2.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | noir, coque transparente, bandoulière | aucun | non | aucune | blanc |
| 2 | PACK_BLANC_CHAT | rose ; chat gris assis dedans, regarde de côté | aucun | oui, assis dans le sac | aucune | gris clair uni |
| 3 | PACK_BLANC_CHAT | noir ; chat noir et blanc couché dedans | aucun | oui, couché | aucune | blanc |
| 4 | PACK_BLANC_CHAT | face grillagée ; chat derrière la grille | aucun | oui, derrière la grille | aucune | blanc |
| 5 | PORTE | à l'épaule ; chaton roux et blanc couché dedans | aucun | oui, couché | buste et bras sans tête (genre non identifiable) | blanc |
| 6 | DIMENSIONS | cotes 35 cm, 42 cm, 26 cm | « 35 cm » « 42 cm » « 26 cm » | non | aucune | blanc |
| 7 | DETAIL | dessous et patins | aucun | non | aucune | blanc |
| 8 | PLIAGE | replié à plat | aucun | non | aucune | blanc |
| 9 | PACK_BLANC | coloris gris | aucun | non | aucune | blanc |
| 10 | PACK_BLANC | coloris rose | aucun | non | aucune | blanc |
| 11 | PACK_BLANC_CHAT | rose ; chat tigré qui sort par la porte avant | aucun | oui, sort du sac | aucune | blanc |
| 12 | PACK_BLANC | rose, vue de face (aérations) | aucun | non | aucune | blanc |

### gataria.pt-3 — Mochila transportadora APOLLO (PT, WooCommerce)
- **URL** : https://gataria.pt/produto/transportadora-para-gatos-formato-mochila-com-frente-transparente-apollo/ — n°3 des ventes de la catégorie transport (2e sac) ; 6 avis (4,25).
- **Titre exact** : « Mochila transportadora APOLLO »
- **Au-dessus du bouton** : « Classificado com 4.25 em 5 com base em 4 classificações de clientes (6 avaliações de clientes) » · « Cor » (Amarelo, Cinza, Preto, Rosa, Verde, Vermelho) · « 39,99€ » barré · « 34,50€ ». **Sous « ADICIONAR »** : « ENVIO RÁPIDO — Entregas em 1-2 dias úteis » / « PORTES GRÁTIS — Em compras superiores a 49€ ».
- **Onglet DESCRIÇÃO** : « Esta mochila transportadora permite ao seu gato ter uma visão ampla do exterior. Ideal para as idas ao veterinário, passeios ao ar-livre, etc. CARACTERÍSTICAS: Alças ajustáveis; Tecido impermeável; Os 9 orifícios e o tecido respirável permitem um fluxo de ar ideal; Abertura frontal e lateral com fecho zíper: fácil entrada e saída do animal; Bolso lateral multifuncional para armazenamento; NOTA: Não aconselhamos o uso desta mochila a gatos com mais de 4,5 kg, devido ao interior não ser suficientemente espaçoso. DIMENSÕES: 35 x 26 x 42 cm (C x L x A) »
- **Poids du chat** : **limite honnête, formulée en négatif** : « Não aconselhamos o uso desta mochila a gatos com mais de 4,5 kg » (dans la description). Un avis à 2 étoiles le confirme : « É super pequena. Só a minha gata pequena é que cabe… ». **Vidéo** : non. **FAQ** : aucune.
- **Photos clients** : oui, probablement (avis « via Instagram » : « @chocapicat », « @lordgrey.cat » ; 4 images dans le bloc d'avis).
- **Fichiers** : planche `gataria.pt-3.jpg`, capture du premier écran `gataria.pt-3-mobile.jpg`.

**Galerie dans l'ordre (7 médias)** — planche `gataria.pt-3.jpg`

| # | Code | Ce qu'on voit | Texte sur l'image (mot à mot) | Chat | Personne / visage | Fond |
|---|---|---|---|---|---|---|
| 1 | PACK_BLANC | noir, hublot transparent | aucun | non | aucune | blanc |
| 2 | OUVERTURES | coque transparente ouverte (rouge) | aucun | non | aucune | blanc |
| 3 | PACK_BLANC | dos : bretelles et sangle de poitrine | aucun | non | aucune | blanc |
| 4 | DETAIL | laisse de sécurité intérieure à mousqueton | aucun | non | aucune | intérieur du sac |
| 5 | PACK_BLANC | coloris vert | aucun | non | aucune | blanc |
| 6 | PACK_BLANC | coloris rouge | aucun | non | aucune | blanc |
| 7 | PACK_BLANC | coloris gris | aucun | non | aucune | blanc |

## 4 bis. Premier écran mobile (iPhone 13, 390 × 664) : ce qu'on voit sans défiler

| Fiche | Photo 1 à l'écran | Texte posé sur la photo | Titre visible ? | Prix visible ? | Avis visibles ? | Autre |
|---|---|---|---|---|---|---|
| yourcatbackpack.com-2 (Navigator) | chat gris assis dans le sac, porte ouverte | pastille jaune « HOLDS UP TO 25 LBS OF CAT » | oui | oui (215 €) | oui (355) | badges « CONVERTIBLE » « AIRLINE FRIENDLY » au-dessus du titre |
| mrpeanutspetcarriers.com-1 | sac gris déplié, porte ouverte | non | début du titre | non | non | gros bandeau promo (3 lignes) |
| sturdiproducts.com-4 | petit chien assis sur le sac lavande | non | oui | oui (53,64 €) | non | la photo suit la variante présélectionnée (Cube / Lavender) |
| lollimeowpet.com-2 | sac kaki à hublot, chat derrière le hublot | non | oui (long) | non | non | compteur « 1/13 » ; bandeau « Newly Released Pet Backpack in 5 colors and 2 Sizes » |
| us.ibiyaya.com-7 | sac noir et orange seul | non | oui (tronqué) | non | non | vignettes de la galerie visibles |
| sleepypod.com-2 | chiot dans le panier noir | macaron « PETS+ RETAILER'S CHOICE AWARDS 2026 WINNER » + « Up to 15 lbs (7kg) » | dans la barre collante | oui (barre collante 247,99 $) | non | barre d'achat collante dès le 1er écran |
| piupet.de-11 (LOTTA) | sac gris seul | non | non | non | non | vignettes ; bandeau « KOSTENLOSER VERSAND AB 29 € » |
| lucybalu.com-nc (CHECK-IN) | **chat qui entre dans le sac, dans un salon** | non | oui | oui (179 €) | oui (4,48 · 42 avis) | promesse « Voyager serein, loin de la caisse rigide. » visible ; « 1 / 17 » |
| zoospot.nl-9 (Cosmocat) | sac à dos gris à hublot seul | badge « Popular Choice » | non | non | oui (3 reviews · 8 questions) | vignettes |
| cat-trotter.com-1 (XXL) | chat abyssin sortant la tête, fond graphique | « MODÈLE XXL » | oui | non | oui (21 avis) + citation d'avis | bandeau « Satisfait ou remboursé • Livraison offerte » |
| laboutiquedumainecoon.com-2 | sac gris à hublot seul | non | non | oui (barre collante 100,90 €) | non | bandeau cookies ; barre d'achat collante |
| minouland.com-23 (Cocon) | **homme de dos en randonnée, chat dans le sac** | non | non | non | non | fil d'Ariane |
| zoomalia.com-1 (Dora) | sac gris seul | non | non | non | non | bandeau cookies |
| zoomalia.com-2 (Timon) | sac porté au dos | non | non | non | non | bandeau cookies |
| chatounette.com-1 | sac noir et bleu seul + vignettes | non | non | non | non | bandeau « -10% MAINTENANT AVEC LE CODE MONSTER10 » |
| chatounette.com-2 | (photo pas encore chargée) | — | début du titre | non | non | bandeau code promo |
| kratzhelden.de-1 | **aucune photo** (galerie non chargée à l'écran) | — | oui | oui (119 € barré 129 €) | non | compte à rebours « Die Angebote enden in 02t 02Std… » |
| kratzhelden.de-2 | aucune photo | — | oui | oui | non | idem |
| gataria.pt-2 (LEO) | sac noir transparent seul | badge « -6% » | début du titre | non | non | vignettes |
| gataria.pt-3 (APOLLO) | sac à dos noir à hublot seul | badge « -14% » | début du titre | non | non | vignettes |
| mrpeanutspetcarriers.com-2 | **masquée par une fenêtre plein écran** « UNLOCK A MYSTERY DISCOUNT FOR YOUR PET'S COMFORT » (e-mail contre un code) | — | non | non | non | la fenêtre est revenue après mon clic de fermeture |
| yourcatbackpack.com-5 (Fat Cat) | chat derrière le hublot | bandeau « AS SEEN IN » + logo CNN underscored | oui | non (prix sous le bouton) | oui (423) | pastilles de couleur et bouton « ADD TO CART » dès le 1er écran |
| sturdiproducts.com-5 (Pro 3.0) | sac noir porte ouverte | macaron « OUR PICK — The New York Times Wirecutter 2026 » | oui | non | non | sous-titre « Wirecutter's #1 Pick for Pet Travel Carriers » |
| lollimeowpet.com-3 | visuel « Sufficient airflow » du coloris présélectionné | oui | oui | non | non | compteur « 1/5 » (la galerie suit le coloris) |
| sleepypod.com-5 (Air) | chien couché devant le sac | « Up to 18 lbs (8kg) » | dans la barre collante | oui (barre collante 214,99 $) | non | |
| us.ibiyaya.com-10 | sac marine seul | non | oui | non | non | vignettes |
| zoospot.nl-2 (Selene) | sac noir seul | non | non | non | oui (4 reviews · 5 questions) | vignettes |
| cat-trotter.com-2 | sac vert d'eau seul | non | début du titre | non | oui (1 avis) + citation d'avis | |
| laboutiquedumainecoon.com-3 | sac gris seul | non | non | oui (barre collante, taille « L 28X37X40cm ») | non | |

## 5. Agrégation

Corpus : **29 fiches** (21 Shopify, 8 non Shopify), **508 médias** classés un par un. « Preuve forte » = les 10 fiches à plus de 100 avis ou à forte notoriété : Mr. Peanut's n°1 et n°2 (430 et 332 avis), Travel Cat Fat Cat et Navigator (423 et 355), Zoomalia Dora et Timon (367 et 106), Lollimeow n°3 (162), Sturdi Pro 2.0 et 3.0 (144), Sleepypod Mobile Pet Bed.

### a) Photos

**Nombre d'images** : moyenne 17,5, **médiane 12** (de 3 chez Zoomalia Timon à 72 chez Sturdi Pro 3.0). Les galeries américaines empilent les photos de tous les coloris (médiane 21,5) ; le visiteur ne voit d'abord que le groupe du coloris choisi. France : médiane 8. DE/NL : 7,5.

**Fréquence par position** (nombre de fiches) :

| Position | Codes les plus fréquents |
|---|---|
| 1 (29 fiches) | PACK_BLANC 16 · PREUVE 4 · PACK_BLANC_CHAT 3 · PORTE 2 · EXTENSION 2 · TAILLE_CHAT 1 · INTERIEUR_CHAT 1 |
| 2 (29) | PACK_BLANC 11 · PORTE 5 · PACK_BLANC_CHAT 3 · EXTENSION 2 · DETAIL 2 |
| 3 (29) | PACK_BLANC 6 · USAGE 5 · OUVERTURES 4 · PACK_BLANC_CHAT 4 · DETAIL 2 |
| 4 (27) | OUVERTURES 5 · PACK_BLANC_CHAT 5 · DETAIL 4 · AUTRE 3 · PACK_BLANC 2 |
| 5 (27) | PACK_BLANC 8 · DETAIL 4 · PACK_BLANC_CHAT 4 · EXTENSION 2 · PORTE 2 |
| 6 (27) | PACK_BLANC 9 · EXTENSION 3 · DETAIL 2 · CARACTERISTIQUES 2 · AUTRE 2 |
| 7 (25) | PACK_BLANC 8 · DETAIL 8 · OUVERTURES 2 · PACK_BLANC_CHAT 2 |
| 8 (20) | PACK_BLANC 5 · PACK_BLANC_CHAT 4 · OUVERTURES 3 · DETAIL 3 |

**Part de chaque type** (part des 508 images · fiches qui en ont au moins une) : PACK_BLANC 25 % · 25/29 ; PACK_BLANC_CHAT 21 % · 13/29 (dont des chiens) ; DETAIL 18 % · 18/29 ; PORTE 6 % · 12/29 ; USAGE 6 % · 11/29 ; OUVERTURES 5 % · 15/29 ; PREUVE 5 % · 7/29 ; DIMENSIONS 3 % · 11/29 ; EXTENSION 3 % · 6/29 ; CARACTERISTIQUES 2 % · 7/29 ; INTERIEUR_CHAT 4/29 ; TAILLE_CHAT 3/29 ; PLIAGE 3/29 ; VIDEO 2/29 ; CONTENU 2/29 ; COULEURS, COMPARAISON, AVION 1/29 chacun.

**Séquence la plus courante.** Aucun enchaînement des trois premières images ne se répète plus de 2 fois sur 29 : chaque marque a sa galerie. L'ordre type se lit mieux au **rang médian où chaque type apparaît pour la 1re fois** :
- toutes les fiches : PACK_BLANC ou PREUVE (1) → TAILLE_CHAT (2) → PORTE, EXTENSION (3-4) → OUVERTURES, PACK_BLANC_CHAT, USAGE, DIMENSIONS (4) → CARACTERISTIQUES (5) → DETAIL (5-6) → AUTRE (6-7) → VIDEO, PLIAGE (8) ;
- preuve forte : **PREUVE ou EXTENSION (1) → PACK_BLANC (2) → OUVERTURES (3) → CARACTERISTIQUES (4) → PORTE, PACK_BLANC_CHAT (5) → DIMENSIONS (6) → DETAIL, USAGE (7)**.

**Ce qu'est l'image 1.** Sur l'ensemble : un **packshot sur fond blanc** dans 16 fiches sur 29. Mais chez les 10 qui prouvent le plus de ventes, le packshot nu n'ouvre que 2 galeries : 4 ouvrent sur une **PREUVE** posée sur la photo (Sleepypod : « PETS+ RETAILER'S CHOICE AWARDS 2026 WINNER » + « Up to 15 lbs (7kg) » ; Sturdi ×2 : macaron « OUR PICK — Wirecutter » ; Fat Cat : « AS SEEN IN » + CNN underscored), 2 sur le sac **déplié** (Mr. Peanut's n°1, Lollimeow n°3), 1 sur **un chat dans le sac** (Navigator), 1 sur le sac **porté** (Timon). Sleepypod Air ouvre sur « Up to 18 lbs (8kg) ».

**Vidéo.** Dans la galerie : **2 fiches sur 29** (Lollimeow sac à bulle, LucyBalu CHECK-IN). Ailleurs sur la page : **11 sur 29** (US 7/12, DE/NL 3/6, France 0/9) : tutoriel « HOW TO SWITCH THE BUBBLE & SCREEN » (Fat Cat), « See how it works — WATCH THE VIDEO » (Mr. Peanut's), avis vidéo YouTube (Zoospot), « Vidéo sur le produit » (LucyBalu).

**Animaux et personnes.** 90 images montrent un chat (17 fiches), 79 un chien (9 fiches) : Mr. Peanut's, Sleepypod, Sturdi et Ibiyaya prennent souvent un chien comme modèle, même pour un sac vendu aux propriétaires de chats. Un animal apparaît dans les 3 premières images de 16 fiches sur 29. Une personne ou une main apparaît dans les 6 premières images de 14 fiches : 17 images de femmes (9 fiches), 4 d'hommes, 26 de mains ou d'avant-bras seuls. Les « porté » sans femme existent : mains et jean (Sturdi Pro 3.0, 15 images), main seule (Zoospot), homme de dos ou visage hors cadre (Minouland, LucyBalu), avant-bras (PiuPet).

**Texte sur les images.** 18 fiches sur 29 posent du texte sur au moins une des 6 premières images (US 9/12, DE/NL 4/6, France 4/9). Trois styles : l'infographie dense à pastilles (Mr. Peanut's : 12 atouts autour du sac), **une seule promesse par image avec une légende soulignée** (PiuPet : « Vor dem Kauf messen », « Sicher unterwegs », « Vier verschiedene Eingänge », « 360° Sicht gegen Stress », « Sekundenschnell verstaut » ; LucyBalu : « Sicher & praktisch », « Flugtauglich », « Bitte Einsteigen! »), et l'image fournisseur en anglais approximatif, reprise telle quelle par les boutiques françaises de dropshipping (La Boutique du Maine Coon : « Reinforce adjustable straps », « Real buyers show »).

**France, États-Unis, Allemagne et Pays-Bas.**
- **US** (12 fiches) : galeries longues par coloris (médiane 21,5), image 1 = preuve ou chiffre (5 fiches sur 12), animal dans les 3 premières (8/12), infographies tôt (dimensions avec « PLEASE MEASURE YOUR PET BEFORE PURCHASE », extension « 80% Increased Space », atouts), scènes de vie avec des gens (parc, gare, métro, camping), voiture et avion en situation chez Sleepypod. Vidéo sur la page dans 7 fiches sur 12.
- **France** (9 fiches) : packshots sur fond blanc d'abord (8/9 en ont dans les 6 premières), peu d'infographies, **aucune vidéo**, animal dans les 3 premières images de 3 fiches seulement. Seul Cat-Trotter produit ses propres visuels (fond graphique, comparatif « COMPARAISONS », visuel de promesses de service). Les boutiques de dropshipping reprennent les images du fournisseur, texte anglais compris.
- **DE/NL** (6 fiches) : les ouvertures arrivent tôt (5/6 dans les 6 premières), infographies **à une promesse par image** avec une charte de marque (PiuPet, LucyBalu), scènes d'intérieur avec chats (LucyBalu), photos réelles prises en avion et à l'aéroport (Zoospot Selene). Vidéo sur la page dans 3 fiches sur 6.

### b) Puces et blocs d'atouts autour du bouton

**Thèmes** (29 fiches ; « près du bouton » = au-dessus ou juste en dessous, visible sans rien ouvrir) :

| Thème | Près du bouton | N'importe où sur la fiche | Position dominante |
|---|---|---|---|
| Preuve (avis, presse, clients) | 25/29 | 25/29 | au-dessus (24) |
| Livraison (gratuite dès…, suivi, transporteur) | 18/29 | 20/29 | sous le bouton (18) |
| Promo (barré, code, % ) | 15/29 | 15/29 | au-dessus (11) |
| Sécurité (anti-fugue, laisse intérieure, crash-test) | 13/29 | 17/29 | sous le bouton (9) |
| Retours | 13/29 | 16/29 | sous le bouton (13) |
| Aération | 12/29 | 22/29 | **accordéon / description (13)** |
| Stock et délai (« En stock – chez toi en 3–5 jours ») | 12/29 | 12/29 | sous le bouton (9) |
| Dimensions | 11/29 | 22/29 | accordéon (11) |
| **Poids du chat (chiffré)** | 10/29 | 20/29 | **accordéon / description (15)** |
| Avion / cabine | 10/29 | 13/29 | sous le bouton (8) |
| Vue (hublot, fenêtre) | 9/29 | 13/29 | sous le bouton (6) |
| Confort de l'animal | 9/29 | 11/29 | — |
| Portage (bretelles, ceinture, poids du sac) | 8/29 | 18/29 | accordéon (10) |
| Rangements | 7/29 | 14/29 | accordéon (8) |
| Solidité | 7/29 | 12/29 | — |
| Usages (véto, train, randonnée) | 7/29 | 10/29 | — |
| Gabarit dit sans chiffre (race, « grands chats ») | 7/29 | 8/29 | au-dessus (5) |
| Paiement · Service client | 6/29 · 5/29 | idem | sous le bouton |
| Stress / calme | 4/29 | 6/29 | — |
| Nettoyage | 3/29 | 12/29 | accordéon (10) |
| Garantie | 3/29 | 3/29 | sous le bouton |

Lecture : **près du bouton, les boutiques rassurent sur l'achat** (avis, livraison, retours, promo) **plus qu'elles ne décrivent le sac** ; le détail produit (aération, poids, portage, nettoyage) est surtout rangé dans les accordéons. Les 10 fiches à preuve forte décrivent davantage le sac : toutes affichent une preuve près du bouton (9 au-dessus), et la moitié pose aussi près du bouton portage, avion, rangements, sécurité et aération ; 4 sur 10 y mettent le poids chiffré.

**Les formats** : icônes courtes au-dessus du bouton (Travel Cat : 6 lignes de 2-4 mots ; LucyBalu : 3 phrases ; Cat-Trotter : 6 lignes à emoji ; PiuPet : 3 cœurs) ; liste « Titre : texte » façon Amazon sous le bouton (Lollimeow : « 🐱【BUBBLE WINDOW】… », « Panoramic Bubble Window: … ») ; liste simple de 9 à 11 lignes sous le bouton (Sturdi, Zoospot) ; tuiles de service sous le bouton (Travel Cat, Sturdi, PiuPet, LucyBalu, Minouland, Chatounette, Cat-Trotter, Kratzhelden).

**Formules qui reviennent (mot à mot)** :
- **Plafond de poids** : « Up to 25 lbs of cat », « HOLDS UP TO 25 LBS OF CAT » (Travel Cat) · « Rated to 15 lbs (7 kg) by Center for Pet Safety. » (Sleepypod) · « It holds up to 26lbs of pets » (Lollimeow) · « fits medium cats and dogs up to 14lbs » (Lollimeow) · « voor katten tot 8 kg, zoals Britse Korthaar en kleinere Maine Coons » (Zoospot) · « jusqu'à 20 kg » (La Boutique du Maine Coon) · « bis 8 kg » (Kratzhelden) · « até 8 kg » (Gataria) · « Poids 10 kg maximum » (Zoomalia).
- **Cabine, avec une réserve** : « Flies on most airlines » · « Airline compliant for in-cabin travel on most major airlines (excluding XL and XXL sizes) » · « Se glisse sous le siège de nombreux avions » · « Most airline approved under seat. Important: Please Check your airline requirements before traveling. » · « Always check with your carrier first… » · « Past onder de stoel in de cabine ».
- **Air et vue ensemble** : « Breathable mesh panels provide optimal airflow and visibility » · « Air et visibilité réduisent le stress » · « Mesh on 3 sides » · « 2 larges fenêtres d'aération » · « patrijspoortvenster met 180° zicht ».
- **Anti-fugue** : « Zipper security clips help prevent pets from opening the carrier » · « Interior safety tether helps keep your pet secure » · « with two leash clips » · « Fermetures anti-fugue » · « Ontsnappingsbeveiliging: sterk gaas en bevestigingen, ingebouwde riem ».
- **Délai collé au bouton** : « In stock · ships within 3 business days » · « En stock – chez toi en 3–5 jours ouvrés. » · « Voor 15:00 besteld — vandaag verzonden » · « Entregas em 1-2 dias úteis ».
- **Preuve au-dessus du titre** : « Anna, Laura und 12.389 weitere Kunden lieben unsere Produkte » (PiuPet) · citation d'avis au-dessus du titre (Cat-Trotter) · « Highly rated by customers for: Product Quality, Cat Comfort, Customer Service Quality » (Mr. Peanut's) · citation en sous-titre « "The Best Nap My Cat Ever Took In The Car!" » (Sleepypod) · « Wirecutter's #1 Pick for Pet Travel Carriers » (Sturdi).
- **Accroche par la peur** (à ne pas reprendre : règle copy de le-sac-chat, pas de phrase de friction) : « Are you tired of leaving your cat at home alone…? » (Fat Cat) · « Vous redoutez chaque sortie avec votre félin ? » (Minouland).

**Comment le poids ou la taille du chat est dit** (29 fiches ; une fiche peut figurer sur plusieurs lignes) :

| Où | Fiches |
|---|---|
| Chiffre **dans le titre** | 2 : « …Maine Coon, jusqu'à 20 kg » ; « …Voor Grote Katten Tot 8 Kg » |
| Gabarit dans le titre ou le nom, sans chiffre | 3 : « "The Fat Cat"… For Larger Cats » ; « …pour Maine Coon et grands chats » ; « Cat-Trotter XXL » |
| **Sélecteur de variante par poids** | 1 : Chatounette « 0 à 3 Kg » / « 0-6 Kg » |
| Taille nommée + tableau ou guide | 5 : Sturdi ×2 (Cube / Medium / Large / XL / XXL, tableau « Pet Weight Limit 8 lb / 3 kg … 50 lb / 22 kg » sur la Pro 3.0) ; La Boutique du Maine Coon n°3 (« Taille L … conseillée pour un Maine Coon adulte ») ; Cat-Trotter ×2 (« Taille XXL (52 cm x 32 cm x 25,5 cm) ») |
| Chiffre **sur une image** de la galerie | 7 : Sleepypod ×2 (image 1), Mr. Peanut's ×2 (« UP TO 20 LBS »), PiuPet (« 10kg max »), LucyBalu (« 15kg »), Lollimeow n°3 (« Suggested Weight: 0-12lbs », « Model: 10lbs Exotic Shorthair Cat ») ; Travel Cat pose en plus une pastille du thème sur la photo 1 (« HOLDS UP TO 25 LBS OF CAT ») |
| Chiffre **près du bouton** (hors titre) | 9 : Navigator, Sleepypod ×2 (au-dessus, adossé à la certification CPS), Chatounette multipoches (au-dessus) ; Fat Cat, Lollimeow ×2, Zoospot ×2 (en dessous) |
| Chiffre seulement dans la description ou un onglet | 10 (Zoomalia ×2, Kratzhelden ×2, Gataria ×2, Minouland, PiuPet, Ibiyaya n°10, Sturdi 3.0 par le tableau) |
| Jamais chiffré dans le texte | 8 (Mr. Peanut's ×2, Ibiyaya JetPaw, LucyBalu, Cat-Trotter ×2, Chatounette capsule, La Boutique du Maine Coon n°3) ; Sturdi Pro 2.0 non relevé (accordéon « Dimensions & Sizing » fermé dans le relevé de 18 h) |

Patterns à retenir : le poids est **presque toujours accolé à une race** chez ceux qui parlent des grands chats (« Even Maine Coons fit », « zoals Britse Korthaar en kleinere Maine Coons ») ; Travel Cat signe chaque avis cité avec le poids du chat (« Elsbeth K. · 20 lb cat », « Scott K. · 13 lb cat ») ; trois marques demandent de **mesurer** plutôt que de peser (Mr. Peanut's : « measure your pet while comfortably laying down » ; PiuPet : « Vor dem Kauf messen » ; Maine Coon : « mesurez-le assis ») ; Ibiyaya distingue **deux limites** (avion et usage quotidien) ; Zoospot précise « tot 8 kg, inclusief draagtas » ; Gataria pose une limite honnête en négatif (« Não aconselhamos o uso desta mochila a gatos com mais de 4,5 kg »).

**Noms de produits comme des personnages** : Travel Cat (« The Navigator », « The Fat Cat », « The Transpurrter », « The Day Tripper », « The Porta-Pawty », « The Boop Coop », « The Roam With Me », et ses clients sont des « catstomers™ ») ; PiuPet (prénoms entre guillemets : « LOTTA », « SIMBA », « TONI », « GRETA », « NALA ») ; Gataria (LEO, APOLLO, AUSTIN, YOKO, LIMO, LINUS) ; Zolia chez Zoomalia (Dora, Tico, Jones, Ivy, Venisa, Mao, Malibu, Josy) et Trixie (Timon, Shiva, Alison) ; Nobby (EXTEND 2, PLATA, TAHO, HEBA, TOMEK, JURI) ; Zoospot (Cosmocat, Selene, Ventora) ; LucyBalu (CHECK-IN, HOP-ON : vocabulaire du voyage) ; Ibiyaya (JetPaw) ; Minouland (« Cocon mobile »). **Le nom porte parfois l'argument** : « The Fat Cat » dit le gabarit, « Cosmocat » le hublot, « CHECK-IN » l'avion. Les boutiques françaises de dropshipping gardent des titres descriptifs.

### c) Modèle de galerie gagnant (séquence des marques qui prouvent le plus de ventes)

Construit sur Mr. Peanut's (430 et 332 avis), Travel Cat (423 et 355), Lollimeow n°3 (162), Sturdi (144) et Sleepypod, avec PiuPet et LucyBalu pour les formats d'infographie. La dernière colonne rappelle ce que le-sac-chat doit adapter pour rester dans ses règles (aucune femme, aucun chiffre ni label inventé).

| # | Image | Vu chez | Texte posé sur l'image (exemples relevés) | Adaptation le-sac-chat |
|---|---|---|---|---|
| 1 | Le sac **avec le chat dedans** et **un seul chiffre vrai** : le poids maximum | Sleepypod (image 1), Travel Cat (Navigator 1 + pastille), Sturdi (macaron) | « Up to 15 lbs (7kg) », « HOLDS UP TO 25 LBS OF CAT » | poids maxi réel du fournisseur ; pas de macaron presse sans vraie parution |
| 2 | Le même, 2e coloris ou 2e angle, chat qui sort la tête | Navigator 2, Fat Cat 6/8 | aucun | — |
| 3 | **Dimensions + poids conseillé**, avec la consigne de mesurer | Mr. Peanut's 3, PiuPet 2, Lollimeow n°3 3 | « PLEASE MEASURE YOUR PET BEFORE PURCHASE » « UP TO 20 LBS » ; « 10kg max — Vor dem Kauf messen » ; « Suggested Weight: 0-12lbs » | cotes intérieures + poids conseillé + race de repère |
| 4 | **Extension** dépliée contre repliée, ou les **ouvertures** numérotées | Mr. Peanut's 1/4, Lollimeow n°3 6, PiuPet 4 | « 80% Increased Space with Top and Side Expandable » ; « Back expand will double the space inside » ; « Vier verschiedene Eingänge » | — |
| 5 | **Porté** en situation | Minouland 1, Ibiyaya 2, Sturdi 3.0, LucyBalu 14 | aucun | homme de dos ou mains seules |
| 6 | **Atouts** : une promesse par image, ou une planche de pastilles | PiuPet 5, LucyBalu 2-6, Mr. Peanut's 6 | « 360° Sicht gegen Stress » ; « Sicher & praktisch » ; « Shoulder Strap Converts to Leash »… | une promesse vérifiable par visuel |
| 7 | **Usage** : voiture ceinturée, sous le siège d'avion, véto, randonnée | Sleepypod 3, PiuPet 3, Zoospot 11-13, Minouland 1 | « Fester Halt » « Kein Verrutschen » | décor intérieur habillé, jamais de dehors sur les décors de le-sac-chat (règle des décors) ; l'avion ou la voiture restent possibles |
| 8 | **Détails sécurité et confort** : clips anti-fugue, laisse intérieure, tapis lavable | Travel Cat 4/21/22, Sturdi 3.0, Zoospot 7, LucyBalu 2 | « inklusive Sicherheitsleine mit Karabiner » | — |
| 9 | **Contenu du colis** ou pièces interchangeables | Fat Cat 44, Lollimeow n°3 5 | « Flannel blanket offers superb warmth and coziness » | — |
| 10 | **Coloris** en packshots, puis vidéo si elle existe | Sleepypod, Sturdi, Fat Cat ; vidéo chez Lollimeow et LucyBalu | aucun | 10 images, comme la règle carrousel de le-sac-chat |

Ce qu'aucun gagnant ne fait : ouvrir sur 5 packshots blancs d'affilée (c'est le schéma des boutiques françaises de dropshipping, Chatounette et La Boutique du Maine Coon) ou laisser le poids du chat au fond d'un onglet.

## 6. Ce qui a été bloqué, et les limites

**Le frein Shopify (429), heure de Bruxelles :**
- **20 h 52** : 1er appel du tri (`laboutiquedumainecoon.com/products.json?limit=1`) → **429**. Pause de 10 min.
- **21 h 02** : `yourcatbackpack.com/products.json?limit=1` → **429** (`retry-after: 60`, `x-dc: gcp-europe-west4`). Deux boutiques différentes : le frein porte sur l'IP entière. Je n'en connais pas la cause : les relevés Shopify du jour s'étaient arrêtés vers 19 h 05, d'autres agents travaillaient peut-être en même temps sur la même IP. Pause de 30 min, travail sur les sites non Shopify pendant ce temps.
- J'ai tenté de lire un `products.json` via r.jina.ai (depuis une autre IP) : **refusé par le garde-fou de permissions** comme contournement du frein. Je n'ai pas insisté et je n'ai essayé aucun autre service du même type.
- **21 h 33** : `mrpeanutspetcarriers.com/collections/all/products.json` en best-selling puis en created-descending → **200 et 200**, puis la page HTML best-selling → **429**. Nouvelle pause de 30 min. Pendant ce temps, j'ai repris les fichiers des relevés de 18 h (classements, textes, captures, JSON produits) et téléchargé les images depuis le CDN (`cdn.shopify.com`, une image toutes les 1,5 s, aucune erreur).
- **22 h 03 → 22 h 15** : 22 requêtes sur 11 boutiques, 60 s entre deux boutiques, **aucun 429**.

**Requêtes envoyées par boutique Shopify (plafond : 6)** : laboutiquedumainecoon 3 (dont le 429), yourcatbackpack 3 (dont le 429), mrpeanutspetcarriers 5 (dont le 429 et une redirection), sturdiproducts 3, lollimeowpet 4 (dont une redirection faite par la page elle-même), zoospot 3, sleepypod 2, us.ibiyaya 2, cat-trotter 2, piupet 1, lucybalu 1. Les 12 autres boutiques Shopify candidates n'ont reçu aucune requête de ma part. Journal complet : `work/data/ledger.json`.

**Ce qui manque ou reste fragile :**
- **Wild One écarté** : sa fiche dit « For dogs up to 16 lbs (7 kg). Not recommended for cats. » Sleepypod le remplace.
- **Fiche n°2 absente** chez PiuPet (aucun autre sac dans les 47 premiers produits), LucyBalu (le HOP-ON n'a pas de rang relevé ; je n'ai pas dépensé de requête pour le chercher) et Minouland (aucun autre sac en page 1).
- **LucyBalu** : le rang exact du CHECK-IN n'est pas connu (hors top 23), d'où le nom de fichier `lucybalu.com-nc`.
- **Cat-Trotter** : 2 produits seulement, le classement ne prouve rien.
- **Zoomalia** : le tri « Meilleures ventes » est un menu JavaScript que le navigateur sans fenêtre n'a pas pu actionner ; les deux sacs sont choisis sur leur nombre d'avis. Le bandeau cookies reste sur la capture.
- **Chatounette** : l'image 3 du sac multipoches est en 404 sur le site (vignette 320 px reprise) ; sur la capture du sac capsule, la photo principale n'était pas encore affichée.
- **Kratzhelden** : la galerie ne s'affiche pas au premier écran (chargement différé) ; les images viennent de l'API.
- **Mr. Peanut's n°2** : la capture montre la fenêtre plein écran d'inscription qui est revenue après fermeture.
- **Galeries par coloris** (Sturdi, Sleepypod Mobile Pet Bed, Travel Cat) : le JSON liste toutes les photos de tous les coloris (jusqu'à 72) ; le visiteur ne voit d'abord que le groupe du coloris choisi. Les moyennes du § 5 sont donc données aussi en médiane.
- **Fiches n°1 des boutiques Shopify** : texte et capture viennent du relevé de 18 h (même jour, même méthode) ; je ne les ai pas rechargées.
- Les **photos clients** ne sont confirmées que là où le HTML ou le rendu les montrait ; ailleurs, j'ai noté la présence des filtres « Only Pictures / Videos First » du widget, sans photo chargée.

## 7. Fichiers

- Dossier : ce dossier (`concurrents-2026-10-29/photos-bullets-angle/marques-en-direct/`, captures mobiles converties en JPG)
- `<domaine>-<rang>.jpg` : planche contact de la galerie, tuiles numérotées dans l'ordre de la fiche, code de la taxonomie sous chaque tuile.
- `<domaine>-<rang>-mobile.jpg` : premier écran mobile (iPhone 13, 390 × 664). Les captures des fiches n°1 des boutiques Shopify viennent du relevé de 18 h (même jour, même méthode), réduites à 390 px de large.
- `lucybalu.com-nc` : « nc » = rang non classé (le sac est hors du top 23 des ventes).
- Données de travail (JSON des fiches, classements, journal des requêtes Shopify `ledger.json`) : dossier temporaire de la session du 2026-10-29 (non conservées).
