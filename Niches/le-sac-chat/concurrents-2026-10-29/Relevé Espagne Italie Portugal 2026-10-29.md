# Concurrents de le-sac-chat.com en Espagne, Italie et Portugal (+ Pologne) : offre, panier, checkout

Relevé du **2026-10-29**, entre 18h05 et 19h05, depuis l'IP belge de la machine, sans VPN, dans un Chrome caché (iPhone 13, locale du pays : es-ES, it-IT, pt-PT, pl-PL). Tous les chiffres datent de ce jour. Aucun e-mail ni aucune adresse n'a été saisi, rien n'a été payé, je me suis arrêté à la première page du checkout.

**Légende des sources**
- **[vu]** : vu moi-même le 29-10 dans le navigateur caché. Capture et texte brut sont dans le dossier du concurrent (voir l'annexe).
- **[lu]** : lu ailleurs le 29-10, source précisée à chaque fois. Ce sont surtout des pages de politique lues par un service tiers (Microlink ou r.jina.ai, donc pas depuis notre IP) ou des résultats de recherche web.
- **Classement des ventes** : pour Shopify, `?sort_by=best-selling` comparé à l'ordre par défaut de la même collection. Pour WooCommerce, l'API publique de la boutique (`/wp-json/wc/store/v1/products?orderby=popularity`, tri sur les ventes) comparée au tri par date. Si les deux ordres sont identiques, je le dis.
- **Checkout** : quand il y avait un sélecteur de pays, je l'ai passé sur le pays de la boutique (Espagne, Italie ou Portugal) avant de relever les moyens de paiement. Sans adresse, Shopify n'affiche ni mode ni délai de livraison. Apple Pay ne s'affiche pas dans Chrome : son absence ne prouve rien.

**Respect de la limite Shopify** : au moins 30 s entre deux boutiques Shopify, 5 requêtes au plus par boutique (6 pour CatChic, à cause d'un détour par la page panier). **Aucun 429** pendant le relevé. Microlink a atteint sa limite du jour à 18h55 (quota partagé avec les autres agents). Pour les deux dernières politiques, j'ai donc utilisé r.jina.ai, qui lit lui aussi la page depuis ses propres serveurs.

---

## 1. Tableau de synthèse

| # | Concurrent | Pays | Type | Preuve de ventes [vu sauf mention] | Best-seller : prix (barré) | Livraison : prix / seuil / délai et où il est affiché | Retours | Panier | Paiement au checkout (moyens locaux en gras) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Gatufy** (gatufy.com) | Espagne (Barcelone) | Boutique spécialisée chat, sur commande (« Trabajamos bajo pedido… directamente de nuestros fabricantes » [lu]) | Sac Asteroid **n°1 des ventes de la collection sacs** (ordre différent du défaut) ; **Trustpilot : 29 avis, 3,3/5** (profil non revendiqué) ; aucun compteur d'avis sur la fiche | Mochila transparente Asteroid **39,95 €** (barré 45,00 €, « Ahorra -11% ») | Gratuite dès 40 € (bandeau) ; **rien près du bouton** ; 1-3 j ouvrés de préparation + 4-7 j ouvrés en Espagne [lu : politique d'envoi] | 14 j, retour à la charge du client [lu] | Fenêtre « Recién agregado » ; pas de minuteur ni de vente additionnelle | Carte, PayPal, **Bizum**, Klarna ; express PayPal et Google Pay ; option pourboire |
| 2 | **CatChic** (catchicshop.com) | Espagne | Petite boutique chat, dropshipping probable | **Preuve faible** : sac Astronauta **6e des ventes de toute la boutique**, Burbuja Premium 8e (ordre différent du défaut, alphabétique) ; aucun avis ; pas de page Trustpilot | Mochila Astronauta **39,99 €** (pas de barré) | « Envío calculado en el pago » ; **aucun délai** sur la fiche ; préparation 1-3 j ouvrés, transit non écrit [lu : politique] | 14 j, frais d'envoi non remboursés [lu] | Page panier + 3 produits suggérés ; pas de minuteur | **PayPal seul** |
| 3 | **Gatoboutique** (gatoboutique.com, WooCommerce) | Espagne | Boutique chat, dropshipping probable | **Preuve faible** : AstroCat **n°1 des ventes des sacs, n°2 de toute la boutique** (API WooCommerce, ordre différent du tri par date) ; 1 avis sur la fiche ; « MÁS DE 100 RESEÑAS DE 5 ESTRELLAS » (déclaré, boutique) | AstroCat **24,99 €** (barré 54,99 €) | « Envío Gratuito en Pedidos Superiores a 30€ » en bas de page, mais **4,83 € facturés** sur un panier de 24,99 € ; « Envío Standard (72h. max.) » **au panier seulement** | 30 j (« garantía de devolución de 30 días ») | Page panier, « Ahorra 30,00 € » ; pas de minuteur | Carte, virement, PayPal (pas de Bizum) |
| 4 | **Ferplast** (ferplast.it) | Italie (Vicenza) | **Marque italienne** (fabricant) qui vend en direct | « ⭐ OLTRE 136.000 RECENSIONI a 5 stelle » (déclaré, bandeau) ; aucun avis sur la fiche ; dans la collection transport chat, **la caisse rigide Atlas domine**, le 1er sac à dos (Voyager) est **11e** ; Trustpilot : ferplast.com 23 avis (2,6), ferplast.it 3 avis (3,4) | Voyager Backpack 350 **52,90 €** (pas de barré) → **44,97 €** au panier avec -15 % Halloween | Gratuite dès 49 € ; **« Consegna veloce: 2-5 giorni lavorativi » juste sous le bouton** ; 6,50 € sous 49 € [lu : recherche web] | **30 j** (« Reso entro 30 giorni ») | **Tiroir** : barre « Mancano €4,03… », vente additionnelle Kit 408, remise appliquée d'office ; pas de minuteur | Checkout en 4 étapes ; page 1 : express **Shop Pay, Google Pay** (+ PayPal) ; **logo Klarna sous le bouton** de la fiche |
| 5 | **Gatto Micio** (gatto-micio.it) | Italie, **exploité depuis Paris** (NECOM EURL [lu]) | Boutique de sacs à dos chat, dropshipping probable | 20 sacs à **4-14 avis chacun** ; n°1 Zaino Trasporta Gatto **10 avis, 4,9** ; ordre best-selling **identique** au défaut (tri bien appliqué, mais non concluant) ; pas de page Trustpilot | Zaino Trasporta Gatto **69,90 €** (pas de barré) ; code public « GATTO » -10 % | Gratuite partout ; **rien sur la fiche** ; 3-4 j ouvrés de préparation + 4-7 de transit = **7-11 j ouvrés** [lu : politique] | 14 j, retour à la charge du client (gratuit si défectueux) [lu] | Notification « Articolo aggiunto al carrello » ; pas de minuteur | Carte (dont Cartes Bancaires), PayPal, **Satispay**, Klarna |
| 6 | **Loja de Mochilas** (loja-de-mochilas.pt) | Portugal | Boutique de sacs (tous types) avec une collection chat, dropshipping probable | Sac Gatos Grandes **n°1 des ventes de la collection chat** (ordre différent du défaut) ; les autres sacs chat ont **6 à 25 avis** sur leurs vignettes ; pas de page Trustpilot | Mochila Transportadora para Gatos Grandes **79,92 €** (barré 99,90 €, -20 %) → **67,94 €** au panier (code LDM15 appliqué d'office) | Gratuite toujours ; **« Entrega Grátis 7-10 Dias Úteis » dans les tuiles juste sous le bouton** | **30 j**, retour à la charge du client [lu] | **Tiroir** : remise LDM15 -11,98 €, bouton PayPal ; pas de minuteur | **MB WAY (en 1er)**, carte, PayPal, Klarna ; **widget Klarna au-dessus du bouton** |
| 7 | **Gataria** (gataria.pt, WooCommerce) | Portugal | **Boutique spécialisée chat**, stock local, a sa propre marque de litière | Sac à dos Apollo **3e des ventes de la catégorie transport** (API WooCommerce, ordre différent du tri par date), **6 avis (4,25)** ; ses produits phares ont jusqu'à 46 avis | Mochila APOLLO **34,50 €** (barré 39,99 €, -14 %), **épuisée dans toutes les couleurs le 29-10** | 3,99 € jusqu'à 39 €, gratuite au-delà [lu : page Custos] ; **« Entregas em 1-2 dias úteis » juste sous le bouton** (mais « grátis » dès 49 € sous le bouton, 39 € dans le bandeau) | 14 j, retour à la charge du client [lu] | Page panier minimale ; pas de minuteur | **MB WAY, Multibanco**, carte (pas de PayPal ni de Klarna) |

**Le-sac-chat aujourd'hui (rappel du brief et du premier relevé)** : 69,99 € (barré 87,49 €) ; livraison gratuite ; délai réel 8-15 j, dans un accordéon fermé ; retours 14 j ; garantie 2 ans ; minuteur de 10 min au panier ; Klarna au checkout. Aucun moyen de paiement local espagnol, italien ou portugais.

---

## 2. Fiches par concurrent

### 1. Gatufy, Espagne
- **Fiche** : https://www.gatufy.com/products/mochila-viaje-transparente-asteroid-gatos · collection : https://www.gatufy.com/collections/mochilas-bolsos-gatos
- **Preuve [vu]** : classement des ventes de la collection sacs : 1. Asteroid (39,95 €), 2. Mochila viajera Confort (45 €, barré 65 €), 3. Bolso transportín transparente (22 €, barré 32 €), 4. Astronaut (39 €). Ordre par défaut : Bubble, Asteroid, Northcat… (différent). Aucun compteur d'avis sur la fiche ni sur les vignettes. Trustpilot : 29 avis, 3,3/5, profil non revendiqué.
- **Offre [vu]**
  - Prix seul **39,95 €**, barré 45,00 €, « OFERTA », « Ahorra -11% » (économie réelle : 5,05 €, soit 11 %).
  - Pas de pack, pas de remise sur la quantité, pas de cadeau.
  - Bandeau : « 🚚Envios GRATIS a partir de 40€ | 😻 Ofertas gatunas hasta -30% » (sans date).
  - Pas de remise de bienvenue affichée (newsletter « Boletín », sans pourcentage).
  - Paiement fractionné : pas mis en avant sur la fiche. Sous le bouton : « Comprar con shop » (Shop Pay), « Más opciones de pago », « Pago 100% Seguro » et des logos de paiement.
- **Échelle de prix [vu]** : sacs d'épaule à 22 € → sacs à dos de 29 € (Explorer) à 45 € (Northcat, Confort, Totebag). Ce qui fait monter le prix : la coque transparente et le confort, pas le poids du chat (Asteroid : 8 kg max).
- **Garantie [vu]** : rien sur la fiche.
- **Accroche au-dessus du bouton [vu]** : aucune. Titre, prix, « Ahorra -11% », couleur, quantité, bouton.
- **Livraison** : seuil de 40 € dans le bandeau [vu] ; le délai n'est pas sur la fiche, l'onglet « Envíos y devoluciones » est fermé et vide [vu]. [lu : politique d'envoi, via Microlink] « Los pedidos serán procesados de 1 a 3 días hábiles… el tiempo estimado de entrega a toda España es de 4 a 7 días laborables ».
- **Retours [lu : politique de remboursement]** : 14 jours, « Serás responsable por el pago de los costos de envío para el retorno ». Clause : « los productos en oferta no pueden ser refundados ».
- **Panier [vu]** : fenêtre « RECIÉN AGREGADO A TU CARRITO DE COMPRA », le produit, « VER CARRITO (1) », « Seguir comprando ». Pas de minuteur, pas de vente additionnelle, pas de barre de livraison. La page panier n'a pas été ouverte, pour rester à 5 requêtes.
- **Checkout [vu, pays passé de la Belgique à l'Espagne]** : express PayPal et Google Pay ; carte (Visa, Maestro, Mastercard, Amex, UnionPay), PayPal, **Bizum**, **Klarna** ; un bloc « Agregar propina » (pourboire de 5, 10 ou 15 %).

### 2. CatChic, Espagne
- **Fiche** : https://catchicshop.com/products/mochila-astronauta-gato
- **Preuve [vu]** : classement des ventes de toute la boutique : comedero elevado, catnip, cama ventana, cama redonda, arenero crown, puis **6e Mochila Astronauta**, **8e Mochila Burbuja Premium** (59,99 €), 20e Bolso de mano (39,99 €). Ordre par défaut alphabétique. Aucun avis, aucune page Trustpilot. Le fichier du logo s'appelle « ChatGPT_Image_5_jun_2026 » [lu : page lue par r.jina.ai], la boutique est donc récente.
- **Offre [vu]** : 39,99 € prix seul, sans barré. Ni pack, ni cadeau, ni remise de bienvenue, ni paiement fractionné.
- **Échelle [vu]** : 39,99 € (Astronauta, Bolso de mano) → 59,99 € (Burbuja Premium).
- **Garantie [vu]** : rien.
- **Accroche au-dessus du bouton [vu]** : « AVENTURAS AL AIRE LIBRE, CON TODA LA COMODIDAD. Esta mochila transportadora con ventana panorámica permite a tu gato disfrutar de las vistas mientras viaja cómodo y seguro en cada salida. », puis 4 puces.
- **Livraison** : « IMPUESTOS INCLUIDOS. ENVÍO CALCULADO EN EL PAGO. » sous le prix [vu]. [lu : politique d'envoi, r.jina.ai] « Procesamos los pedidos en un plazo de 1 a 3 días laborables », aucun délai de transport écrit.
- **Retours [lu]** : 14 jours, « Los gastos de envío no son reembolsables ».
- **Panier [vu]** : page panier : produit, « Total estimado €39,99 EUR », « Aranceles e impuestos incluidos. Los gastos de envío se calculan en la página de pago. », « PAGAR », puis 3 produits suggérés (tapis 24,99 €, tapis silicone 11,99 €, bac à litière 44,99 €). Pas de minuteur.
- **Checkout [vu, Espagne]** : **PayPal seul** (« Se te redirigirá a PayPal para que completes la compra »), ni carte ni Bizum.

### 3. Gatoboutique, Espagne (WooCommerce)
- **Fiche** : https://gatoboutique.com/astrocat-mochila-espacial/
- **Preuve [vu, API WooCommerce]** : en tri par popularité, l'AstroCat est 2e de toute la boutique (derrière une balle à 11,95 €) et 1re des 4 sacs ; le tri par date donne un autre ordre. 1 avis sur la fiche ; « MÁS DE 100 RESEÑAS DE 5 ESTRELLAS » pour la boutique (déclaré). Pied de page « © Gato Boutique 2024 ».
- **Offre [vu]** : 24,99 € barré 54,99 € (économie affichée au panier : « Ahorra 30,00 € », soit 55 %). Bandeau « Últimas Rebajas Hasta 45% de Descuento ». Carte cadeau. Ni pack, ni remise de bienvenue, ni paiement fractionné.
- **Échelle [vu, API]** : 24,99 € (AstroCat) → 32,99 € (tote) → 38,99 € (Galaxy Cat) → 39,99 € (Premium Confort).
- **Garantie [vu]** : « ¡No esperes más! Haz que tu gato ame los viajes con la AstroCat Mochila Espacial. Con garantía de devolución de 30 días! » ; tuiles « 30 Días de Garantía », « Garantía Internacional ».
- **Accroche au-dessus du bouton [vu]** : « El paseo cósmico que tu felino merece. Diseñada para aventuras terrenales con un toque estelar. », puis 4 puces.
- **Livraison [vu]** : « Envío Gratuito en Pedidos Superiores a 30€ » en bas de page ; au panier, **4,83 € facturés** sur 24,99 € (« Envío Standard (72h. max.) ») ; au checkout, Standard 72 h à 4,83 € ou Premium 48 h à 8,46 €. Le délai n'apparaît qu'au panier.
- **Panier [vu]** : page `/carrito/` : « Precio anterior 54,99 € / Precio con descuento 24,99 € », « Ahorra 30,00 € », « Añadir cupones », envoi 4,83 €, total 29,82 €, « Finalizar compra ». Pas de minuteur, pas de vente additionnelle.
- **Checkout [vu]** : carte (Visa, Mastercard), virement bancaire, PayPal. Pas de Bizum, pas de paiement fractionné.

### 4. Ferplast, Italie (marque)
- **Fiche** : https://www.ferplast.it/products/voyager-backpack-350 · collection : https://www.ferplast.it/collections/trasportini-e-borse-gatti
- **Preuve [vu]** : bandeau « ⭐ OLTRE 136.000 RECENSIONI a 5 stelle » (déclaré, pour la marque), aucun avis sur la fiche. Classement des ventes de la collection transport chat : 1. coussin Atlas 10 (9,40 €), 2. **caisse rigide Atlas 10 EL (21,10 €)**, 3. kit roues L440, 4. clip, 5. Borsello 40 (42,30 €)… **11. Voyager Backpack 350 (52,90 €)**, 16. Trip 1 (47,90 €). L'ordre par défaut est différent. Trustpilot : ferplast.com 23 avis (2,6), ferplast.it 3 avis (3,4), profils non revendiqués. Capital social de 10 M€ (pied de page).
- **Offre [vu]**
  - Prix seul **52,90 €** « Tasse incluse », sans barré, « Disponibile ».
  - Promo **datée** sous le bouton : « HALLOWEEN 🎃 Sconto 15 % — Fino al 02/11/2026 — Ordine minimo 50€ », reprise dans un pop-up (« SOLO FINO AL 02/11 ») et dans le bandeau. Au panier, -7,93 € (15 %) → **44,97 €**.
  - Remise de bienvenue contre l'e-mail : « Unisciti Alla Nostra Famiglia — Per Te Subito Uno Sconto Del 10% Su Tutti I Prodotti ».
  - Paiement fractionné : **logo Klarna** sous le bouton (le texte du message n'était pas chargé).
  - Pas de pack, pas de cadeau. Vente additionnelle au panier : Kit 408 à 20 €.
- **Échelle [vu]** : Voyager 350 à 52,90 € (29 × 21 × 36 cm) → Voyager 400 à 63,50 € (33 × 23 × 41 cm), « portata massima 10 kg » pour les deux. Ce qui fait monter le prix : la taille du sac.
- **Garantie [vu]** : « GARANZIA LEGALE 2 ANNI » sur la fiche ; « Reso entro 30 giorni » sous le bouton.
- **Accroche au-dessus du bouton [vu]** : « Zainetto trasportino per cani e gatti, resistente, antigraffio e impermeabile. Dotato di spallacci imbottiti, cinghietta di sicurezza interna, multi-tasche capienti e cuscino lavabile incluso. »
- **Livraison [vu]** : **juste sous le bouton**, « Consegna veloce: 2-5 giorni lavorativi — Gratuita per ordini da €49 » ; bandeau « SPEDIZIONE GRATIS per ordini sopra 49€ ». [lu : recherche web, page ferplast.it/pages/spedizioni] 6,50 € sous 49 €.
- **Retours [vu]** : 30 jours ; je n'ai pas pu lire si le retour est gratuit (pages de politique rendues en JavaScript, illisibles par r.jina.ai).
- **Panier [vu]** : tiroir. « Mancano €4,03 per ottenere la spedizione gratuita! » (barre), le sac, « Si abbina bene ai tuoi prodotti — KIT 408 €20,00 — AGGIUNGI AL CARRELLO », « Sconti HALLOWEEN15 (-€7,93) », « Subtotale €44,97 », « PROCEDERE AL CHECKOUT », « Hai un codice sconto? Inseriscilo nel passo successivo. ». Le pop-up Halloween se rouvre par-dessus le tiroir. Pas de minuteur.
- **Checkout [vu, Italie]** : 4 étapes (Carrello › Informazioni › Spedizione › Pagamento). La première page ne montre que le « Check-out rapido » : **Shop Pay, Google Pay** (un bouton PayPal est aussi dans la page). Les moyens de paiement sont à l'étape 4, que je n'ai pas atteinte. Récapitulatif : 52,90 € barré, 44,97 €.

### 5. Gatto Micio, Italie (exploité depuis la France)
- **Fiche** : https://gatto-micio.it/products/zaino-trasporta-gatto · collection : https://gatto-micio.it/collections/zaino-per-gatti
- **Qui** : [lu : politique d'envoi, r.jina.ai] « gatto-micio.it è gestito da: NECOM EURL, 60 Rue François 1er, 75008 Paris, SIRET 938 984 705 00013 ». [vu] Le checkout s'ouvre sur la France, accepte les **Cartes Bancaires**, et le pied de page cite « Anime Universum® » et « Kuscheltier Shop® ». C'est un dropshipper français qui vend en Italie, sur le même modèle que le-sac-chat.
- **Preuve [vu]** : 20 sacs à dos, **4 à 14 avis chacun** ; le n°1, Zaino Trasporta Gatto, a **10 avis (4,9)**. L'ordre « best-selling » est **identique** à l'ordre par défaut. Le tri est bien appliqué (l'option est sélectionnée dans la page), mais le classement ne se distingue pas de l'ordre manuel : il est à prendre avec réserve.
- **Offre [vu]**
  - Prix seul **69,90 €** (« Prezzo di listino »), sans barré. Certaines variantes sont à 79,90 € (données de la page).
  - Bandeau « 🐱 10% di sconto con il codice: GATTO », sans date ni condition.
  - Pas de pack, pas de cadeau. Newsletter sans offre. Paiement fractionné non mis en avant (« Altre opzioni di pagamento »).
- **Échelle [vu]** : de 14,90 € à 139,90 € (« zaino gatto oblò »), dont un « zaino per gatti 10 kg » à 69,90 €. Ce qui fait monter le prix : le hublot et la taille. Le n°1 est conçu pour des chats de 3 à 5 kg.
- **Garantie [vu]** : rien sur la fiche.
- **Accroche au-dessus du bouton [vu]** : aucune phrase. « 10 Recensioni », prix, couleur, quantité.
- **Livraison** : rien sur la fiche ni au panier [vu]. [lu : politique] « Spedizione standard gratuita su tutti gli ordini » vers 18 pays de l'UE ; « 3–4 giorni lavorativi » de préparation + « 4–7 giorni lavorativi » de transit = « **7–11 giorni lavorativi** ».
- **Retours [lu]** : 14 jours après la livraison ; « Le spese di spedizione del reso sono a carico del cliente » (le retour d'un produit défectueux est pris en charge) ; remboursement sous 7 jours.
- **Panier [vu]** : notification « Articolo aggiunto al carrello — Zaino Trasporta Gatto, Colore: Blu — Visualizza carrello (1) — Procedi all'ordine — Continua lo shopping ». Pas de minuteur, pas de vente additionnelle.
- **Checkout [vu, pays passé de la France à l'Italie]** : express PayPal ; carte (Visa, Mastercard, Amex, Cartes Bancaires, Maestro), PayPal, **Satispay**, **Klarna**.

### 6. Loja de Mochilas, Portugal
- **Fiche** : https://loja-de-mochilas.pt/products/mochila-transportadora-de-gatos · collection : https://loja-de-mochilas.pt/collections/mochila-gato
- **Preuve [vu]** : collection chat (7 sacs), classement des ventes : 1. Gatos Grandes (aucun avis affiché), 2. Mochila de Transporte de Gatos (6 avis), 3. Mochila Transportadora Gato (11), 4. Mochila de Transporte para Gatos (14), 5. Astronauta preta (11), 6. Astronauta (25), 7. Gato Astronauta (7). L'ordre par défaut est différent. Pas de page Trustpilot, pas de mentions légales (`/policies/legal-notice` renvoie une page introuvable [lu]). Contact : loja.mochilas@gmail.com [lu].
- **Offre [vu]**
  - Prix seul **79,92 €**, barré 99,90 €, « -20% ». Tous les prix de la boutique sont barrés de 20 %, **le même mécanisme que le-sac-chat** (87,49 → 69,99 €).
  - Au panier, un code **LDM15 s'applique tout seul** (-11,98 €) → **67,94 €**. Il n'est annoncé nulle part sur la fiche. Économie réelle par rapport au prix barré : 31,96 €, soit 32 % ; par rapport au prix affiché, 15 %.
  - **Paiement fractionné mis en avant au-dessus du bouton** : widget « Klarna — 3 pagamentos de 26,64 € sem juros, com Klarna. Saber mais ».
  - Pas de pack, pas de cadeau, pas de remise de bienvenue (newsletter sans offre).
- **Échelle [vu]** : 39,92 € (petits sacs) → 43,92-55,92 € (astronaute noir, transport) → 71,92 € (astronaute) → 79,92 € (« Gatos Grandes », jusqu'à 7,5 kg, 40 × 30 × 26 cm). Ce qui fait monter le prix : la taille du chat et le style astronaute.
- **Garantie [vu]** : tuile « Satisfeito ou Reembolsado ».
- **Accroche au-dessus du bouton [vu]** : « IVA incluído. Envio grátis. », puis le widget Klarna.
- **Livraison [vu]** : bandeau « 🚚 ENTREGAS RÁPIDAS E GRÁTIS ! » ; sous « Compre já! » et les logos de paiement, **trois tuiles juste sous le bouton : « Pagamentos 100% Seguros », « Satisfeito ou Reembolsado », « Entrega Grátis 7-10 Dias Úteis »** ; accordéon ENTREGA : « O prazo médio estimado de entrega dos produtos é de 7 à 10 dias úteis ».
- **Retours** : [vu] « Tem 30 dias após data de entrega da sua encomenda » ; [lu : politique, via Microlink] « Você será responsável pelo pagamento dos portes para devolver o produto » et « não é possível solicitar reembolso de mercadorias em oferta » (clause).
- **Panier [vu]** : tiroir « CARRINHO 1 » : produit 79,92 € barré 99,90 €, « Subtotal 79,92€ », « LDM15 -11,98€ », « Código de Desconto + », « Total 67,94€ », « IVA incluído. Envio grátis. », « Finalizar a compra », **bouton PayPal**. Pas de minuteur, pas de vente additionnelle, pas de barre.
- **Checkout [vu, Portugal]** : express PayPal ; **MB WAY, proposé en premier**, carte (Visa, Mastercard, Amex, Maestro), PayPal, **Klarna**. Sous le bouton de la fiche, logos Amex, Apple Pay, Klarna, Mastercard, MB WAY, PayPal, Visa.

### 7. Gataria, Portugal (WooCommerce)
- **Fiche** : https://gataria.pt/produto/transportadora-para-gatos-formato-mochila-com-frente-transparente-apollo/ · catégorie : https://gataria.pt/loja/transportadoras-para-gatos/
- **Preuve [vu, API WooCommerce]** : catégorie transport, tri par ventes : 1. caisse YOKO 18,50 € (5 avis), 2. sac LEO 32,99 € (7 avis), **3. sac à dos APOLLO 34,50 € (6 avis, 4,25)**, 4. caisse LIMO. Le tri par date donne un autre ordre. Dans toute la boutique, les best-sellers (litière Gataria Pure Cat, coussin RELAX, fontaine KITTO) ont 28 à 46 avis. Pas de page Trustpilot. C'est une vraie boutique chat locale : « Geralmente conseguimos preparar e expedir as encomendas no próprio dia útil (se o pagamento for efetuado até às 14:30h) » [lu : page Custos e tempo de entrega].
- **Le 29-10, l'APOLLO est épuisé dans toutes les couleurs** [vu, API : « Esgotado » pour les 5 couleurs en vente ; l'Amarelo est déjà barré sur la fiche]. Le panier a donc été testé avec le sac à dos AUSTIN (29,90 €, barré 38,99 €, 1 avis), comme le premier relevé l'avait fait pour J'aime Vraiment Chat.
- **Offre [vu]** : 34,50 € barré 39,99 € (« -14% », économie de 5,49 €). Sous la fiche, « Também pode gostar… » (lit ORION 29,50 €, caisse FURGO 16,50 €, caisse AUSTIN extensible). Ni pack, ni remise de bienvenue, ni paiement fractionné.
- **Échelle [vu, API]** : 16,50 € (caisse FURGO) → 18,50 € (YOKO) → 29,90 € (sac à dos AUSTIN) → 34,50 € (APOLLO) → 74,20 € (Catit Pixi MIO). Ce qui fait monter le prix : la marque (Catit) et la forme.
- **Garantie [lu : Termos e Condições]** : « garantia legal contra defeitos de conformidade, válida por um período de três (3) anos » (la garantie légale portugaise). Rien sur la fiche [vu].
- **Accroche au-dessus du bouton [vu]** : aucune. Titre, étoiles « (6 avaliações de clientes) », couleurs, prix.
- **Livraison** : **juste sous le bouton** « ENVIO RÁPIDO — Entregas em 1-2 dias úteis » et « PORTES GRÁTIS — Em compras superiores a 49€ » [vu] ; le bandeau dit « Envio grátis em compras acima de 39€. Aproveite! » et « Entregas rápidas (1-3 dias) para Portugal Continental. » [vu] (contradiction entre 39 et 49 €). [lu : page Custos] 3,99 € jusqu'à 39 €, gratuit au-delà, 1-3 jours ouvrés ; îles de 8,99 à 38,99 € selon le poids, 5-19 jours.
- **Retours [lu : FAQ et CGV]** : 14 jours, « O valor dos portes de envio terão de ser suportados pelo cliente ».
- **Panier [vu, avec l'AUSTIN]** : page `/carrinho/` : bandeau « Envio grátis em compras acima de 39€. Aproveite! », le produit, « CONTINUAR COMPRAS », « Envio : Introduza a sua morada para ver opções de envio », « Total 29,90€ (inclui 5,59€ IVA) », « FINALIZAR COMPRA », champ coupon. Pas de minuteur, pas de vente additionnelle, pas de barre.
- **Checkout [vu]** : `/finalizar-compra/`, « Poupa 9,09€ » ; **MB WAY**, **Multibanco**, carte de crédit ou de débit. Pas de PayPal, pas de Klarna, pas de paiement express.

### Pologne (fait en plus, rapidement)
- **Qui vend** [lu : DuckDuckGo pl-pl, « plecak dla kota »] : Allegro, Zooplus.pl, Maxi Zoo, Amazon.pl, Ceneo et Empik occupent les résultats. Ibiyaya a un distributeur polonais (ibiyaya.pl), mais c'est la marque déjà couverte par le premier relevé. Je n'ai pas trouvé de boutique de sacs pour chat avec une preuve de ventes.
- **LileTink** (liletink.pl, marque polonaise, WooCommerce), surtout des sacs d'épaule pour petits chiens : n°1 des ventes GRAF plus à **197 zł, barré 237 zł**, 0 avis [vu, API].
  - [vu] Sous le prix barré : « **Najniższa cena produktu z 30 dni: 197zł** » (le prix le plus bas des 30 derniers jours, ce que demande la directive européenne Omnibus quand on affiche une baisse de prix).
  - [vu] Fabrication sur commande, « max. do 10 dni roboczych ».
  - **Panier [vu]** : page panier, livraison au choix « Paczkomat InPost 13 zł », « Paczkomat InPost pobranie 18 zł » (paiement à la livraison), « Kurier InPost 15 zł », « Kurier InPost pobranie 20 zł » ; une vente additionnelle (« Zobacz inne równie interesujące… », coussin 25 zł).
  - **Checkout [vu]** : « Płatność on-line : Zapłać wygodnie szybkim przelewem, kartą płatniczą / kredytową, **BLIK** lub PayPal », ou virement bancaire.

### Écartés (vérifiés le 29-10)
- **PetDoctors** (loja.petdoctors.pt, Shopify) : pharmacie vétérinaire, le top 36 des ventes est fait d'antiparasitaires, aucun sac. Trustpilot : 9 avis, 2,9.
- **Patyzoo** (patyzoo.pt, Shopify) : revendeur Trixie et Freedog, aucun avis. Son tri par défaut est déjà « meilleures ventes » : n°1 la caisse Trixie Shiva (42 €), puis des sacs à dos Freedog à 34,40 €.
- **Il Mio Zaino** (il-mio-zaino.it, WooCommerce) : boutique de sacs. Le tri par popularité diffère du tri par date (n°1 « Zaino trasportino traspirante per gatti », 119,90 €), mais **0 avis**, et Trustpilot 5 avis (2,9). [lu : recherche web] Délai moyen de 8 jours ouvrés, 15 au plus. Pas de preuve de ventes solide.
- **accesorios-gato.es / acessorios-gato.pt / accessori-gatto.it** (WooCommerce) : un même réseau (les sites .pt et .it partagent le serveur 161.97.180.15) traduit du français (« Mochila **Bulle** » sur le .pt). 0 avis ; le sac de cabine est 7e en popularité sur le .es. Pas de preuve de ventes.
- **Gato Gato** (gatogato.es) : site d'affiliation Amazon. **Havresacs ES** (havresacs-es.com) : domaine sans DNS. **Meowden** (Trustpilot 5 avis, 3,0), **trasportinipet.it**, **Doggie** (Trustpilot 2 avis) : pas de preuve de ventes, non relevés.

### Repères de prix (une ligne chacun, [vu] le 29-10)
- **Zooplus.es**, sacs pour chat triés par « Lo más vendido » : n°1 « Bolso de transporte para mascotas » (zooplus selección) **22,99 €, 4,6/5, 593 avis** ; Easy Go 36,99 € (1 051 avis) ; bandeau « ENVÍO GRATIS desde 49 € | Solo 1,99 € a partir de 29 € ».
- **Tiendanimal.es**, sacs à dos : de 41,99 € (PawHut à roulettes) à 61,80 € (Freedog Makalu) ; « Envío gratis desde 49€ domicilio ».
- **Kiwoko**, sacs : de 36,09 € (Yagu Elegant) à 49,90 € ; 3 avis au plus.
- **Arcaplanet**, sacs à dos de sa marque Pet Around You : Voyager 22,49 €, Apollo 26,99 €, Shuttle Oblò (hublot) 26,99 €.
- **Guaw** (animalerie chien et chat espagnole, **45 359 avis Trustpilot, 4,1**) : Trixie Connor 27,99 €, Nayeco Space 62,99 €, Trixie Trolley 72,99 € ; « ENVÍOS GRATIS > 39€ EN 24/72H ».

---

## 3. Amazon.es et Amazon.it (repères de volume, [vu] le 29-10)

Le widget « Enviar a » d'Amazon n'a pas accepté de code postal espagnol ou italien : **les délais ci-dessous sont ceux affichés pour la Belgique** (notre IP), avec un envoi payant de 6 à 8 €. Ils restent utiles pour voir *comment* Amazon affiche le délai : une date précise à côté du prix et une heure limite réelle (« Haz el pedido en 5 horas 23 mins »).

**Amazon.es**, nœud « Maletines portamascotas de viaje con laterales flexibles para gatos » (https://www.amazon.es/gp/bestsellers/pet-supplies/27975388031)

| Rang | Produit | ASIN | Prix (barré) | Note | Avis | Badge d'achats | Délai affiché |
|---|---|---|---|---|---|---|---|
| n°1 (n°509 de toute la catégorie « Productos para mascotas ») | Transportín bolsa Morpilot | B083XSD89F | 29,15 € (37,99 €) | 4,5 | 6 450 | **100+ comprados el mes pasado** ; « El n.º 1 más vendido » | dimanche 1-11 ; plus rapide samedi 31-10 |
| n°2 | morpilot Transportín bolsa | B07MGH27ZS | 33,87 € (34,99 €) | 4,6 | **19 632** | **200+ comprados el mes pasado** | dimanche 1-11 ; plus rapide demain, vendredi 30-10 |
| n°3 | Pecute Transportín avión | B0DF7MKQDW | 28,49 € (29,99 €) | 4,6 | 1 515 | aucun | dimanche 1-11 ; plus rapide demain, vendredi 30-10 |
| n°14 (1er sac à dos du nœud) | Mochila transportín para 2 gatos hasta 12 kg (FASRIOU) | B0C2TPVTTT | 69,99 € | 4,2 | 64 | aucun | dimanche 1-11 ; plus rapide demain, vendredi 30-10 |
| n°6 en « Mochilas portaperros » | Pecute Mochila Burbuja (sac à dos à hublot) | B0F7XJHX9L | 49,99 € ; coupon « Ahorra 5 % en cada 2 o más » | 4,7 | 701 | **50+ comprados el mes pasado** ; « Opción Amazon » | dimanche 1-11 ; plus rapide demain, vendredi 30-10 |

**Amazon.it**, nœud « Trasportini da viaggio morbidi per gatti » (https://www.amazon.it/gp/bestsellers/pet-supplies/27975207031)

| Rang | Produit | ASIN | Prix (barré) | Note | Avis | Badge d'achats | Délai affiché |
|---|---|---|---|---|---|---|---|
| n°1 (n°217 de toute la catégorie « Prodotti per animali domestici ») | Morpilot trasportino, jusqu'à 9 kg | B0DR2LYJZV | 30,39 € (39,98 €) | 4,6 | **35 298** | **50+ acquistati nel mese scorso** ; « il #1 più venduto » | dimanche 1-11 ; plus rapide samedi 31-10 |
| n°2 | Conlun trasportino, jusqu'à 7 kg | B0DMS1Q1WS | 21,99 € | 4,6 | 1 003 | **100+ acquistati nel mese scorso** ; « Scelta Amazon » | lundi 2-11 |
| n°3 | Zavothy borsa | B0FFG8PXWK | 18,55 € (19,53 €) | 4,2 | 1 047 | « Scelta Amazon » | dimanche 1-11 ; plus rapide samedi 31-10 |
| n°13 (1er sac à dos du nœud) | FASNATI Zaino per 2 gatti, jusqu'à 14 kg | B0CX54LZGS | 99,99 € | 4,4 | 265 | aucun | dimanche 1-11 ; plus rapide demain, vendredi 30-10 |
| n°7 en « Zaini per trasporto cani » | Pecute Zaino a Bolla (même ASIN qu'en Espagne, avis partagés) | B0F7XJHX9L | 49,99 € | 4,7 | 701 | « Scelta Amazon » | aucun délai affiché pour la Belgique |

Lecture : sur Amazon, dans les deux pays, **le volume se fait sur des sacs d'épaule souples à 18-34 €**. Le premier sac à dos de chaque classement est 13e ou 14e, à 70-100 €, et c'est un sac **pour deux chats** (12-14 kg). Le sac à dos à hublot de Pecute (49,99 €, 701 avis) est rangé dans les sacs pour chien.

---

## 4. Synthèse

**Qui prouve le plus de ventes dans la zone ?** Amazon et les animaleries, de très loin : Morpilot cumule 35 298 avis sur Amazon.it et 19 632 sur Amazon.es, Zooplus 593 avis sur un seul sac, Guaw 45 359 avis Trustpilot. Parmi les boutiques et les marques, les preuves sont minces : Ferplast (« 136 000 avis » déclarés, mais son sac à dos n'est que 11e de sa collection), Gatufy (29 avis Trustpilot), Loja de Mochilas et Gatto Micio (6 à 25 avis par sac), Gataria (6 avis sur l'Apollo). **Il n'y a pas, dans cette zone, de spécialiste du sac pour chat comparable à Travel Cat (355 avis) ou à Zoomalia (367 avis) en France.** Je compte comme « gagnants » ces cinq-là ; CatChic et Gatoboutique n'ont qu'un classement pour preuve.

### Ce que les gagnants de la zone font tous, ou presque
**Offre**
- **Un prix d'entrée bas** : le sac le plus vendu coûte 39,95 € chez Gatufy et 34,50 € chez Gataria (24,99 et 39,99 € chez Gatoboutique et CatChic). Sur Amazon ES et IT, les trois sacs les plus vendus coûtent de 18,55 à 33,87 €. Seuls Ferplast (52,90 €, 44,97 € avec la promo), Gatto Micio (69,90 €) et Loja de Mochilas (67,94 € au panier) sont au niveau de le-sac-chat.
- **Une remise visible, 6 boutiques sur 7** :
  - barré permanent : Gatufy -11 %, Gataria -14 %, Loja de Mochilas -20 % puis -15 % au panier, Gatoboutique -55 % ;
  - promo datée : Ferplast « Fino al 02/11/2026 » ;
  - code public sans date : Gatto Micio « GATTO » -10 %.
- **Aucun pack, aucun cadeau, aucune remise sur la quantité sur un sac (0 sur 7).** La seule remise sur la quantité vue est un coupon Amazon (Pecute, « -5 % dès 2 articles »).
- **Peu de garanties écrites** : 3 fiches sur 7 (Ferplast « GARANZIA LEGALE 2 ANNI », Loja de Mochilas « Satisfeito ou Reembolsado », Gatoboutique « garantía de devolución de 30 días »).
- **Retours : 30 jours chez la marque et chez le dropshipper qui vend le plus cher** (Ferplast, Loja de Mochilas ; Gatoboutique aussi) ; 14 jours ailleurs. Partout où c'est écrit, le retour est à la charge du client.

**Livraison**
- **3 boutiques sur 7 affichent le délai juste sous le bouton** :
  - Ferplast : « Consegna veloce: 2-5 giorni lavorativi » ;
  - Gataria : « Entregas em 1-2 dias úteis » ;
  - **Loja de Mochilas : « Entrega Grátis 7-10 Dias Úteis »**, un délai long, proche de celui de le-sac-chat, affiché quand même, au même endroit.
- Livraison gratuite sans seuil (Loja de Mochilas, Gatto Micio) ou à partir de 30 à 49 €.

**Panier**
- **Minuteur : 0 sur 7.**
- Vente additionnelle : 2 sur 7 (Ferplast, un kit à 20 € ; CatChic, 3 produits). Barre de livraison gratuite : 1 sur 7 (Ferplast, parce qu'il a un seuil).
- **Remise appliquée toute seule au panier** : 2 sur 7 (Ferplast HALLOWEEN15, Loja de Mochilas LDM15).

**Checkout**
- **Le moyen de paiement local est là chez les vendeurs les mieux prouvés** :
  - Portugal : **MB WAY** chez les 2 boutiques (en premier chez Loja de Mochilas), Multibanco chez Gataria ;
  - Espagne : **Bizum** chez Gatufy, mais ni chez CatChic ni chez Gatoboutique ;
  - Italie : **Satispay** chez Gatto Micio (l'étape paiement de Ferplast n'a pas été vue) ;
  - Pologne : **BLIK** chez LileTink.
- Klarna chez Gatufy, Gatto Micio et Loja de Mochilas, et sur la fiche Ferplast. **Scalapay : vu nulle part.**

### Ce qui diffère de la France
1. **Les moyens de paiement locaux.** En France, carte, PayPal et Klarna suffisaient, et aucun dropshipper français n'avait de paiement fractionné. Ici, MB WAY passe en tête au Portugal (Gataria n'accepte même que MB WAY, Multibanco et la carte), et Bizum et Satispay apparaissent chez les vendeurs. Le-sac-chat n'en a aucun.
2. **Le paiement fractionné est mis en avant sur la fiche**, avec le montant de l'échéance (Loja de Mochilas : « 3 pagamentos de 26,64 € sem juros »). En France, aucune fiche ne le faisait.
3. **Une remise affichée est la norme chez les vendeurs de la zone** (6 sur 7, dont 4 prix barrés permanents). Les trois gros vendeurs français étaient au prix plein. Seule la marque, Ferplast, fait comme Travel Cat : une promo avec une date de fin.
4. **Le marché appartient à Amazon et aux animaleries**, avec des sacs d'épaule à 18-34 €. En France aussi, Zoomalia vend des sacs à 25-40 €, mais des spécialistes du sac à dos y prouvent des ventes à 109-215 € (Cat-Trotter, Travel Cat, LucyBalu). Ici, aucun spécialiste de ce niveau.
5. **Deux familles de délais.** Les vendeurs locaux livrent vite (Gataria 1-3 jours, Ferplast 2-5 jours, Gatoboutique 72 h). Les boutiques sur commande, dont un Français, annoncent 5 à 11 jours ouvrés (Gatufy 5-10, Loja de Mochilas 7-10, Gatto Micio 7-11), proche des 8-15 jours de le-sac-chat.
6. **Des Français y vendent déjà avec le modèle de le-sac-chat** : Gatto Micio (NECOM EURL, Paris) en Italie, avec livraison gratuite, 7-11 jours, Klarna et Satispay, et le réseau traduit du français accesorios-gato en Espagne, au Portugal et en Italie.
7. **Comme en France : aucun minuteur au panier, aucun pack « sac + cadeau ».**

### Ce que le-sac-chat devrait copier (et chez qui)
1. **Ajouter le moyen de paiement local du pays avant d'y vendre**, et le mettre en premier : MB WAY (et Multibanco) au Portugal comme Loja de Mochilas et Gataria, Bizum en Espagne comme Gatufy, Satispay en Italie comme Gatto Micio.
2. **Afficher le délai dans des tuiles juste sous le bouton, même s'il est long**, comme Loja de Mochilas : « Pagamentos 100% Seguros · Satisfeito ou Reembolsado · Entrega Grátis 7-10 Dias Úteis ». C'est un délai proche de celui de le-sac-chat (8-15 jours réels), qui est aujourd'hui caché dans un accordéon.
3. **Mettre le widget Klarna au-dessus du bouton, avec le montant de l'échéance** (« 3 pagamentos de 26,64 € sem juros, com Klarna »), comme Loja de Mochilas. Le-sac-chat a déjà Klarna au checkout.
4. **Supprimer le minuteur du panier** : aucun des 7 concurrents de la zone n'en a, comme aucun vendeur français.
5. **Ne faire de remise qu'avec une vraie date de fin**, écrite sous le bouton, comme Ferplast (« Sconto 15 % — Fino al 02/11/2026 »), au lieu d'un -20 % permanent. Et si un prix est barré, afficher le prix le plus bas des 30 derniers jours, comme LileTink (« Najniższa cena produktu z 30 dni »).
6. **Au panier, une seule vente additionnelle au prix normal**, comme Ferplast (« Si abbina bene ai tuoi prodotti — KIT 408 €20,00 »). Pas de barre de livraison : le-sac-chat livre gratuitement sans seuil, comme Loja de Mochilas et Gatto Micio, qui n'en ont pas.
7. **Passer les retours à 30 jours**, comme Ferplast (la marque) et Loja de Mochilas (le dropshipper le plus cher de la zone, 79,92 €).

À ne pas copier : le code de remise caché qui ne s'applique qu'au panier (Loja de Mochilas, LDM15), les clauses « pas de remboursement sur les articles en promo » (Gatufy, Loja de Mochilas), le seuil de livraison gratuite contradictoire (Gataria 39 ou 49 €, Gatoboutique « dès 30 € » mais 4,83 € facturés), et le checkout PayPal seul (CatChic).

---

## Annexe : fichiers de preuve

Dossier : ``

Un sous-dossier par concurrent (`gatufy.com/`, `catchicshop.com/`, `gatoboutique.com/`, `ferplast.it/`, `gatto-micio.it/`, `loja-de-mochilas.pt/`, `gataria.pt/`, `liletink.pl/`) :
- `1-fiche-top.png`, `2-fiche-bouton.png`, `2b-fiche-sous-bouton.png`, `2c-fiche-plus-bas.png` : la fiche. Pour LileTink : `1-fiche.png`.
- `3-panier.png` (et `3b-panier-bas.png` ou `3a-apres-ajout.png`) : le panier. Pour Gataria, c'est le panier du sac AUSTIN, l'APOLLO étant épuisé.
- `4-checkout.png`, et `4a-checkout-pays-ip.png` avant le changement de pays. Pour Ferplast : `4-checkout-haut.png`.
- `fiche-body.txt`, `fiche-atc-context.txt`, `panier.txt`, `checkout.txt` : le texte brut. `bestselling.txt`/`.html` et `default.txt`/`.html` : les deux classements Shopify. `log.txt` : le journal, avec le compte des 429 (zéro partout).
- `policy-*.json`, `policy-*.md`, `page-*.html` : les politiques lues (Microlink, r.jina.ai ou page WooCommerce).

Autres dossiers :
- `amazon/` : classements (`es-bs-flexibles.*`, `it-bs-morbidi.*`) et fiches (`es-pdp-<ASIN>.png`, `it-pdp-<ASIN>.png`, `es-pdp.json`, `it-pdp.json`).
- `reperes-prix/` : Zooplus, Tiendanimal, Kiwoko, Arcaplanet (texte et capture).
- `_recherche/` : recherches DuckDuckGo par pays, pages Trustpilot, API WooCommerce (`woo/`), détection de plateforme.
- `_scripts/` : `shop2.mjs` (relevé Shopify, arrêt sur 429), `co2.mjs` (checkout en une requête par `/cart/<variante>:1`), `woo.mjs` (panier et checkout WooCommerce), `grid.py` (lecture de la grille produit), `amz_*.mjs`, `ddg.sh`, `ml.sh`, `jina.sh`, `tp.mjs`.


> Les captures d'origine étaient dans un dossier temporaire de session. Celles qui sont citées dans `Concurrents et nouvelle offre 2026-10-29` ont été copiées dans ce dossier.
