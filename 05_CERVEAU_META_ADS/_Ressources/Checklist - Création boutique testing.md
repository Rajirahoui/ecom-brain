---
type: recette
title: Checklist — Création de la boutique de testing (méthode Qamar v2)
created: 2026-07-20
updated: 2026-11-03
tags: [boutique, shopify, testing, qamar-v2]
sources: [[2026-11-03-qamar-v2-boutique]]
---

# Checklist — Boutique de testing (Qamar **v2**, nov. 2026)

> Remplace la checklist v1 (archivée : [[05_CERVEAU_META_ADS/_Archives/Checklist - Création boutique testing v1 (archive 2026-07)]]). Source : module 4 v2, vidéos 033-041 → wiki [[2026-11-03-qamar-v2-boutique]].
> **Principe v2** : reproduire la page du concurrent validé **section par section avec l'IA** (Horizon natif + blocs/sections Liquid générés), régénérer ses visuels à sa marque. **2 jours, 3 maxi** [033 02:14] ; le site lui-même ~1 h une fois la méthode en main [036 28:34].
> ⚖️ = point où la consigne v2 crée un risque juridique ou Meta : la consigne est documentée, la version conforme est indiquée. L'utilisateur tranche.

## Phase 0 — Outils
1. **Chrome** + extensions **FireShot** (capture page entière en PDF), **Alibaba Lens** (coût usine, sourçabilité), **TrendTrack** (Magic Tools : polices, pipette couleurs, téléchargement d'images) [035 01:54-02:31].
2. Un abonnement IA (ChatGPT Plus ~20 €, Claude ou Gemini — Gemini gratuit 12 mois pour les étudiants, Nano Banana Pro inclus). **Une seule conversation par marque** pour tout le projet [035 04:59].

## Phase 1 — Ouverture
3. **Nom** généraliste (réutilisable pour toutes les niches) : prompt « … donne-moi 20 possibilités de noms que tu n'as pas l'habitude de donner à tout le monde » ; éviter les noms d'IA (Velora, Novara, Lumora) [034 02:17].
4. **Email** : contact.marque@gmail.com (ou préfixe get/hello/shop-) ; **Zoho** pour une adresse pro qui évite les spams [034 04:16].
5. **Shopify** : offre partenaire **1 €/mois pendant 3 mois** (+ 3 jours d'essai), forfait **Basic** ; monter « quand vous aurez une équipe » [034 08:47-10:18].
6. **Thème Horizon** (défaut Shopify, aucun import) [034 11:33].
7. **Domaine .com** (jamais .fr) via Shopify, ~14 € ; préfixe si pris (ex. shop-marque.com) [034 13:33-15:50].

## Phase 2 — Identité et visuels
8. **Logo** par IA : nom seul, fond transparent, **Montserrat Bold / Extra Bold**, noir [035 05:04]. Taille 85 mobile / 100 desktop [036 13:37].
9. **Couleurs du concurrent** (pipette TrendTrack), palette alignée sur la couleur du produit [035 06:39]. **Typo** : Montserrat Regular (corps), Extra Bold (titres), titre de fiche Bold [036 09:21-23:46].
10. **Images** : reference sheet du produit (prompt « génère un reference sheet du produit sous tous ses angles, isole-le et adapte-le à ma marque ») puis **Google Flow** (Nano Banana Pro, **1:1**, prompt en anglais « translate all these images to French, adapted to my brand », lots de 20) ; changer l'angle caméra ; même ordre que le concurrent ; relire l'orthographe [035 08:59-13:27] [037 09:22-10:25].
    ⚖️ Régénérer « légèrement » les photos d'un concurrent reste une œuvre dérivée (DMCA → fermeture Shopify possible, cf [[contenu-original-meta]]) ; un packaging à notre logo alors que le produit livré est générique = image non conforme au produit (pratique trompeuse). Version prudente : partir des photos **fournisseur** et de son propre reference sheet.

## Phase 3 — Fiche produit
11. Titre « Marque™ + bénéfice », statut Actif, catégorie = usage [035 12:31].
12. **Prix ≥ x3,5** le coût usine (Alibaba Lens) et **≥ 24,99 €**, autour du prix du concurrent [035 13:53-14:35]. Demander à l'agent la meilleure des 3 qualités.
13. Prix barré « cohérent » (ex. 34,99 → 24,99) [035 15:48]. ⚖️ Le prix de référence d'une réduction = prix le plus bas pratiqué sur les 30 derniers jours (C. conso L112-1-1) : un prix barré jamais pratiqué est illégal.
14. Stock suivi, 10 000-100 000 [035 16:57]. Menu : retirer « Catalogue », ajouter le produit [035 18:28].

## Phase 4 — Page produit (Horizon, mobile d'abord)
15. **Cadrage IA** : PDF FireShot de la page concurrent **et** de la page fournisseur (pour repérer les mensonges du concurrent) ; prompt rôle expert web + marketing → « reproduire les sections et blocs Liquid de mon concurrent… » → faire confirmer [036 03:25-07:24]. Si l'IA détecte un mensonge : autre concurrent honnête, ou angle véridique.
16. **Galerie** : carrousel, chevrons, vignettes en bas taille max, bordure 8 [036 20:44-22:27].
17. **Blocs** (colonne produit) : capture du bloc concurrent → « donne-moi le code bloc Liquid Shopify qui reproduit ce bloc » → Ajouter un bloc > **Liquid personnalisé** ; reformuler en gardant le message. Ordre démontré : note + avis au-dessus du titre, bénéfices sous le titre [036 26:14-29:34].
18. **Sections** (corps) : captures desktop + mobile → prompt « même code, responsive, carrousel sur mobile, `{% schema %}` avec `presets`, aucune erreur, modifiable comme une section Shopify, thème Horizon, en français » → Modifier le code > `sections/nom.liquid` → Ajouter une section [036 30:30-35:54]. Une section est réutilisable d'une boutique à l'autre ; un bloc Liquid personnalisé n'est pas exporté avec le thème.
19. **Bundle** : **Rapi Bundle** (gratuit jusqu'à 100 € de commandes/mois ; QAMAR20 -20 %), template Prestige, couleurs du concurrent, **3 paliers comme le concurrent** en prix fixes, prix finissant par 5 ou 9 (ex. 24,99 / 44,99 / 59,99), **pas d'abonnement en testing**, offre visible « en un scroll » [039]. ⚖️ prix barrés du bundle : même règle des 30 jours ; compteur de visiteurs seulement s'il est réel.
20. Contrôle : vrai domaine, émulation mobile (iPhone 16/17) **et** desktop [036 36:50] [037 00:49]. Page d'accueil en dernier, calquée sur le concurrent.

## Phase 5 — Avis
21. **Judge.me** gratuit, widget activé, **sample data → real data** [038 01:41].
22. Méthode v2 : captures d'avis AliExpress / Alibaba / Amazon (plusieurs fournisseurs) → ChatGPT remplit le **CSV d'exemple Judge.me** (product ID, email au hasard, textes adaptés à la marque, traduits) → Importer > Avis produits [038 03:19-09:15]. Demande d'avis automatique : **20 jours** (défaut 14) [038 10:20]. Remplacer par les avis de vrais clients dès le testing validé [038 03:36].
    ⚖️ Avis repris d'autres produits, réécrits et présentés comme ceux de la boutique = faux avis (C. conso L121-4, Omnibus) + obligation d'informer sur la vérification (L111-7-2). Version conforme : n'importer que des avis du **produit identique**, sans réécriture, avec la **mention de leur provenance** → [[avis-importes-et-conformite]]. Jamais d'avis « régénérés » (ex. changer le genre des clients [037 01:39]).

## Phase 6 — Finalisations
23. Tiroir panier + icônes de paiement sécurisé ; **pas d'upsell ni de cross-sell en testing** ; pas de section « vu dans les magazines » [037 03:46-04:08].
24. Retirer la recherche et les comptes clients. Menu : produit, **Suivre votre commande**, FAQ, Blog (Contact facultatif) [037 04:38].
25. **ParcelPanel** : langue FR, **mode Dropshipping désactivé** (sinon pas de suivi pendant la phase Chine), page de suivi ajoutée au menu [037 04:49-07:21].
26. **Image de réassurance en haut du checkout** (modèles Canva : garantie, livraison suivie…), centrée, taille max [037 12:25-14:22]. ⚖️ n'y mettre que des faits vrais (délai réel, pas de note fictive).
27. **Blog** : **2 articles** (3 max) générés en **HTML** dans la même conversation, rôle expert SEO, sources vérifiables (à vérifier une par une), responsive ; extrait = méta-description. **FAQ** générée en HTML [040]. ⚖️ produit à visée santé : pas d'allégation thérapeutique.
28. **Bandeau cookies** : la v2 annonce sa suppression [037 11:59]. ⚖️ **À NE PAS FAIRE** dans l'UE avec un Pixel Meta : consentement préalable obligatoire (ePrivacy, art. 82 loi Informatique et Libertés, conditions Meta Business Tools). Le cerveau garde le bandeau.

## Phase 7 — Paiement, marchés, livraison, pages légales (v2 : vidéo annoncée, pas encore publiée)
En attendant, appliquer la checklist v1 (archive, phases 5-6) : livraison **0 € en testing**, Shopify Payments + Stripe, **PayPal retiré en testing**, délais réels annoncés partout (6-10 jours ouvrés), SAV lu 1×/jour ([[litiges-processeurs-de-paiement]]), 3 pages légales générées (confidentialité, remboursement, CGV) + mentions légales, tester tous les boutons. La v2 ajoute : éviter l'affichage « épuisé » via les marchés [037].

## Phase 8 — Sourcing et commandes
29. **Démarrage : AliExpress + DSers.** AliExpress : tri par commandes, vendeur **Choice** (Alibaba : vérifié), photos du packaging + échantillon [041 04:43].
30. **DSers** (essai 14 jours) : mapping manuel par pays de livraison, vendeur au plus d'avis, « Place order » puis paiement [041 05:37-11:00].
31. **Agent dès 10 commandes/jour** : WhatsApp, lien page produit + lien fournisseur → devis 1-4 pièces par marché ; **COGS = produit + fret (poids et volume)** ; faire préciser la **taxe UE de 3 €** par colis ; écrire avant 13 h (heure FR), réponse 24-48 h, relance après 48-72 h [041 00:55-03:57].
