# 📖 PLAYBOOK — Méthode opérationnelle (Meta Ads)

> **Méthode en vigueur : formation Qamar Ecom v2** (bascule du 2026-11-03, décision utilisateur : « la v2 remplace la stratégie et prend le dessus sur l'ancienne, sans tuer la data »).
> - **[v2]** = étape réécrite d'après la v2 (fait foi). **[v1 conservé]** = la v2 n'a rien changé (vidéos identiques) ou ne couvre pas encore le sujet.
> - Ancienne méthode intacte : [[05_CERVEAU_META_ADS/_Archives/📖 PLAYBOOK v1 (archive 2026-07)]]. Sources v2 : `raw/formation-qamar-ecom-v2/00-SOMMAIRE.md`.
> - ⚖️ = la consigne v2 crée un risque juridique ou Meta ; la version conforme est indiquée, **l'utilisateur tranche**.
> - Le PLAYBOOK reste vivant : chaque campagne réelle l'affine.

---

## Étape 0.0 — Recherche de produit [v2]
> Wiki : [[2026-11-03-qamar-v2-recherche-produit]] · [[early-market]] · [[proof-market]] · [[angle-switch]] · [[seasonal-launch]] · [[product-tracker]] · [[criteres-produit-winner]].

1. **Setup** : TrendTrack **Pro** (QAMAR20 -20 % × 3 mois) + extension TrendTrack (donne la **date de création du produit**) ; SimilarWeb seulement pour les sites non-Shopify ; [[product-tracker]] de la web app.
2. **Pays de recherche** (Visitor's Country) : US, UK, CA, AU, DE, FR, **NL**. Exclus : Inde, Pakistan, Asie, Afrique, Brésil. On cherche là pour lancer **dans un pays où le produit n'est pas encore lancé**.
3. **Choisir la stratégie** (TrendTrack Explorer) — débutant : Early + Proof en mix.
   **🎯 Décision utilisateur (2026-11-03) : il est débutant → on cherche TOUJOURS en Early Market.** Proof, Angle Switch et Seasonal seulement s'il le demande. Le Product Tracker (étapes 6 et 8) est **facultatif** : la liste, avec les mêmes colonnes et le score /10, est tenue dans `Campagnes/_Recherche-produit/`, et on ne recopie le top dans le Tracker que s'il veut l'avis du coach. **Sourcing / marge x3 : c'est l'utilisateur qui le fait**, car le coût dépend du marché où il vend. On peut noter un prix AliExpress indicatif, mais **aucune niche n'est écartée ni pénalisée pour la marge** (le critère x3 des étapes 4 et 7 ne sert pas au tri). **Mise à jour 2026-11-04 : le 1er shop se lance en FRANCE** → verdict de concurrence FR décisif (étape 0.1-6) ; un produit à FR fermé est noté « autre pays, plus tard ». **À partir de la recherche suivante, le sourcing est vérifié** (AliExpress Choice, ≥ 4,5/4,8, ≥ 100 commandes, livraison France, marge x3 sur le prix du concurrent) et une marge < x3 est signalée dans le tableau. Toujours joindre les liens produits au classement.
   | Méthode | Mode | Âge du produit | Trafic | Ads actives |
   |---|---|---|---|---|
   | Early Market | Shops | < 2 mois (< 3 OK) | < 10 K (20 K max) | > 60 |
   | Proof Market | Shops | ≥ 4 mois (6-8) | 10-50 K | > 60 |
   | Angle Switch (≥ 50 K€ de CA) | Shops | boutique < 1 an | 50-300 K | > 120 (toutes pages Meta additionnées) |
   | Seasonal Launch | **Ads** | création = saison N-1, Last Seen +2 mois, **Days Running ≥ 25**, tri Reach | — | — |
   Astuce : retirer le filtre d'ads et **trier par « Ads »** ; regarder aussi 49-50 ads si la courbe monte ; commencer sous 500 ads. Filtrer large sur la date de boutique, puis **dater le produit** avec l'extension.
4. **Critères techniques (tous obligatoires)** : boutique de drop **partie de zéro** (pas de marque à 1-2 M de visites, pas de logo/stock/vraies vidéos) · ads actives au-dessus du seuil · **marge ≥ x3 sur les COGS** (produit + livraison ; x2-2,5 toléré au-dessus de 100 € avec livraison payante + upsell). Anti-scam : un concurrent qui vend sous x1,5 ne livre pas → écarter. Bonus (produit « brand ») : evergreen, TAM, problème réel, wow, valeur perçue, LTV. Produits de labo : pas au début.
5. **Vérifier chaque candidat dans l'Ads Library** : actives réelles · inactives **du produit** · **nombre d'ads actives > 1 mois** (tri « plus récentes ») · marché · lien enregistré **trié par impressions**. Trafic TrendTrack à multiplier par **10** (x5 s'il est élevé).
6. **Remplir le Product Tracker** (≥ 10 produits, idéalement 10-20) : nom · marché · actives · inactives · actives > 1 mois · date du produit · trafic · URL · lien Library · **score /10**.
   Ratio : 1/3 correct · 50/50 très bien · 100/50 excellent · 100/20 grosse opportunité · **0 inactive = ads supprimées → revérifier le lendemain**. Ads en chute (120 → 50) = mauvais signe.
7. **Top 3 (Early/Proof)** : le moins brandé → beaucoup d'ads > 1 mois et tendance stable/en hausse → meilleur ratio → **pas de mensonge** (avis Amazon, Trustpilot) → **sourçable AliExpress à ≥ x3** (vendeur Choice, ≥ 4,5 / 4,8, ≥ 100 commandes). Départage : Google Trends ; à égalité, le produit **brand long terme** ([[produit-cash-flow-vs-brand]]).
8. **Coach** : « Partager avec un coach » dans le Product Tracker avant **mardi 23h59** (correction le mercredi). Rouge = on arrête · orange (trop vu, trafic en baisse) = analyse approfondie ou Angle Switch · vert = analyse de marché.

## Étape 0.1 — Analyse de marché [v2]
> Wiki : [[2026-11-03-qamar-v2-analyse-concurrentielle]] · [[concurrence-par-marche]] · [[carte-des-marches-ecom]]. **Aucun lancement sans analyse de marché** (le cerveau tranche ainsi la phrase contraire de la vidéo 017).

1. **Disséquer la preuve** dans l'Ads Library, **toujours trié par impressions décroissantes** (piège : 20 ads « impression » mises en tête pour leurrer) : 1re ad active > 1 mois, format (native, vidéo, statique), pre-lander/advertorial, page produit, ordre des images, bénéfices.
2. **3-5 mots-clés** tirés de l'ad copy (+ quelques-uns à soi), traduits dès le départ (EN, FR, DE, NL, ES, SV…).
3. **Balayer marché par marché** : mots-clés anglais en tous pays puis pays exclusif ; langue nationale = le pays (FR = FR/BE/CH). Par annonceur : **direct ou indirect**, actives, inactives **du produit**, toutes ses pages, multi-pays. Dates : < 2 semaines = encore en test ; > 1 mois = validé. **Marché vide** = la pub en tête (tri impressions) n'a que quelques jours.
4. **TrendTrack en parallèle** : Explorer > Ads > Meta, tri **Launch Date** (Spend/Reach = Europe seulement) ; **Meta Analytics > Landing Page** = la LP qui reçoit le plus de trafic et d'ads. TikTok = bonus d'idées.
5. **Saisir** dans le Product Tracker (section « Analyse concurrentielle »).
6. **Verdict par pays cible** : **0 direct = GO** · 1-2 directs récents (< 1 mois) = GO · US 3-4 récents = GO · 1 direct installé depuis 2-3 mois qui scale = chercher un autre pays, sinon Angle Switch · beaucoup de lancements récents bien faits devenus inactifs = le marketing ne prend pas → changer · que des indirects = GO.
7. **Choisir le modèle** : « le concurrent **le plus récent** qui a réussi à rentrer dans le marché et scaler » ; répliquer **tout le funnel** (formats compris) avec **son propre texte et ses propres visuels**. ⚖️ Copier photos, textes d'advertorial et scripts = contrefaçon/parasitisme et retrait Meta ([[contenu-original-meta]]) ; une native ad / un advertorial doit être identifiable comme publicité.
8. **Marché** : débutant FR ou pays anglophones ; US jouable (CPM cher, conversion meilleure) ; Allemagne jouable si **6-10 jours ouvrés** affichés dès la confirmation ; produit US → Canada d'abord ; nordiques/CZ/PL après 4-5 testings ; Golfe = nouvelle piste. Budgets de test (coaching conservé) : ~200 € FR, ~400 € US.

## Étape 0.2 — Persona [v1 conservé]
> Vidéos v2 identiques à la v1. Wiki : [[persona-marketing]], [[stages-of-awareness]], [[objections-et-preuves]]. **Timebox ~1 h.**

1. Persona de départ = celui de **la preuve** (le concurrent validé).
2. Sites des 2 leaders en mobile : angle, awareness, bénéfices dans l'ordre (fonctionnel/émotionnel).
3. Leurs pubs (Ads Library actives) : angle, bénéfice, cible, awareness, hook, preuves.
4. Avis Amazon (5★ douleurs/bénéfices verbatim ; 1★ idées V2 ; 3-4★ manques). Reddit/forums (produit = product aware ; solution = solution aware).
5. Sortie : douleur → émotion → angle + objection → preuve → alimente créas (hooks des 3 variantes) et page produit. Pour l'Angle Switch : chercher la douleur forte dont personne ne parle sur Meta.
6. **Carte avatar complète : skill `carte-avatar`** (SOP de Samy Carter, coach Qamar, ajouté le 2026-12-01). Il déroule les points 1-5 en entier : 40 verbatims sourcés dont 10 en français, avatar principal à un seul désir, 4 à 8 sous-avatars avec 3 hooks chacun, carte des concurrents, sous-avatars libres notés sur 15. C'est l'outil de l'**Angle Switch** et du marché bouché ; il dépasse le timebox d'1 h. En **Early Market** et **Proof Market**, les créas restent la copie de la preuve ([[Règles du cerveau Meta]] § Leçons d'erreurs, règle 7) : la carte nourrit la page produit, ses hooks attendent un futur Angle Switch. Sortie : `Campagnes/<Produit>/<date> - Carte avatar.md`.

## Étape 0.3 — Boutique de testing [v2]
> Recette complète : [[05_CERVEAU_META_ADS/_Ressources/Checklist - Création boutique testing]] · wiki [[2026-11-03-qamar-v2-boutique]]. **2 jours, 3 maxi.**

Shopify Basic (offre 1 €/mois × 3 mois) · thème **Horizon** · domaine **.com** · nom généraliste · page produit **reproduite section par section par l'IA** (captures → blocs « Liquid personnalisé » et `sections/*.liquid`) · visuels régénérés (reference sheet + Google Flow, 1:1) · prix **≥ x3,5 le coût usine, ≥ 24,99 €** · **Rapi Bundle** 3 paliers (prix fixes en 5/9, pas d'abonnement) · **Judge.me** · **ParcelPanel** · image de réassurance au checkout · pas d'upsell en testing · 2 articles de blog HTML + FAQ · sourcing AliExpress + DSers, agent dès 10 commandes/jour (COGS = produit + fret ; taxe UE 3 €).
⚖️ Les 4 points à trancher (détail dans la checklist) : **bandeau cookies** (la v2 le supprime → illégal UE avec un Pixel : le cerveau le garde) · **avis importés réécrits sans mention d'origine** (faux avis → version conforme : produit identique, provenance mentionnée) · **prix barrés jamais pratiqués** (règle des 30 jours) · **visuels du concurrent régénérés** (DMCA). Paiements, marchés, livraison et pages légales : vidéo v2 pas encore publiée → phases v1.

## Étape 0 — Offre & gate budget (avant toute dépense)
1. Produit + offre (prix, bundle, angle principal) issus des Étapes 0.0 → 0.3.
2. **ROAS break-even au calculateur de la web app** (prix, COGS, **TVA**, Shopify, passerelle, frais ; + taxe UE 3 €/colis en France) → **CPA max** et BE. Grille : 1,3 top · 1,4-1,5 ça va · 1,5-1,6 élevé · ~2 trop haut (sauf concurrent qui scale à ce niveau). Noter dans [[05_CERVEAU_META_ADS/_Ressources/Constantes compte]].
3. 💸 **GATE BUDGET** : proposer le budget (testing v2 = **100 €/j**, ou 50 €/j si compte plafonné) → **OK explicite de l'utilisateur avec le montant**. Tout se crée en PAUSE.
4. Brief : [[05_CERVEAU_META_ADS/_Templates/Template - Brief Campagne]].

## Étape 1 — Fondations compte : warm-up 7 jours [v2]
> Wiki : [[compte-pub-restreint]], [[2026-11-03-qamar-v2-testing]]. SETUP détaillé (domaine, CAPI, événement test) : [[05_CERVEAU_META_ADS/_Ressources/SETUP - Compte & Accès]] (v1, toujours valable sur ce que la v2 ne traite pas).

1. **J1-J3** : chauffer un **ancien profil FB** (le sien), 5-10 min/jour.
2. **J4, tout le setup** : business.facebook.com · **2FA « Administrateurs uniquement »** (clé d'accès + Google Authenticator) · compte pub « [Boutique] Ad Account » (fuseau = lieu de vie, devise = celle de l'entreprise) · paiement · **2e admin** · page créée depuis le profil (nom de la boutique, bio longue, URL, email SAV, logo, couverture, **2 posts/jour ≥ 3 jours**) · pixel « [Boutique] Pixel » (accès total) · app Shopify Facebook & Instagram, **partage de données Maximum** · vérifier domaine + événement test (v1).
3. **J4-J6 : campagne d'interaction** 5 €/j (visites de la page, International sans SG/TW, image paysage + citation), dupliquée par vagues jusqu'à **20-25 pubs approuvées**, coupée après 3 jours.
4. **J7** : première campagne Ventes.
⚖️ Pas de compte FB d'un tiers piloté par soi, et **jamais d'achat de BM ou de compte pub** (la v2 le suggère en cas de blocage ; interdit par Meta) — en cas de blocage : compte d'agence **loué** ([[compte-agence-meta]]).

## Étape 2 — Créas [v1 conservé + ajustements v2]
> Modules 5.1/5.2 identiques en v2. Wiki : [[hook-body-cta]], [[iteration-100-pourcent]], [[creatives-ia]], [[algorithme-meta-creas]]. Recette : [[05_CERVEAU_META_ADS/_Ressources/Recette - Production et montage créas]].

1. **Partir de la preuve** : 3-5 créas gagnantes du concurrent (> 1 mois de diffusion), décomposées hook/body/plans/angle ; la preuve annule la théorie (formats, CTA). **Les images et les pubs dynamiques comptent autant que les vidéos** : garder la même proportion que la preuve (062 [27:41-27:53]) et annoncer à l'utilisateur toute créa écartée, avec sa raison (leçon du 14-11 : 17 images validées de Lekverk écartées sans le dire).
2. **Volume v2 au lancement : 8 créas de base minimum, chacune en 3 variantes** (vidéo : hook 0-3 s ou 3-10 s ; image : fond, titre ou promesse) = **24 pubs**. Hooks tirés du persona, en rapport avec le produit. **Créa copiée de la preuve** : on la reprend à l'identique et on traduit, gros texte compris ; ses variantes changent l'image (même style), pas le texte (064 [34:32-35:24], 060 [24:10-24:26]). Détail : [[creas-statiques]].
   **Vidéo copiée en Early Market ou Proof Market (réponse du coach à Raji, 2026-12-01)** : dans chaque ad set, on copie le funnel du concurrent et on fait comme lui. On ne découpe pas en 3 hooks de notre cru. Les 3 variantes de hook restent la règle des créas qu'on écrit soi-même (Angle Switch).
3. Structure [[hook-body-cta]] ; itérations majeures uniquement (angle, headline, prix), jamais cosmétiques.
4. Production : smartphone (mains + produit + voix off) ou pipeline IA ([[creatives-ia]] : mock-up Gemini → Higgsfield/Kling → voix → montage ; Google Flow pour les statiques).
5. **Ad copy et titre** : la v2 dit de reprendre ceux du concurrent traduits. ⚖️ Version conforme : **même structure et même angle, texte réécrit** ; pas de faux témoignage à la 1re personne ; pas d'exploitation de crises (guerre, pénurie) ; politiques Meta (pas d'avant/après, pas de supposition sur la santé ou les attributs du lecteur).
6. Nommage : `B00n – [Vidéo|Image] – [Type]`, pubs `n.1/n.2/n.3` ; un dossier par produit dans `Campagnes/`.

## Étape 3 — Structure de test & lancement [v2]
> Wiki : [[structure-testing-abo-cbo]], [[kpi-meta-seuils]], [[roas-breakeven]].

1. Préréglage de colonnes **« Qamar KPI »** (Diffusion · Nom de l'ad set · Budget · CPM · CTR · Hook rate 3 s · CPC · Coût/ATC · Coût/paiement initié · Coût/achat · ROAS · Valeur de conversion · Dépensé · Achats).
2. **1 campagne CBO, objectif Ventes, 100 €/j** (`CBO – Testing – [Produit]`) — compte plafonné : saisir 100 €, Meta bride à 50 €.
3. **8 ad sets broad** (jusqu'à 10). **À 50 €/j : 5 ad sets, une créa différente par ad set** (réponse du coach à Raji, 2026-12-01 ; elle passe avant la 059 v2 [06:48-07:16], qui gardait 8 ad sets même bridé à 50 €). Réglages communs : Maximiser les conversions, événement Achat, attribution standard, **démarrage le lendemain 00:00**, pays = France (jamais ville/région), 0 intérêt, nom de l'entreprise renseigné ; **1 créa × 3 variantes** par ad set (en Early ou Proof Market : l'ad set reprend la créa du concurrent comme lui la fait tourner, sans hooks ajoutés, coach 2026-12-01, voir Étape 2 point 2) ; un seul type (vidéo ou image) par ad set.
4. Pubs : page FB (sans Instagram en testing), format **Original**, **toutes les améliorations créatives désactivées**, refuser les « tests de statique », CTA « En savoir plus » vers un advertorial / « Acheter » sinon, URL = la page qui reproduit le funnel de la preuve.
5. **Tout en PAUSE** → récap (structure, budget, créas) → 💸 GATE BUDGET → OK utilisateur avec montant → l'utilisateur active. Consigner dans [[🗂️ DASHBOARD Meta]] + [[📜 Journal Meta]].
6. Itérations ultérieures **dans la même campagne** : nouvelles créas = nouveaux ad sets ; test de landing page = ad set des créas validées avec **moyenne quotidienne minimale 50 €/j**.

## Étape 4 — Lecture & décisions [v2]
> Wiki : [[arbre-decision-testing]], [[kpi-meta-seuils]]. **Le ROAS prime sur tout** ; le but du testing = une traction.

0. **Avant toute lecture (ordre de Raji, 26/11)** : relire les transcriptions mot pour mot, pas ce résumé : `raw/formation-qamar-ecom-v2/062` à `065`, `raw/formation-qamar-ecom/140` (trafic réel), `145`-`146` et les coachings d'analyse `147`-`153`. Chaque règle appliquée cite sa vidéo et son minutage ; nos idées hors formation sont marquées comme telles.
1. **Quand** : ≥ **100 € dépensés sur la CBO** (1 jour à 100 €/j, 2 jours à 50 €/j). Ne juger que les ad sets à **≥ 30-50 € ou ≥ 1× panier moyen** ; ne jamais toucher un ad set qui ne dépense pas ; lire sur 3 jours si la dépense est lente. Jamais de décision émotionnelle.
2. **≥ 1 vente** → laisser jusqu'à **2× panier moyen** dépensés → rentable depuis le début : **monter la CBO** · rentable le dernier jour : +1 j · non rentable ou 0 vente : **« dernière chance »** (couper les pubs à forte dépense et mauvais ROAS, garder 1 j les rentables) puis couper l'ad set.
3. **0 vente** → coût/ATC ≤ panier ÷ 3 : +1 j en cherchant un bug · pas d'ATC + **CPC mauvais : couper** (dès 24 h si catastrophique) · CPC bon (FR < 1 €) : +1 j (US : jusqu'à 5-7 j).
4. **Repères** (FR / UK / US) : CPM < 20 € / < 30 € / < 80 $ (signal de pénalité seulement) · hook rate > 25 % · CTR > 1,8 % · CPC < 0,80 € (< 1 € ne pas couper) / < 1,3 € / < 2,5 $ · coût/ATC ≤ panier ÷ 3 · CPA ≤ CPA max · ROAS > BE.
5. **Fuites du funnel** : mauvais CPC → créas · mauvais coût/ATC → pub, landing, offre (valeur perçue, cadeaux, trust) · ATC sans vente → **bug d'abord** (livraison, bundle), puis confiance, puis **pre-lander** · tout bien fait sans résultat → concurrence sur ce pays : changer de pays ou faire un Angle Switch avant de changer de produit.
⚖️ « 14 jours satisfait ou remboursé » = droit légal de rétractation, pas un argument : proposer une vraie garantie étendue (ex. 30 jours) si l'on veut un levier de trust.

## Étape 5 — Scaling [v2 pour le déclenchement · v1 conservé pour la suite]
> Le module Scaling v2 est verrouillé sur le compte (à relever dès qu'il s'ouvre). Wiki : [[arbre-decision-scaling]].

1. **Déclencheur v2** : ad set **rentable sur 3 jours** (ou depuis le début) → monter **la CBO de testing elle-même** : **+20 %, +40 %, parfois +100 %**. Ne pas couper les ad sets peu servis. Le seuil v1 « 7-8 ventes » n'est plus utilisé.
2. **Suite [v1]** : boucle de budget selon le ROAS (sous BE → ÷ 2 ; > 1,5× BE → +20 % ; ≥ 2× BE → +40-50 %), testing perpétuel de nouvelles créas, extension d'audience, scaling horizontal sur d'autres marchés ([[cross-market-duplication]]), optimiser la marge et pas le CA ; prérequis : SAV opérationnel, emails de panier abandonné ([[email-marketing-flows]]).
3. Toute hausse de budget passe par le 💸 GATE BUDGET (OK utilisateur avec le montant).

## Étape 6 — Capitalisation (après chaque session)
- MAJ [[🗂️ DASHBOARD Meta]] (état + prochaine action) + [[📜 Journal Meta]].
- Enseignement durable → **wiki** (`/ingest`, `/save`). Recette prouvée → `_Ressources/`. Méthode affinée → **ce PLAYBOOK**.
- Nouvelles vidéos Qamar v2 (vidéos manquantes, phase Scaling, lives) → [[05_CERVEAU_META_ADS/_Ressources/Recette - Transcription formation Qamar v2]], puis ingest différentiel et MAJ des étapes concernées.
