---
type: checklist
title: Build : reste manuel (store vzfbgt-k0)
niche: arbre-a-chat
updated: 2026-08-30
tags: [ecom, build, shopify, manuel, arbre-a-chat]
---

# 🔧 Build : ce qui reste à la main de Raji

> Store `vzfbgt-k0.myshopify.com`, build du 29/08 au soir. Tout le reste est fait par API et vérifié au navigateur.
> Rien ne passe live ici : c'est la liste des gestes que l'API ne couvre pas, plus les ⛔ du BRIEF.

## 🔴 Urgent, avant toute autre chose

- [ ] **Réactiver le mot de passe du storefront** : Admin → Boutique en ligne → Préférences → protection par mot de passe. Il était actif à la connexion, il est retombé à `false` pendant la session (aucune mutation API n'existe pour le rétablir). Les produits sont en DRAFT donc rien n'est achetable, mais le thème et les pages sont visibles publiquement tant que ce n'est pas recoché.

## 🟠 Gestes admin (l'API ne les couvre pas)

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

## ⚡ État exceptionnel du 29/08 : Le Massif est ACTIVE avant SHIP GATE

Sur instruction explicite de Raji (« je veux voir la page produit, rends-la active »), `Le Massif` est passé ACTIVE et publié Online Store le 29/08 au soir, AVANT le SHIP GATE et sans mot de passe storefront : la fiche est publiquement achetable en apparence (trial sans paiements configurés, aucun encaissement possible). Les bundles restent DRAFT et leurs formules sont inertes sur la fiche (liste LIVE dans le JS de `ch-fiche`, à étendre à la bascule des bundles). **Le SHIP GATE 5/5 reste dû avant tout lancement réel**, et repasser le produit en DRAFT est un `bulk-update-product-status` d'une ligne si besoin.

## ⛔ Conditions du BRIEF encore ouvertes (bloquantes avant live, pas avant build)

- [ ] **Prix non figé** : 279/299/309 € sont les valeurs maquette ; le white-label Aiwang et le coût réel du griffoir (40,19 € relevé, loin des ~13 € budgétés : le Bundle Salon à 299 € serait sous l'eau) peuvent les faire bouger.
- [ ] **Garantie « satisfait ou remboursé 30 jours »** affichée sur la fiche : ⛔ soutenable au plancher, à chiffrer avec la commande test.
- [ ] **Commande test** : elle seule donne le délai publiable et transforme les astérisques de la fiche en chiffres constatés.
- [x] **Guide « 7 premiers jours »** : le contenu existe (maquette v3), page `/pages/guide-7-premiers-jours` construite, rangée OFFERT restaurée dans la buybox. Reste l'envoi avec la commande (email post-achat) et le PDF si voulu. **Gabarit d'empreinte** : toujours inexistant, toujours retiré (y compris la promesse dans le guide, réécrite).

## 📄 Ce qui est construit (contrôlé au navigateur, desktop + mobile)

Thème Horizon + 6 sections maquette (`ch-accueil`, `ch-fiche`, `ch-collection`, `ch-guide`, `ch-histoire`, `ch-footer`) : accueil, fiche Le Massif (galerie 12 slides, formules cliquables, ajout panier réel), collection arbres-a-chat, guide Maine Coon, notre histoire, footer 4 colonnes. 3 produits DRAFT, 4 collections publiées, 11 pages, menus, livraison France offerte 0 €. Pipeline de génération : `build-theme/` (la maquette fait foi, jamais d'édition à la main des sections). **Depuis le 30/08 la référence est l'artifact `70276f14`** (copie source dans `build-theme/maquette-src/`) : MegaMenu et MobileMenu dessinés, header custom `ch-header` à la place du header Horizon (le drawer panier Horizon ne s'ouvre plus depuis l'icône : elle mène à la page /cart, stylée).
**Hors maquette, assumé** : fiches des 2 bundles = gabarit Horizon par défaut · panier = drawer Horizon restylé, pas le drawer dessiné · **méga-menu** = navigation imbriquée du blueprint 24/08 (Arbres à chat, Griffoirs, Aide) rendue par Horizon en cartes collections centrées ; les cartes PRODUIT du méga-menu ne peuvent pas rendre tant que les produits sont DRAFT, elles apparaîtront à la bascule ACTIVE.
**Purgé du rendu (gate/GMC)** : avis 876/4,9 et témoignages inventés · compteurs · tous les prix barrés et ÉCONOMISEZ · « 2 à 9 jours » et tout délai chiffré · tableau comparatif · blocs vidéo · promesses des 2 PDF · specs non relevées (165 cm, Ø 12, 20 kg, 18 kg remplacées par les données AMT0279BG : 144-180 cm, colis 88,5 × 47 × 29, 22,2 kg, niche 53 × 30 à reconfirmer).

## 🔁 Dérive maquette du 30/08 (audit boutons/mobile)

Sur demande de Raji (audit « tous les boutons doivent fonctionner »), 3 sections ont été **éditées à la main puis poussées** (`ch-fiche`, `ch-accueil`, `ch-collection`) : la maquette ne fait plus foi sur ces points tant qu'elle n'est pas resynchronisée. Corrigé : onglets fiche « Informations / Matières / Livraison » rendus fonctionnels (3 panneaux, desktop + mobile) · galerie mobile fiche transformée en rail défilable au doigt (scroll-snap, compteur synchronisé) et voile sombre retiré de l'image · accordéons : outline noir au tap supprimé, chevrons/+ qui pivotent, 3 accordéons morts du bloc mobile convertis en vrais `<details>`, bug `display:flex` sur `<details>` desktop réparé · CTA hero mobile accueil « Je découvre Le Massif » (div cassé avec `</a>` orphelin) devenu un vrai lien · image de la carte Le Massif cliquable sur accueil et collection, desktop + mobile.

Restent morts (vus à l'audit, non corrigés) : newsletter accueil (champ email + « S'inscrire » factices, desktop et mobile) · page 404 sans aucun lien de sortie · pill « Pièces » de la collection mobile en `<span>` sans lien · filtres collection « Tous » et « Sur pied » qui pointent la même collection.

## 📋 Séquence GMC (rappel, cerveau 01 § 2)

Ne démarre qu'après : entité remplie + domaine + commande test + live. Ordre : pages complètes → **14 j d'incubation SEO** → compte GMC → domaine revendiqué → paramètres livraison identiques au site **au mot près** → flux (app tierce, titre SEO ≠ titre fiche) → approbation (**48-72 h premier envoi**) → 48 h → compte Ads → 24 h → campagne. Fiches gratuites à activer dès l'approbation.
