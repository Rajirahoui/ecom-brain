---
type: checklist
title: Build : reste manuel (store vzfbgt-k0)
niche: arbre-a-chat
updated: 2026-09-17
tags: [ecom, build, shopify, manuel, arbre-a-chat]
---

# 🔧 Build : ce qui reste à la main de Raji

> Store `vzfbgt-k0.myshopify.com`, build du 29/08 au soir. Tout le reste est fait par API et vérifié au navigateur.
> Rien ne passe live ici : c'est la liste des gestes que l'API ne couvre pas, plus les ⛔ du BRIEF.

## 🎁 Le jouet offert : promesse tenue à la main (décidé le 2026-09-17)

> [!danger] Sans ce geste, le bloc formules ment
> Le bloc formules affiche, sur chaque palier pack des arbres, griffoirs et muraux : **« Jouet à mâcher à l'herbe à chat · 9,90 € barré · OFFERT »**. Aucune remise Shopify ne le donne, et il n'y en aura pas : une règle « jouet offert » partage ses produits déclencheurs avec les quatre `CH-REMISE-*`, et Shopify ne consomme une ligne que pour une seule règle. Éprouvé sur trois paniers réels le 13/09, le jouet repartait facturé.

- [ ] **Ajouter un jouet à chaque commande contenant un arbre, un griffoir ou un mural.** Coût 1,92 €, SKU `CHAT-CADEAU-JOUET`. C'est une commande fournisseur de plus à passer, pas une ligne de panier.
- [ ] Le dire dans la routine d'expédition, au même endroit que le mapping DSERS, sinon l'oubli est certain dès la deuxième commande.
- [ ] Si ce geste ne peut pas être tenu, **retirer « jouet » des paliers** (`jouet_paliers.py` écrit la liste, la retirer se fait par le même chemin) plutôt que de laisser la promesse à l'écran.

## 🔴 Urgent, avant toute autre chose

- [ ] **Trancher les 2 bundles** : `bundle-salon` et `bundle-durabilite` sont en DRAFT, leurs URL
  renvoient 404 et leur prix est incohérent (Salon à 299 € coûte plus cher que ses composants
  achetés séparément, 293,90 €). Le sélecteur « VOTRE FORMULE » de la fiche Massif est **masqué**
  tant qu'aucune formule alternative n'est achetable. Il revient seul, avec les vrais prix, dès
  qu'un bundle passe en ligne avec un prix qui tient. Rien à faire dans le thème.

- [ ] **Réactiver le mot de passe du storefront** : Admin → Boutique en ligne → Préférences → protection par mot de passe. Il était actif à la connexion, il est retombé à `false` pendant la session (aucune mutation API n'existe pour le rétablir). Les produits sont en DRAFT donc rien n'est achetable, mais le thème et les pages sont visibles publiquement tant que ce n'est pas recoché.

## 🟢 Ce qui se pilote maintenant depuis l'admin, sans toucher au thème

- **La vitrine de l'accueil** (« À découvrir », 4 cartes) lit la collection **Page d'accueil**
  (`frontpage`), triée par prix décroissant, 4 fiches maximum. Ajouter ou retirer un produit de
  cette collection change l'accueil, desktop et mobile. Contenu posé le 31/08 : Le Massif,
  l'arbre 184 cm, le parcours mural en pin massif, la composition feuille + souris. Un par famille.
- **Les panneaux du méga-menu** lisent leur collection. Sous 5 produits visibles ils passent en
  cartes photo, au-delà ils repassent en liste. Rien à régler, le seuil se lit du catalogue.

## 🟠 Gestes admin (l'API ne les couvre pas)

- [ ] **Title et meta description de l'accueil** : Boutique en ligne → Préférences. Aujourd'hui le title vaut `Chateliers` (10 caractères) et la meta est absente, alors que l'accueil porte `arbre a chat`, 90 500 recherches par mois. **Aucune mutation Admin API ne l'expose** (introspection faite le 30/08 : rien dans `Mutation` ne touche au SEO de l'accueil). Valeurs à saisir, calées sur la carte de mots-clés :
  - Titre : `Arbre à chat en bois et sisal, fait pour le salon`
  - Description : `Des arbres à chat en bois et sisal naturel, construits comme des meubles. Chaque fiche publie les cotes relevées sur la fiche technique du fournisseur.`

- [ ] **Nom de la boutique** : encore « Ma boutique » (Paramètres → Général). Le header affiche CHATELIER par un habillage CSS provisoire (`assets/chatelier.css`, bloc « Wordmark interim » : à retirer une fois le vrai nom posé). ⚠️ Ne se fige qu'après domaine + INPI/EUIPO (BRIEF § 0).
- [x] **DSERS installé** (fait par Raji le 29/08, vérifié côté API). Reste à contrôler dans DSERS : le mapping de `Le Massif` (SKU CHAT-MASSIF-01) sur la réf [1005008832320186](https://fr.aliexpress.com/item/1005008832320186.html) et le réglage de synchronisation des stocks. Les bundles se mapperont quand le griffoir et les pièces seront actés.
- [ ] **Paiements** : activer Shopify Payments + PayPal (Paramètres → Paiements). Plan trial : le checkout réel exige aussi de choisir un plan.
- [ ] **Comptes clients** : l'icône compte du header est masquée (`.ch-hd-account` dans `ch-header.liquid`) parce que /account renvoie vers la page comptes hébergée par Shopify, hors marque. Configurer les comptes clients (branding logo/couleurs dans Paramètres → Comptes clients) puis retirer la règle CSS pour réafficher l'icône.
- [ ] **Politique de confidentialité** : elle est en « gestion automatique » Shopify, l'API ne peut pas la remplacer (erreur renvoyée). Soit garder la version Shopify, soit désactiver la gestion auto (Paramètres → Politiques) et recopier la page `confidentialite` du store.
- [ ] **Express 10,99 €** : l'option de livraison Express subsiste à côté de « Livraison offerte » (0 €). La garder comme option payante ou la supprimer (Paramètres → Expédition).

## 🟡 Variables à remplir (pages légales : une passe unique)

Les 9 pages sont créées avec des variables `{...}`. Elles se remplissent en une seule passe quand `00_CERVEAU_MERE/01_Constantes_Operateur` § 1 sera rempli (tout y est encore `À REMPLIR`) :
`{NOM_SOCIETE}` `{ADRESSE}` `{SIRET}` `{TVA}` `{VILLE_RCS}` `{EMAIL_CONTACT}` `{TELEPHONE}` `{HORAIRES_SAV}` `{DIRECTEUR_PUBLICATION}` `{WEBMASTER}` `{ADRESSE_RETOUR}` `{FRAIS_RETOUR}` (une seule option, JAMAIS de condition de prix) `{MEDIATEUR}` (vide tant que pas d'adhésion) `{NOM_SITE}` `{URL_SITE}` (attendent le domaine) `{AUTRES_PAIEMENTS}` `{DELAI_ANNULATION_JOURS}` `{MAX_ARTICLES_PANIER}`.
Délais : `{DELAI_PREPARATION}` `{DELAI_ACHEMINEMENT}` `{DELAI_TOTAL}` `{HEURE_CUTOFF}` `{PAYS_LIVRES}` `{FRAIS_LIVRAISON}` : **uniquement depuis la commande test reçue**, jamais avant (gate + GMC § 3).

> [!done] Fait le 2026-09-09 (audit GSC du 06/09 : ces pages étaient indexées avec leurs variables)
> Trois variables remplies partout, pages et policies, par `build-theme/remplir_variables.py` (131 remplacements, sauvegarde dans `build-theme/backup-pages-2026-09-09/`) : `{EMAIL_CONTACT}` = contact@chateliers.com, `{NOM_SITE}` = Chateliers, `{URL_SITE}` = chateliers.com. Dans le thème : `ch-aide` porte l'e-mail et perd sa ligne « Horaires » (valeur inconnue), `ch-guide7` date sa mise à jour du 31/08/2026 (dernier commit du fichier).
> **Les pages encore incomplètes sont en `noindex, follow`** via `snippets/ch-schema.liquid` (listes `incompletes` et `pol_incompletes`) : contact, cgv, cgu, mentions-legales, livraison, retours, et les policies shipping, refund, terms, legal-notice, contact-information. La passe unique doit **retirer chaque handle de ces listes au moment où sa page devient complète**, jamais en bloc. Contrôle : `python3 build-theme/verif_pages_legales.py`.

> [!done] Fait le 2026-09-10 : l'entité est remplie, il ne reste que les trois délais
> Extrait RNE fourni par Raji (Raji Rahoui, EI, SIREN 109 561 860, SIRET 109 561 860 00015, APE 47.91A, immatriculé le 10/09/2026, 178 Chemin des Postes 59120 Loos, +33 7 81 23 36 28) porté dans `00_CERVEAU_MERE/01_Constantes_Operateur` § 1 puis propagé par `build-theme/remplir_entite.py` : 172 remplacements sur 6 pages et 5 policies, sauvegarde `build-theme/backup-pages-2026-09-10/`. Remplis : `{NOM_SOCIETE}` `{ADRESSE}` `{SIRET}` `{TVA}` (franchise 293 B, hypothèse à confirmer) `{TELEPHONE}` `{VILLE_RCS}` `{DIRECTEUR_PUBLICATION}` `{WEBMASTER}` `{HORAIRES_SAV}` (9 h-18 h lundi-vendredi, décision par défaut) `{ADRESSE_RETOUR}` `{FRAIS_RETOUR}` (gratuits, sans condition) `{PAYS_LIVRES}` (France métropolitaine) `{FRAIS_LIVRAISON}` `{HEURE_CUTOFF}` (12 h). Réécrits sans jeton : `{MEDIATEUR}` (désignation en cours + plateforme ODR), `{AUTRES_PAIEMENTS}` (moyens affichés au checkout, aucun processeur actif), `{DELAI_ANNULATION_JOURS}` (avant expédition, remboursement 14 j), `{MAX_ARTICLES_PANIER}` (aucun chiffre). Phrases fausses corrigées : capital social, « personne morale », hébergement UE, « et à l'international », frais de retour à la charge du client, retour aligné sur les 30 jours de la fiche et du JSON-LD.
> Thème : pied de page avec coordonnées et horaires, `ch-aide` sans sa note interne fuitée (« Les valeurs entre crochets… ») et avec téléphone, horaires et les 7 réponses de FAQ qui manquaient, JSON-LD Organization avec téléphone, adresse, horaires. Emplacement Shopify avec téléphone, page Suivi avec coordonnées, hub `informations-legales` dépublié, 90 métachamps `mm-google-shopping` posés (catégorie, condition, custom_product). `snippets/ch-schema.liquid` : `incompletes` = `livraison`, `pol_incompletes` = `shipping-policy`. Contrôle live 26/26 par `verif_pages_legales.py`.
> **Restent** : `{DELAI_PREPARATION}` `{DELAI_ACHEMINEMENT}` `{DELAI_TOTAL}` (0 commande, rien de constaté) et les gestes admin du § 7 de `GMC — fiche de saisie (2026-09-10)`, dont **Shopify Payments non activé**.

## ⚡ État exceptionnel du 29/08 : Le Massif est ACTIVE avant SHIP GATE

Sur instruction explicite de Raji (« je veux voir la page produit, rends-la active »), `Le Massif` est passé ACTIVE et publié Online Store le 29/08 au soir, AVANT le SHIP GATE et sans mot de passe storefront : la fiche est publiquement achetable en apparence (trial sans paiements configurés, aucun encaissement possible). Les bundles restent DRAFT et leurs formules sont inertes sur la fiche (liste LIVE dans le JS de `ch-fiche`, à étendre à la bascule des bundles). **Le SHIP GATE 5/5 reste dû avant tout lancement réel**, et repasser le produit en DRAFT est un `bulk-update-product-status` d'une ligne si besoin.

## ⛔ Conditions du BRIEF encore ouvertes (bloquantes avant live, pas avant build)

- [ ] **Prix non figé** : 279/299/309 € sont les valeurs maquette ; le white-label Aiwang et le coût réel du griffoir (40,19 € relevé, loin des ~13 € budgétés : le Bundle Salon à 299 € serait sous l'eau) peuvent les faire bouger.
- [ ] **Garantie « satisfait ou remboursé 30 jours »** affichée sur la fiche : ⛔ soutenable au plancher, à chiffrer avec la commande test.
- [ ] **Commande test** : elle seule donne le délai publiable et transforme les astérisques de la fiche en chiffres constatés.
- [ ] **Délais réels à poser (dette déplacée ici le 2026-09-13)** : les jetons `{DELAI_PREPARATION}`, `{DELAI_ACHEMINEMENT}` et `{DELAI_TOTAL}` étaient **servis en clair au client** sur `/pages/livraison` et sur la policy `SHIPPING_POLICY`. Ils ont été remplacés par la seule phrase vraie disponible sans commande test : livraison **sous 30 jours au plus** à compter du paiement (plafond légal, art. L.216-1 C. conso, et engagement du gate HALAL), plus « le délai réel vous est confirmé par e-mail à l'expédition ». **Aucun délai opérationnel n'est donc publié.** À la première commande test : poser préparation, acheminement et total aux deux endroits, et retirer cette ligne. Le marqueur de dette vit ici désormais, plus dans la page.
- [x] **Guide « 7 premiers jours »** : le contenu existe (maquette v3), page `/pages/guide-7-premiers-jours` construite, rangée OFFERT restaurée dans la buybox. **Envoi avec la commande fait le 03/10** : bloc dans l'e-mail « Confirmation de commande » pour toute commande contenant un arbre, PDF servi par `chateliers.com/guide-pdf` (`build-theme/guide_pdf.py`, `guide_heberger.py`, `guide_email.py`), prouvé par les commandes test #1006 et #1007. Le site dit encore « en ligne » : à repasser en « envoyé par e-mail » sur décision de Raji. **Gabarit d'empreinte** : toujours inexistant, toujours retiré (y compris la promesse dans le guide, réécrite).

## 📄 Ce qui est construit (contrôlé au navigateur, desktop + mobile)

Thème Horizon + 6 sections maquette (`ch-accueil`, `ch-fiche`, `ch-collection`, `ch-guide`, `ch-histoire`, `ch-footer`) : accueil, fiche Le Massif (galerie 12 slides, formules cliquables, ajout panier réel), collection arbres-a-chat, guide Maine Coon, notre histoire, footer 4 colonnes. 3 produits DRAFT, 4 collections publiées, 11 pages, menus, livraison France offerte 0 €. Pipeline de génération : `build-theme/` (la maquette fait foi, jamais d'édition à la main des sections). **Depuis le 30/08 la référence est l'artifact `70276f14`** (copie source dans `build-theme/maquette-src/`) : MegaMenu et MobileMenu dessinés, header custom `ch-header` à la place du header Horizon (le drawer panier Horizon ne s'ouvre plus depuis l'icône : elle mène à la page /cart, stylée).
**Hors maquette, assumé** : fiches des 2 bundles = gabarit Horizon par défaut · panier = drawer Horizon restylé, pas le drawer dessiné · **méga-menu** = navigation imbriquée du blueprint 24/08 (Arbres à chat, Griffoirs, Aide) rendue par Horizon en cartes collections centrées ; les cartes PRODUIT du méga-menu ne peuvent pas rendre tant que les produits sont DRAFT, elles apparaîtront à la bascule ACTIVE.
**Purgé du rendu (gate/GMC)** : avis 876/4,9 et témoignages inventés · compteurs · tous les prix barrés et ÉCONOMISEZ · « 2 à 9 jours » et tout délai chiffré · tableau comparatif · blocs vidéo · promesses des 2 PDF · specs non relevées (165 cm, Ø 12, 20 kg, 18 kg remplacées par les données AMT0279BG : 144-180 cm, colis 88,5 × 47 × 29, 22,2 kg, niche 53 × 30 à reconfirmer).

## 🔁 Dérive maquette du 30/08 (audit boutons/mobile)

Sur demande de Raji (audit « tous les boutons doivent fonctionner »), 3 sections ont été **éditées à la main puis poussées** (`ch-fiche`, `ch-accueil`, `ch-collection`) : la maquette ne fait plus foi sur ces points tant qu'elle n'est pas resynchronisée. Corrigé : onglets fiche « Informations / Matières / Livraison » rendus fonctionnels (3 panneaux, desktop + mobile) · galerie mobile fiche transformée en rail défilable au doigt (scroll-snap, compteur synchronisé) et voile sombre retiré de l'image · accordéons : outline noir au tap supprimé, chevrons/+ qui pivotent, 3 accordéons morts du bloc mobile convertis en vrais `<details>`, bug `display:flex` sur `<details>` desktop réparé · CTA hero mobile accueil « Je découvre Le Massif » (div cassé avec `</a>` orphelin) devenu un vrai lien · image de la carte Le Massif cliquable sur accueil et collection, desktop + mobile.

Deuxième passe du 30/08, tout corrigé et poussé : newsletter mobile accueil branchée sur le vrai formulaire customer (tag `newsletter`) · 404 : 3 cartes liées (catalogue, Massif, histoire) et barre de recherche réelle vers /search, desktop + mobile · pills collection réduites à 3 vraies destinations (Arbres à chat · Muraux · Pièces), le doublon « Tous / Sur pied » supprimé · **prix Le Massif** : la fiche affichait 279,00 € en dur alors que la variante Shopify vaut 249,00 € : tous les affichages de prix (fiche, accueil, collection, méga-menu header) sont passés en Liquid (`money_without_currency` + « € »), le site suit désormais le prix admin en temps réel.

**Fiches produit génériques (30/08)** : nouvelle section `ch-fiche-bundle.liquid` pilotée par l'objet `product` (titre, prix, images, description en Liquid, rien en dur), même design que la fiche Massif : galerie avec rail défilable mobile + compteur, buybox, garantie, rassurances, accordéons livraison/retours. Deux templates la portent : `product.ch-bundle` (affecté aux 2 bundles, avec bloc « Ce que contient le pack » et accordéon Massif) et `product.ch-produit` (affecté aux 6 nouveaux arbres importés DSERS le 30/08, CHAT-A1 à A6, vendor corrigé « Ma boutique » → CHATELIER). Vérifié en live : rendu propre, prix réels, zéro erreur Liquid.

**Pages collection secondaires (30/08, 3e passe)** : maquette d'abord (6 artboards ajoutés au canvas `70276f14` : Griffoirs, Arbres muraux, Pièces de rechange, desktop + mobile), puis build : section `ch-collection-generique.liquid` pilotée par l'objet `collection` (boucle produits, prix et images réels, placeholder photo, pills de navigation inter-collections), template `collection.ch-collection` affecté aux 3 collections, intros posées en description de collection dans l'admin. Les produits DRAFT ne rendent pas (normal storefront) ; pièces-de-rechange vide assume ses 2 cartes sourcing. Vérifié live sur les 3 URLs, zéro erreur Liquid. Les fiches griffoirs/muraux/hamac ont aussi reçu le template `ch-produit` + vendor CHATELIER, avec galerie blindée pour les produits sans photo.

**Fiche Le Massif en v6, PUBLIÉE le 2026-09-01** : portage de la maquette validée, par chirurgie ciblée sur `ch-fiche.liquid`. Le thème **199333577087** (« Apercu fiche v6 2026-09-01 ») est passé MAIN sur GO de Raji. L'ancien thème **199308607871** (« Horizon, passe perf 2026-08-31 ») reste en UNPUBLISHED : le retour arrière est un `themePublish` d'une ligne dessus. Avant publication, les 524 fichiers des deux thèmes ont été comparés par empreinte : zéro écart hors des 3 fichiers modifiés, donc aucune retouche admin écrasée. Titre à 27 px, prix à 24 px desktop et 22 mobile, accroche « Du bois, pas du carton » retirée, disponibilité ajoutée à côté du prix. Les sections longévité et dimensions sont supprimées, le comparatif remonte entre matières et FAQ, et la fiche tient en quatre bandes qui alternent sable et crème. Le H2 matières devient « Un arbre à chat solide : bois, sisal et finitions » : il reloge `arbre a chat solide`, 590 recherches par mois, que la suppression de la longévité avait fait perdre. Le chapô anti-XXL est récupéré en tête de cette section, les cotes passent en tableau dans l'accordéon. Ajout de conformité : contact marchand dans l'accordéon des retours, renommé « Retours, rétractation et contact ». ⚠️ **La légende d'astérisque a été retirée sur décision de Raji le 01/09** : la fiche porte 45 astérisques que rien n'explique. Merchant Center traite une mention non explicitée comme une information incomplète, c'est un point à rouvrir avant de brancher le flux. Le JSON-LD passe de 14 jours à la charge du client à 30 jours port compris, pour cesser de contredire la page, et reçoit `shippingDetails` et `priceValidUntil`.

Vérifié : `verif_fiche.py` 19/19, `verif_schema.py` 6/6, `seo_audit.py --check all` sans échec réel, JSON-LD qui parse, CTA atteignable au test de position en 1440 et en 390. Deux pièges de mesure notés : la barre d'aperçu Shopify (`PBarNextFrame` **et** son enveloppe `PBarNextFrameWrapper`) recouvre la page et pose `overflow: hidden`, il faut retirer les deux avant tout hit-test ; et le contrôle `RECU` de l'auditeur échoue toujours sur une URL isolée, y compris sur le thème en ligne.

⚠️ **`build_fiche.py` reste hors service** : il importe depuis le scratchpad d'une session morte et vise le canvas `70276f14`. La maquette v6 vit dans `build-theme/maquette-v6/`, les sections se patchent à la main et se poussent par `push_sections.py --theme=<id>`, qui refuse désormais le thème MAIN.

**Trous restants** : accueil et méga-menu restent statiques.

## 🟢 4e passe du 30/08 : fiches par catégorie (GMC-clean)

Portage des fiches enrichies de la maquette (canvas `70276f14`) vers Shopify, **sans** avis/notes, barrés, compteurs, comparatif, vidéo ni promesse de PDF inexistant. Script : `build-theme/build_fiches_categories.py`.

- **3 nouvelles sections product-driven** : `ch-fiche-griffoir` (4 griffoirs), `ch-fiche-mural` (3 muraux ; blocs parcours conditionnels au handle, le hamac a un rendu propre), `ch-fiche-piece` (formules = variantes réelles). Templates `product.ch-griffoir` / `ch-mural` / `ch-piece` affectés. Contenu : guide 7 jours OFFERT (page réelle), garantie 30 j adaptée (« il ne s'en sert pas / ne monte pas dessus »), bloc « votre mur peut-il le porter », sections usage + pose qualitative, FAQ, accordéons.
- **Bump herbe à chat réel** sur toutes ces fiches : checkbox → `/cart/add.js` en items multiples (fallback sans JS = produit seul). Produit `herbe-a-chat-sechee` ACTIVE à 9,90.
- **Sélecteur VOS FORMULES auto-activant** : la ligne bundle n'est rendue par Liquid que si le bundle est disponible sur le storefront. Bundles créés en DRAFT (invisibles donc) : `composition-feuille-souris` 71,90 (CHAT-BUNDLE-COMPO) et `mur-complet-parcours-hamac` 184,90 (CHAT-BUNDLE-MUR), publiés Online Store d'avance → **la bascule ACTIVE suffit à faire apparaître les formules**, zéro edit de thème.
- **Poteau sisal de rechange** créé DRAFT (CHAT-P1-POTEAU) avec 3 variantes-formules : unité 14,90 · lot de 2 27,90 · lot de 4 49,90. Collection pièces cesse d'être vide à sa bascule. ⛔ sourcing non acté, compatibilité Massif « en cours de constat » sur la fiche.
- **Ménage** : « visserie comprise » retirée PARTOUT (description parcours 5 él. comprise ; les FAQ disent « prévoyez vis et chevilles adaptées ») jusqu'à la commande test · titre doublon nettoyé (« Parcours mural bois, 3 éléments ») · herbe + jouet passés vendor CHATELIERS + template `ch-produit`, rangés dans la nouvelle collection `accessoires` (publiée, template ch-collection) · collection `arbres-a-chat` basculée sur `ch-collection` : les 6 arbres A1-A6 y apparaissent enfin.
- **Vérifié live sur chateliers.com** (le domaine redirige depuis vzfbgt-k0, constaté à cette passe) : feuille, parcours 5 él., hamac, arbres-a-chat, accessoires → 200, zéro erreur Liquid, zéro token interdit, sections attendues rendues. Poteau 42 cm et lot de planches restent DRAFT → 404 storefront, normal.
- ⚠️ Rappel amplifié : **le domaine public est branché et le mot de passe storefront est toujours retombé** : les fiches ACTIVE sont visibles et achetables en apparence sur chateliers.com. Recocher la protection (Préférences) reste le geste n°1.
- **Buybox conforme maquette (même soir, 2e relecture)** : les 4 bénéfices vendeurs en dur par catégorie remplacent la description brute en tête de buybox ; la description produit (« Ce qu'il a » / « Ce que nous ne savons pas encore ») descend dans un accordéon « Ce qu'il a, en détail ». Vrais logos de paiement (`payment_type_img_url`, repli statique 6 logos tant que les paiements ne sont pas configurés) sur les 5 fiches + drawer panier du header. Hover blanc des accordéons/FAQ contré (`summary:hover` forcé brun) sur les 5 fiches. Fiche Massif : « Dimensions » refermable, chevron FAQ remis à l'endroit.
- **Socle commun par collection (même soir, décision Raji)** : nouvelle section `ch-fiche-socle.liquid`, détecte la collection du produit et rend les sections basses partagées par TOUTES les fiches de la collection (bundles compris) : raisons/usage (photos du produit courant), **comparatif sûr réintroduit** (2 concurrents génériques, lignes sans chiffre fournisseur : prix réel, pièces à l'unité, chiffres mesurés avant publication, livraison offerte, retour 30 j*), FAQ 3 questions, section sombre Maison, footnote. Ajoutée aux templates ch-produit / ch-bundle / ch-griffoir / ch-mural / ch-piece (`order: [main, socle]`). Les fiches griffoir/mural ont perdu leurs sections basses intégrées (source unique = socle) et gardent leurs blocs spécifiques (« La bonne hauteur », « Du bas vers le haut »). Le Massif garde sa fiche riche et reçoit le comparatif sûr inline (desk + mob). Pièces/accessoires : socle réduit (section sombre seule). Vérifié live sur 6 fiches : socle rendu par collection, zéro doublon, zéro erreur Liquid.
- **Passe de conformité maquette (même soir, sur relecture de Raji)** : 5 écarts corrigés et repoussés : rangée paiements VISA/MC/Apple Pay/PayPal restaurée sous le CTA · garantie remontée avant les formules (ordre maquette : carton → garantie → formules → CTA) · blocs buybox « Où le poser ? » et « CE QUE NOUS NE SAVONS PAS ENCORE » réintégrés (griffoir + mural) · cartes usage repassées en photos produit (fallback si image absente) · fiche pièce : guide OFFERT ajouté, « Compatible avec » complété du Grand Parcours, FAQ « Le changer, c'est compliqué ? » réintégrée. Au passage : fermeture `ch-root` manquante réparée sur les 3 sections (bug de naissance). Vérifié live : ordre des blocs conforme, zéro erreur Liquid.

## 2026-09-03 — Track123 branché sur la page Livraison

Track123 est installé et sert déjà sa page de suivi par **app proxy**, sur `chateliers.com/apps/track123` : formulaire en français, numéro de commande plus e-mail, ou numéro de suivi seul, rendu dans notre header et notre footer. Aucun app embed n'est déclaré dans le thème, donc **le script Track123 ne charge que sur cette route**, jamais sur le reste du site. Rien à installer côté Liquid.

Ce qui manquait, c'était le lien. Deux pages le portent maintenant, par `pageUpdate` :

- `/pages/livraison` : bloc « Suivre votre commande » en tête de page, bouton terracotta vers `/apps/track123`, testé cliquable au hit-test en 390 px.
- `/pages/suivi-de-commande` : la page disait d'aller chercher l'e-mail d'expédition, elle ouvre maintenant le suivi. Les menus principal et footer y pointent déjà, rien à rebrancher.

> [!warning] Deux choses restent dans l'admin, l'API ne les couvre pas
> **Le visuel de la page de suivi** est une photo de camion « TRACKING » générique, hors marque. Il se change dans Track123 → Tracking page → bannière. Le « Powered by Track123 » sous le formulaire se retire dans un plan payant, pas en Starter.
> **Le quota Starter est de 50 suivis par mois.** Au-delà, les commandes cessent d'être suivies.

Effet de bord assumé : `/pages/suivi-de-commande` ne porte plus le bloc d'identité légale en variables. Il faisait doublon avec `/pages/mentions-legales`, qui garde les siennes, et la page y renvoie en une ligne. La passe unique de remplissage a donc **une page de moins à traiter**, pas une de plus.

## 📋 Séquence GMC (rappel, cerveau 01 § 2)

Ne démarre qu'après : entité remplie + domaine + commande test + live. Ordre : pages complètes → **14 j d'incubation SEO** → compte GMC → domaine revendiqué → paramètres livraison identiques au site **au mot près** → flux (app tierce, titre SEO ≠ titre fiche) → approbation (**48-72 h premier envoi**) → 48 h → compte Ads → 24 h → campagne. Fiches gratuites à activer dès l'approbation.

## 🔎 Passe SEO du 30/08 — ce qu'elle a trouvé et laissé ouvert

Trois défauts relevés pendant la passe 7a, hors de son périmètre, aucun corrigé :

- **Méga-menu : « Housse de plateforme 14,90 € »** est annoncée avec un prix, or ce produit **n'existe pas** au catalogue (21 références, aucune housse). Annoncer un prix pour un produit qu'on ne vend pas est refusable en flux Merchant et trompeur pour le client.
- **Méga-menu : « Poteau sisal 14,90 € »** pointe vers un produit DRAFT, donc un lien qui renvoie 404 au visiteur.
- **`sections/ch-collection.liquid`** porte des cartes en dur dont les prix contredisent l'admin : Grand Parcours 249 € contre 149 € réels, griffoir vertical 34,90 € contre 44,90 €. **Elles ne sont pas rendues aujourd'hui** (le template `collection.ch-collection` monte en réalité `ch-collection-generique`), mais le fichier reste une mine.
- **`ch-collection-generique.liquid` avait un `<div class="ch-root">` jamais fermé**, déjà en ligne sur les 3 pages collection. Même famille que le bug de naissance réparé le 30/08 sur trois autres sections, celle-ci avait été oubliée. **Corrigé pendant la passe.**
- **Dérive local ↔ live constatée le 30/08 au soir** : les sections locales et le thème live avaient divergé **dans les deux sens**. Le live portait « trois chats » et le bloc Milla (`ch-histoire`, `ch-guide7`, `ch-header`), le local portait le bump herbe à chat (`ch-fiche`, `ch-fiche-bundle`) et un padding hero de 250px contre 150px en ligne. Un push a écrasé la version « trois chats », **restaurée dans la foulée depuis un instantané du live**. Reste à trancher : le padding hero de l'accueil, 150px ou 250px.

## 🖼️ Galerie du Massif : le thème ne lit pas les médias du produit (31/08)

Constat fait en debug, après un remplacement d'image resté invisible. `sections/ch-fiche.liquid` écrit **51 URL CDN en dur** et ne référence **jamais** `product.media`. Conséquence : un média changé dans l'admin ne remonte pas à la page.

Aujourd'hui ça a fonctionné par accident, parce que le fichier a été remplacé au même chemin. **Ajouter une image, en retirer une ou changer l'ordre n'aurait aucun effet sur la fiche.** Les autres fiches (`ch-fiche-bundle`, `ch-fiche-griffoir`, `ch-fiche-mural`, `ch-fiche-piece`) sont, elles, pilotées par l'objet `product` : seule la fiche Massif a ce défaut, hérité de sa construction en maquette statique.

Deuxième effet, celui qui se voit : Shopify sert ces URL avec `cache-control: max-age=31557600`, soit un an. Un navigateur qui a chargé l'ancienne version la garde. **Après tout remplacement d'image sur cette fiche, il faut aligner le `?v=` de la section sur celui de l'admin**, sinon seul un visiteur neuf voit la nouvelle. Fait le 31/08 pour `chatelier-massif-04-avis.png`.

Correctif de fond non fait : basculer la galerie du Massif sur `product.media`, comme les 4 autres sections de fiche.

## 🧩 Accordéons de fiche : la cause n'était pas les accordéons (31/08)

Signalé par Raji : deux accordéons seulement sur certaines fiches, « Livraison » et « Retours ».

**Cause.** `templates/product.ch-produit.json` déclarait `main: ch-fiche-bundle`. Les huit fiches
arbres et accessoires rendaient donc la **fiche bundle**, pas le socle. Son jeu d'accordéons vaut
« Dimensions » si `specs.dimensions` existe, « L'arbre Le Massif en détail » si `product.type == 'Bundle'`,
puis Livraison et Retours. Un arbre n'est pas un Bundle et six produits sur huit n'avaient pas de cotes :
il restait deux accordéons. Les quatre autres templates pointaient chacun sur leur section de famille.

**Corrigé.** Les cinq templates (`ch-produit`, `ch-bundle`, `ch-griffoir`, `ch-mural`, `ch-piece`)
pointent tous sur `ch-fiche-produit`, le socle unique. Les metafields `fiche.*` ont été écrits sur les
vingt produits au passage, sans quoi la buybox du socle serait partie sans bénéfices. `check_fiches.py`
passe sur les treize fiches ACTIVE, ordre de buybox compris.

**Deux blocs bannis retirés du socle.** « Ce qu'il a, en détail » et « Ce que nous ne savons pas encore »
sortaient encore de la description ; ils sont remplacés par **« Matières & entretien »**, piloté par un
nouveau metafield `specs.matieres`. Écriture par `build-theme/specs_fiche.py` et `specs_contenu.json`.

**Ce qui reste, et qui n'est pas un travail de thème.** Le socle rend quatre accordéons quand la donnée
existe. Elle n'existe pas partout, et une cote ne s'invente pas :

| Fiche | Accordéons | Ce qui manque |
|---|---|---|
| arbre 184 cm | 4 | rien |
| arbre 170 cm | 4 | rien |
| arbre compact | 3 | matières, non publiées par le fournisseur |
| arbre sol-plafond, double niche, nid | 2 | cotes et matières, aucun relevé |
| griffoirs feuille et souris, parcours 3 et 5, composition | 2 | cotes et matières, aucun relevé |
| herbe séchée, jouet | 2 | sans objet, ce sont des consommables |

Relever ces champs chez le fournisseur les fait apparaître seuls : metafield rempli, accordéon rendu.
Metafield vide, accordéon absent. Aucune valeur devinée n'entre là.

**Sections orphelines.** `ch-fiche-bundle`, `ch-fiche-griffoir`, `ch-fiche-mural` et `ch-fiche-piece`
restent sur le thème mais ne sont plus montées par aucun template. Elles servent de filet de retour
arrière. À supprimer quand le socle aura tenu quelques jours (Task 12 du plan socle).

## 🍪 Le bump herbe à chat ne se cochait pas : c'était le bandeau cookies (31/08)

Signalé par Raji sur une fiche bundle. La case n'a rien : `pointer-events: auto`, non disabled,
dans son `<label>`, dans le formulaire. Hit-test au centre de la case, viewport 1280 × 900 :

```
elementFromPoint(694, 835) -> BUTTON.shopify-pc__banner__btn-accept
```

Le bandeau de consentement est `position: fixed`, `z-index: 2000000`, ancré en bas et **pleine
largeur** : 896 px de large sur 204 de haut, il couvrait x 192 à 1088. Sur une fiche produit, ça
tombe pile sur la colonne d'achat : le bump à y 826 **et le bouton Ajouter au panier à y 881**
étaient dessous. Le premier clic partait donc dans « Accepter », le bandeau se fermait, et rien
d'autre ne se passait. Un deuxième clic cochait la case. Vu de l'utilisateur : ça ne marche pas.

**Ce n'était pas propre aux bundles.** N'importe quelle fiche dont la buybox tombe dans la bande du
bas au chargement était touchée, CTA compris. La mitigation du 30/08 ne remontait que la barre
d'achat collante en mobile (`[style*="position: sticky"][style*="z-index: 40"]`) : le contenu dans
le flux n'était pas protégé, et le desktop pas du tout.

**Corrigé dans `sections/ch-header.liquid`** :
- desktop (≥ 768 px) : le bandeau devient une carte ancrée à gauche, `max-width: min(440px, 100vw - 40px)`. La colonne d'achat est à droite, elle n'est plus jamais recouverte.
- mobile (< 768 px) : il garde la pleine largeur, et `html.ch-consent-on body` prend un `padding-bottom` égal à sa hauteur, sinon les 200 derniers pixels de page restent pris dessous.

**Vérifié en headless, hit-test puis clic réel** (`Input.dispatchMouseEvent`, pas `.click()`) :
desktop, bump LIBRE et coché au premier clic ; mobile, bump coché et barre d'achat libre.

> [!warning] `sections/ch-header.liquid` n'est pas commité
> Le fichier portait déjà, non commité, la refonte du tiroir panier en `<dialog>` et les images
> responsives d'une autre session. Le correctif cookies est **poussé et vérifié en ligne**, mais il
> attend dans le même fichier que ce travail-là. À commiter ensemble par la session qui le termine.

## ✅ La vraie cause du bump : la case se cochait, ça ne se voyait pas (31/08)

Le correctif cookies plus haut était réel (le bandeau recouvrait bien le bouton d'achat au
chargement) mais **ce n'était pas ce que Raji voyait**. Bandeau accepté, la case restait « morte ».

Sonde du style calculé sur `.ch-bump` :

```
appearance: none          <- Horizon retire la case native
decoche : background rgb(255,255,255)      border 1px rgba(255,255,255,0.35)
coche   : background rgba(255,255,255,0.85) border 1px rgb(255,255,255)  ::after ""
```

Le thème dépouille la case et peint son état coché en blanc sur blanc, posé sur le fond crème
`#F5EFE6` du bump. La case **se cochait à chaque clic**, l'état ne se voyait simplement pas.
`accent-color` en style inline ne sert à rien une fois `appearance: none` posé.

**Corrigé** dans `sections/ch-fiche-produit.liquid` et `sections/ch-fiche.liquid` : le bump reprend
son apparence à son compte. Contour terracotta `#B4532A` quand il est vide, pavé terracotta plein
avec une coche blanche en SVG de fond quand il est coché. Pas de pseudo-élément à géométrer, le SVG
se met à l'échelle de la case, 18 px en desktop comme 20 px en mobile.

Vérifié en capture, desktop et mobile, sur la composition et sur Le Massif : case vide lisible,
case cochée sans ambiguïté.

**Leçon.** Un `.click()` ou un `checked === true` ne prouve rien sur une case restylée par le thème.
Tant qu'on n'a pas comparé les deux états **en image**, on n'a pas testé ce que l'utilisateur voit.

---

## 2026-09-02 — Page panier refaite, et le réglage monnaie qui reste à faire à la main

`/cart` tournait encore sur la section Horizon native (`main-cart` + `product-list`), jamais habillée :
lignes de 340 px, encadré de total gris `#e5e5e5` hors palette, aucune ligne Livraison alors que le
bandeau la promet, aucune réassurance, pas de retour catalogue.

Remplacée par `sections/ch-panier.liquid`, montée par `templates/cart.json`. Maquette de référence :
canvas `c8e2b208-9d20-4839-b31e-b3f1265a1b95`, sources dans `build-theme/maquette-panier/`.
La sauvegarde du template d'origine est dans `build-theme/backup-theme-2026-09-02-panier/`.

Ce que la section fait, et que l'ancienne ne faisait pas : sous-total, ligne **Livraison Offerte**,
total TTC, réassurance (délai, rétractation, guide), code promo replié **sous** le CTA, lien
« Continuer mes achats », recos avec prix, état panier vide rédigé, barre d'achat collée en mobile
posée sur `--ch-consent-h` pour passer au-dessus du bandeau de consentement.

### Reste manuel : le format monnaie de la boutique

`shop.currencyFormats` vaut aujourd'hui :

```
moneyFormat             : €{{amount_with_comma_separator}}       ->  €249,00
moneyWithCurrencyFormat : €{{amount_with_comma_separator}} EUR   ->  €249,00 EUR
```

Le symbole est **avant** le nombre, ce qui n'est pas la convention française. L'Admin API n'expose
aucune mutation pour ce réglage : il se change dans **Paramètres → Données de la boutique →
Formatage de la devise**. Valeurs à saisir :

| Champ | Valeur |
|---|---|
| HTML avec devise | `{{amount_with_comma_separator}} €` |
| HTML sans devise | `{{amount_with_comma_separator}}` |
| E-mail avec devise | `{{amount_with_comma_separator}} € EUR` |
| E-mail sans devise | `{{amount_with_comma_separator}}` |

Tant que ce n'est pas fait, la page panier reste juste : elle passe par `money_without_currency`
puis ajoute son propre `&nbsp;€`. Mais le **checkout**, les **e-mails de commande** et tout écran
Shopify non thémé afficheront encore `€249,00`.

### Les badges de paiement : ce que la vérification a trouvé

La section panier lit `shop.enabled_payment_types` et n'affiche **que** ce que Shopify y met. Sondé
sur le thème d'aperçu le 02/09, la valeur rendue est :

```
CHDEBUG types=[] taille=0 nil=non
```

Un tableau **vide**, pas un nil. L'Admin API dit la même chose de son côté :
`shop.paymentSettings.supportedDigitalWallets` = `[]`. Deux sources indépendantes : **aucun moyen de
paiement n'est déclaré actif sur cette boutique.** Plan Basic, `setupRequired: false`, 0 commande.

Conséquence pour le panier : aucun badge ne s'affiche aujourd'hui, et c'est voulu. Le jour où les
paiements sont activés dans Paramètres → Paiements, les badges apparaissent seuls, sans retoucher la
section.

> [!danger] À arbitrer par Raji — les fiches produit, elles, affichent six badges en dur
> `ch-header`, `ch-fiche`, `ch-fiche-produit`, `ch-fiche-bundle`, `ch-fiche-griffoir`,
> `ch-fiche-mural` et `ch-fiche-piece` contiennent tous ce repli :
>
> ```liquid
> {% assign ch_pay = shop.enabled_payment_types %}
> {% if ch_pay.size == 0 %}
>   {% assign ch_pay = 'visa,master,apple_pay,google_pay,paypal,shopify_pay' | split: ',' %}
> {% endif %}
> ```
>
> La liste étant vide, **c'est toujours le repli qui s'affiche**. Le site annonce donc Visa,
> Mastercard, Apple Pay, Google Pay, PayPal et Shop Pay alors que Shopify n'en déclare aucun.
> C'est une affirmation invérifiable sur le paiement, donc un manquement au gate HALAL, et il est
> antérieur à cette passe. Deux issues : activer réellement les paiements, ou retirer le repli des
> sept sections. Je n'ai pas tranché à sa place.

### Incohérence corrigée au passage

L'ancienne page affichait « 3 » en titre et « 2 » sur la pastille du header : le titre comptait les
quantités, la pastille les lignes. La nouvelle section lit `cart.item_count` des deux côtés, et le
JS met à jour toutes les `.ch-cart-count` de la page d'un coup.

## 2026-09-12 — Trois couleurs de poteau de rechange, en DRAFT

Le poteau de rechange existe désormais en quatre fibres, celles que le fournisseur vend vraiment (relevé au § 25 de `Sourcing — tableau produits`). L'écrue est la fiche d'origine, les trois autres ont été créées ce jour.

| Fiche | Handle | Statut |
|---|---|---|
| Écru | `poteau-sisal-de-rechange` | ACTIVE, inchangée |
| Vert | `poteau-sisal-de-rechange-vert` | DRAFT |
| Brun | `poteau-sisal-de-rechange-brun` | DRAFT |
| Jute | `poteau-jute-de-rechange` | DRAFT |

- [ ] **Basculer les 3 couleurs en ACTIVE.** La rangée de pastilles couleur est déjà en ligne dans `sections/ch-fiche-produit.liquid`, mais elle ne rend que si au moins deux couleurs sont disponibles sur le storefront. La bascule suffit à la faire apparaître sur les quatre fiches, **zéro edit de thème**. Même mécanique que les formules de bundle.
- [ ] **Trancher la longueur.** Le fournisseur vend le poteau en 10, 20, 30, 40 et 50 cm, toutes en Ø 6,5. Les quatre fiches n'annoncent aucune longueur et disent « prévu pour Le Massif ». Seule la commande test donnera la longueur réellement montée sur cet arbre. Rien ne se publie avant, et aucune cote ne s'invente.

Prix identiques sur les quatre : 14,90 à l'unité, 27,90 le lot de 2, 49,90 le lot de 4. Le coût source est le même, 5,39 €.

**Le jute n'est pas du sisal.** Le fournisseur le range parmi ses couleurs, à tort : c'est une autre fibre, au toron plus gros. Sa fiche le dit dans son titre, son H1, son SEO et ses matières. Ne pas « harmoniser » ces textes en écrivant sisal partout, ce serait une description non vraie.

## Herbe à chat séchée : sachet ou pot ?

Relevé le 2026-09-18 en refaisant la revue des photos d'avis. Les 22 photos d'acheteurs de cette annonce montrent toutes un **pot en plastique** avec une étiquette de marque. La fiche vend un **sachet kraft**, et son packshot montre un sachet kraft.

Aucune photo d'acheteur n'est donc affichable sur cette fiche, et c'est le moindre problème : si le fournisseur expédie un pot, la fiche décrit un article qu'il ne livre pas.

- [ ] **Trancher.** Soit le mapping DSERS pointe la mauvaise annonce, soit le packshot ne montre pas ce qui est expédié. La commande test répond, rien ne se décide avant.
- [ ] Une fois tranché : corriger le packshot ou le mapping, puis relancer `avis_photos_plus.py herbe-a-chat-sechee` pour reconstituer des photos d'avis.

Référence fournisseur actuelle : `1005007306677428`. Le poids annoncé sur les photos est de 20 g.
