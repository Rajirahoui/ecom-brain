---
type: methode
title: Structures de campagnes Google — Search, Shopping, Performance Max
cerveau: INTENTION
updated: 2026-09-17
tags: [google-ads, merchant-center, performance-max, consent-mode]
---

# 🎯 Structures de campagnes Google (Search · Shopping · PMax)

> [!abstract] Mission
> Acheter la demande **déjà formulée**, sans la payer deux fois et sans mentir dans une annonce. Ce fichier couvre le choix de format, l'arborescence de compte, la correspondance des mots-clés, le flux Merchant Center, le budget de test, la mesure sous consentement et la rédaction conforme.
>
> **Entrées** — la carte de mots-clés (colonnes intention et page cible) de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO|Mots-clés SEO & GEO]] · le catalogue avec prix TTC, disponibilité et délais **réels** · l'offre validée · les pages légales complètes.
> **Sortie** — `Niches/<niche>/Google Ads — Structure compte.md` : arborescence, listes de négatifs, flux Merchant validé, plan de mesure, règles de décision écrites **avant** le lancement.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!danger] Préalable bloquant
> On n'allume aucune campagne avant deux conditions : le store a passé le SHIP GATE (étape 8 du PLAYBOOK), **et** la mesure est installée et vérifiée par une commande test. Payer du trafic vers une page non validée et non mesurée, c'est brûler le budget deux fois : une fois en clics, une fois en apprentissage impossible.

---

## 0. Préalables — ouvrir le compte de la régie, et le garder

Le compte marchand est détaillé sur huit étapes bloquantes dans [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit|Google Merchant Center]] ; le compte de la régie, lui, n'était décrit nulle part. Il l'est ici, et pour la même raison qu'en face : ce n'est pas un formulaire, c'est une dépendance.

| Point | Ce qu'on fait | Ce qui se paie si on l'expédie |
|---|---|---|
| **Validation de l'annonceur** | la faire dès l'ouverture, sans attendre d'en avoir besoin | diffusion suspendue au pire moment, avec un délai de traitement subi |
| **Informations d'entreprise** | exactes et identiques à l'identité de l'éditeur (`00_CERVEAU_MERE/01_Constantes_Operateur.md` § 1) et au compte marchand | incohérence entre les comptes = signal de fraude, comme côté marchand |
| **Moyens de paiement** | en enregistrer **plusieurs**, dont au moins une carte bancaire physique | un rejet de paiement coupe la diffusion sans préavis, et un seul moyen enregistré n'a pas de relève |
| **Onglet des recommandations** | ne pas le suivre par défaut, et jamais au lancement | il propose l'élargissement et l'automatisation, c'est-à-dire l'inverse de ce que le § 2 construit |

Les écrans de l'interface où se posent réellement les réglages du § 3, et qu'il faut savoir nommer avant d'y chercher quelque chose : le **rapport de termes de recherche** (ce qui a effectivement été acheté), la **bibliothèque partagée** (où vivent les listes d'exclusion de niveau compte), les **rapports** (les colonnes qu'on active pour décider), et les **insights**, qui se lisent sans jamais s'appliquer sans arbitrage.

> [!check] Décision du 2026-08-15 — l'ouverture du compte de la régie devient une étape de build, au même titre que celle du compte marchand
> Ce fichier détaillait le compte marchand sur huit étapes bloquantes et n'avait rien sur celui de la régie, comme si en ouvrir un était un formulaire. Les quatre points du tableau ci-dessus deviennent une étape à part entière du build, à passer pendant les étapes 6-7 du pipeline et non le jour du lancement. Le motif est le même que celui qui gouverne déjà nos plateformes publicitaires dans `00_CERVEAU_MERE/01_Constantes_Operateur.md` § 2 bis, transposé à la régie : un compte bloqué se récupère, l'opération est longue, et l'acquisition payante est à l'arrêt pendant ce temps — donc on prépare la panne au lieu de l'espérer absente. Deux exigences en découlent et se vérifient avant la première diffusion : **plusieurs moyens de paiement enregistrés**, dont au moins un qui ne soit pas une carte virtuelle, et **des informations d'entreprise identiques** entre la régie, le compte marchand et le site — un écart entre les trois est le même signal de fraude que celui déjà refusé côté marchand. Ce que le vault refuse par ailleurs : suivre l'onglet des recommandations de la régie, qui pousse l'élargissement et l'automatisation que les § 2 et § 3 de ce fichier sont là pour contenir. Élément à ne jamais budgéter : un crédit d'ouverture peut être proposé à la création ; son montant et sa condition varient par pays et par période, et il ne compte pas dans un plan de trésorerie tant qu'il n'a pas été constaté sur le compte. Sources et divergences : `wiki/entities/Google Ads`.

## 1. Search, Shopping ou Performance Max

| Format | Ce qui le déclenche | Ce qui s'affiche | À utiliser quand | À éviter quand |
|---|---|---|---|---|
| **Search** | un mot-clé | annonce texte | la requête existe et qualifie ; on veut du contrôle fin ; défense de la marque | catalogue très large et requêtes trop génériques : le coût par clic devient ingérable |
| **Shopping standard** | requête + flux produit | image, prix, marchand | produit visuel, prix tenable, flux propre ; on veut garder la main sur les requêtes et les enchères | flux non conforme ; marge trop faible pour absorber le coût par clic |
| **Performance Max** | signaux automatisés, tous les inventaires | Search, Shopping, Display, YouTube, Discover, Gmail | on a déjà un historique de conversions et un flux propre ; on accepte de perdre la visibilité sur le placement | store neuf sans conversions : l'algorithme apprend sur du bruit et le diagnostic devient impossible |
| **Demand Gen** | audiences, pas requêtes | créas visuelles | relève de la logique d'**interruption** : ce n'est pas ce cerveau | — |

**Ordre de déploiement pour un store neuf FR :**

1. **Search Marque** (défense, budget faible) + **Shopping standard** sur le catalogue → on apprend quelles requêtes convertissent réellement, avec des données lisibles.
2. **Search Générique** sur les requêtes transactionnelles identifiées dans la carte de mots-clés, une fois que les termes de recherche du Shopping ont confirmé lesquelles valent la peine.
3. **Performance Max** seulement une fois qu'il existe un historique de conversions propre et un flux sans erreur.

> [!check] Décision du 2026-08-27 — le séquencement reçoit ses chiffres (refonte La Meute, branche Ads)
> L'ordre ci-dessus était qualitatif ; la source le chiffre, et les nombres sont compatibles avec ce qui est écrit : **Shopping = 80 % du budget** au lancement · **Search acquisition = 20 %**, structurée **par collection** — la chaîne mots-clés → collections du méga-menu → campagnes Search est continue, un groupe par collection · **branding seulement quand la marque a son propre volume de recherche** (avant, il n'y a rien à défendre) · **Performance Max seulement quand le taux d'impression Search atteint 80-95 %** — c'est le premier seuil chiffré de bascule du vault, il précise « un historique de conversions propre » sans le remplacer : les deux conditions se cumulent. Valeurs de la source, à recalibrer sur nos données dès qu'une niche aura tourné. Sources et divergences : `wiki/concepts/Campagne Search`, `wiki/concepts/Campagne Shopping`.

Raison de fond, qui vaut au-delà de la qualité de l'apprentissage : Shopping standard **rend l'arbitrage possible**, Performance Max le retire. Couper une référence, baisser une enchère ou isoler un gagnant — les trois gestes de [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe|Pilotage enchères & coupe]] — supposent tous une campagne où l'on décide encore. Aucun seuil de bascule n'est chiffré, ni en volume, ni en durée, ni en dépense : le critère reste « un historique de conversions propre », et il le reste tant que personne n'a mesuré autre chose.

> [!warning] PMax cannibalise
> Performance Max peut servir les requêtes de marque et récolter des ventes déjà acquises par ailleurs (SEO, retour direct, notoriété créée par les campagnes d'interruption). Son ROAS paraît alors excellent sans qu'aucune vente nouvelle n'ait été créée. Si PMax tourne en même temps qu'une campagne Search Marque, **exclure la marque de PMax** et juger la performance sur le chiffre d'affaires **total** Shopify, pas sur le tableau de la plateforme.

## 2. Arborescence de compte

```
Compte
├── Search — MARQUE                    budget faible · exact + expression · défense
├── Search — GÉNÉRIQUE                 1 groupe = 1 intention = 1 page de destination
│   ├── Groupe: <intention A>          5-15 mots-clés proches → /collections/<slug>
│   └── Groupe: <intention B>          5-15 mots-clés proches → /products/<slug>
├── Shopping — STANDARD                subdivision par marge, pas seulement par catégorie
│   ├── Groupe de produits: forte marge / best-sellers    enchère haute
│   └── Groupe de produits: reste du catalogue            enchère basse
└── Performance Max — <catégorie>      plus tard · 1 groupe d'éléments par thème réel
```

| Principe | Raison |
|---|---|
| **Une campagne = un budget = une décision** | mélanger marque et générique dans une même campagne laisse la marque, moins chère, absorber le budget et masquer la vraie performance du générique |
| **Un groupe d'annonces = une intention = une page** | si deux mots-clés méritent deux pages différentes, ce sont deux groupes. Une page de destination mal alignée détruit le taux de conversion avant même le copy |
| **Segmenter par marge** | le pilotage se fait sur la marge, pas sur le chiffre d'affaires : un ROAS élevé sur un produit à faible marge peut détruire le résultat |
| **Séparer par zone si les frais/délais diffèrent** | France et reste UE n'ont ni les mêmes coûts de livraison ni les mêmes délais annoncés — donc pas la même rentabilité |
| **Peu de campagnes au démarrage** | un compte fragmenté disperse les conversions et allonge l'apprentissage |

## 3. Correspondance des mots-clés et exclusions

| Correspondance | Syntaxe | Portée réelle | Usage pour un store neuf |
|---|---|---|---|
| Exact | `[mot clé]` | requêtes de même **sens**, pas seulement la formulation littérale | cœur transactionnel + marque |
| Expression | `"mot clé"` | requêtes contenant ce sens | extension contrôlée, après validation des termes de recherche |
| Large | `mot clé` | large, dépend des signaux du compte | uniquement avec un budget de découverte séparé, des négatifs serrés et une relecture hebdomadaire du rapport de termes de recherche |

> [!warning] L'exact n'est plus littéral
> Les correspondances se sont assouplies au fil des années : un mot-clé exact déclenche des requêtes jugées de même sens. **Le rapport de termes de recherche est la seule vérité** sur ce qui a été acheté. Le relire chaque semaine au démarrage, sans exception : c'est là que le budget fuit.

Familles de mots-clés à exclure, à construire dès le premier jour :

| Famille | Exemples de termes | Pourquoi |
|---|---|---|
| Gratuité | gratuit, gratuitement, télécharger, PDF | aucune intention d'achat |
| Occasion / DIY | occasion, d'occasion, leboncoin, fabriquer soi-même, tuto, patron, DIY | on vend du neuf |
| Emploi / B2B | emploi, salaire, grossiste, fournisseur, en gros, revendeur | mauvais public |
| Réparation / SAV | réparer, pièce détachée, notice, mode d'emploi, garantie <marque tierce> | intention informationnelle |
| Marketplaces | amazon, aliexpress, temu, cdiscount, wish | l'internaute veut la marketplace, pas une boutique |
| Concurrents | `<marques concurrentes>` | à exclure par défaut ; ne les cibler que dans une campagne de conquête assumée et conforme |
| Hors zone | `<pays non livrés>` | on ne livre pas |
| Hors catalogue | attributs, tailles, matières qu'on ne vend pas | clics garantis perdus |

Bonnes pratiques : listes de négatifs **partagées au niveau du compte** pour les familles universelles, listes spécifiques par campagne pour le reste. Ajouter les négatifs au fil du rapport de termes de recherche, jamais par anticipation seule.

## 4. Flux produit Merchant Center

> [!important] Traité en entier ailleurs : [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit]]
> Merchant Center n'est pas un réglage de campagne mais une **condition d'existence** : sans compte approuvé, aucune campagne Shopping ne se crée. Le fichier dédié couvre l'ordre de mise en place, les pages exigées, la règle du délai décomposé, les champs du flux, les motifs de refus et de suspension, et les fiches gratuites.

Ce qu'il faut en retenir ici, au moment de structurer le compte :

- **Le flux précède la campagne, toujours.** Produits approuvés d'abord, arborescence ensuite.
- **Prix TTC identiques au centime** entre le flux et la page produit — cause de refus la plus fréquente.
- **Délais décomposés** (traitement + acheminement), identiques entre la page Livraison, le paramétrage GMC et le champ `shipping`. En dropshipping, le délai vient d'une **commande test reçue**.
- **Le titre du flux nourrit le ciblage.** Sur Shopping, l'annonceur ne choisit pas ses mots-clés : Google lit le titre et la description du flux. Voir [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO]].
- **Aucune campagne Shopping ne se lance sur un flux comportant des refus non traités.**

## 5. Budget de test et règles de décision

**Principe :** écrire la règle de décision **avant** de voir les chiffres. Une règle écrite après coup est toujours réécrite pour justifier ce qu'on avait déjà envie de faire.

Avant de lancer, fixer par écrit : budget total du test · durée minimale · seuil de dépense par mot-clé ou groupe · action décidée d'avance pour chaque cas de figure.

**Dimensionnement** — repère de méthode, à calibrer sur ses propres données et jamais à réciter : un mot-clé ou un groupe n'est lisible que lorsqu'il a dépensé un multiple du coût d'acquisition cible. Tant que la dépense reste inférieure à ce seuil, l'absence de vente ne prouve rien.

| Situation observée **au seuil fixé** | Lecture | Action décidée d'avance |
|---|---|---|
| Seuil de dépense atteint, zéro conversion, **fenêtre d'observation close** | l'intention ne convertit pas, ou la page ne tient pas la promesse | vérifier d'abord la page de destination ; si elle est conforme, couper le mot-clé/groupe |
| Seuil de dépense atteint, zéro conversion, **fenêtre d'observation en cours** | on paie de la donnée, c'est ce qui était prévu | **laisser tourner sous le point mort** jusqu'à la date de fin écrite au journal — ce n'est pas un motif de coupe |
| Conversions, mais au-dessus du coût cible | trafic qualifié, trop cher | resserrer la correspondance, ajouter des négatifs, **baisser l'enchère et prolonger**, améliorer la page — une modification à la fois |
| Conversions au coût cible | ça tient | **isoler d'abord** la référence gagnante en campagne dédiée, l'exclure de la mère, **puis** monter le budget par paliers ; un doublement brutal relance la phase d'apprentissage |
| Beaucoup d'impressions, très peu de clics | annonce hors sujet, ou requêtes mal ciblées | lire le rapport de termes de recherche, réécrire l'annonce, afficher le prix |
| Bon taux de clic, très peu de ventes | l'annonce promet autre chose que la page | aligner annonce et page : même offre, même prix, même délai |
| Dépense concentrée sur un ou deux termes larges | fuite | négatifs immédiats, retour en expression ou exact |
| Performance qui s'effondre après une modification | apprentissage relancé | ne rien retoucher pendant la stabilisation ; c'était une modification de trop |

Règles de patience :

- **Une variable à la fois.** Changer enchère, annonce et page le même jour rend le résultat illisible.
- **Juger sur des semaines entières**, jamais sur un jour ou un week-end isolé.
- Les modifications structurelles (budget, stratégie d'enchères, ciblage) relancent l'apprentissage : les grouper et les espacer.
- Piloter sur la **marge**, pas sur le chiffre d'affaires ni sur le ROAS affiché.

> [!important] Ce fichier s'arrête ici, le pilotage continue ailleurs
> La table ci-dessus dit quoi décider ; elle ne dit ni sur quelle durée on regarde, ni à quoi on compare un rendement, ni comment se règle une enchère, ni ce qu'on fait d'un gagnant avant de lui donner plus de budget. Tout cela vit dans [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe|Pilotage enchères & coupe]], ouvert le 2026-08-15 précisément parce que ce fichier s'arrêtait au moment de piloter. **Trois issues et non deux** : couper · baisser l'enchère et prolonger · laisser tourner sous le point mort pour collecter. La troisième n'existait pas ici, et c'est elle qui rendait la table injuste envers les campagnes encore en apprentissage.

## 6. Suivi des conversions et consentement RGPD

| Élément | Exigence | Vérification |
|---|---|---|
| Balise Google + GA4 | installées, événement d'achat côté site, **valeur réelle** de la commande, devise EUR | commande test de bout en bout |
| Déduplication | **un seul** événement d'achat par commande | Shopify, balise et applications peuvent compter la même vente deux ou trois fois — comparer sur une même fenêtre |
| Bannière de consentement | consentement **préalable** au dépôt des cookies publicitaires ; refuser doit être aussi simple qu'accepter ; aucune case pré-cochée ; aucun dépôt avant choix | inspection réelle du navigateur, pas confiance dans l'application |
| Consent Mode v2 | transmettre `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` | sans ces signaux, les conversions issues de l'EEE ne sont plus correctement attribuées |
| Politique de confidentialité | ce qui est collecté, par qui, combien de temps, comment s'y opposer | page publiée, à jour, liée depuis la bannière |
| Mentions légales | identité de l'éditeur, hébergeur, contact | exigé aussi par Merchant Center (§4) |
| Suivi avancé des conversions | données client hachées : possible, mais exige une base légale et une information claire | ne pas l'activer sans mise à jour préalable de la politique de confidentialité |

> [!check] Décision du 2026-08-15 — un nombre de ventes à virgule n'est pas une erreur de comptage, et il se diagnostique avant toute correction
> Deux causes produisent un écart entre les conversions de la régie et les commandes de la boutique, et le § 8 n'en connaissait qu'une. Le **double comptage** gonfle un total entier ; l'**attribution fractionnaire** produit des ventes à virgule, quand un visiteur clique sur l'annonce d'une référence et achète une autre référence, la régie répartissant alors la conversion entre elles. Les deux appellent des corrections opposées — dédupliquer, ou ne rien dédupliquer du tout — donc la règle est de **regarder d'abord la forme du nombre** : entier, on cherche un doublon d'événement ; à virgule, on est en présence d'une répartition normale et on ne touche à rien. L'enjeu n'est pas cosmétique : la table du § 5 fait décider référence par référence, et couper une référence sur une fraction de conversion mal lue supprime un produit sain. Ce que ce cerveau n'assouplit pas : son § 6 reste plus exigeant que tout le corpus sur le consentement préalable, la déduplication et la valeur réelle en euros, et l'ordre de pose du suivi reste inchangé — après approbation des produits, avant la première diffusion, avec une préférence pour une pose applicative plutôt que manuelle, qui se désynchronise à la première mise à jour de thème. Un suivi faux est pire qu'un suivi absent : il fait couper et monter en budget sur des chiffres qui ne mesurent rien. Sources et divergences : `wiki/concepts/Suivi de conversion`.

> [!check] Décision du 2026-08-22 — pose concrète du Consent Mode v2 sur Shopify, et le bouton Refuser reste
> La ligne « Consent Mode v2 » de la table ci-dessus exigeait les signaux sans dire comment les poser. Procédure retenue (corpus EcomBoss module 4, vérifiée conforme à nos exigences) : app **Consentic** (seule gratuite certifiée CMv2 connue de la source) → état par défaut **tout refusé**, vert seulement après acceptation → retirer le bandeau natif Shopify (doublon) → code le plus haut possible sous `<head>` du `theme.liquid` → **pixel personnalisé « événements clients » pour le checkout**, l'étape que tout le monde oublie et sans laquelle les conversions du paiement échappent au consentement → contrôle final à l'extension Consent Mode Inspector, pas de confiance dans l'application (règle déjà posée dans la table). **Arbitrage Raji** : la source recommande un bandeau sans refus direct (« Accepter » + « Préférences ») pour gonfler le taux d'acceptation — écarté. Le bouton Refuser (ou « Continuer sans accepter ») reste visible : refuser aussi simple qu'accepter, la perte de taux d'acceptation est assumée. La ligne « Bannière de consentement » de la table était déjà notre position ; elle est maintenant outillée. Source : `wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify`.

> [!check] Décision du 2026-10-02 : sur Shopify, le bandeau natif remplace Consentic
> La procédure du 22/08 (app Consentic, retrait du bandeau natif, pixel personnalisé pour le paiement) est abandonnée pour les stores Shopify. Le bandeau natif (API Customer Privacy) couvre la vitrine **et** le paiement sans pixel ajouté, preuve faite sur le store n° 1 : rien vers Google avant le choix, aucun cookie publicitaire ; après « Accepter », les quatre signaux v2 accordés (`gcd=13t3t3t2t5l1`) jusque sur la page de remerciement ; après « Refuser », plus rien. L'argument de la source, « seule app gratuite certifiée », vise l'obligation de CMP certifiée, qui ne s'applique qu'aux éditeurs (AdSense, Ad Manager, AdMob), pas à un annonceur. Ce qui ne change pas : bouton Refuser visible, contrôle par le réseau et jamais par confiance dans l'outil, et Clarity, par décision de Raji du 02/10, garde le mode sans consentement de Microsoft avant le choix et après Refuser (aucun cookie, données réduites ; risque CNIL résiduel, écrit dans la page de confidentialité). Preuves : `build-theme/verif_consent_google.py` et le journal de pilotage Google Ads de `Niches/arbre-a-chat/`. Décision de Raji.

> [!note] Conséquence à assumer
> Après consentement, la mesure est **partielle par construction**. Un ROAS de plateforme n'est pas un chiffre comptable : il se réconcilie avec le chiffre d'affaires réel Shopify sur la même période. Décider sur le seul tableau de la régie, c'est décider sur une estimation modélisée.

## 7. Rédaction d'annonces conforme

> [!note] Cette section dit ce qu'une annonce a le droit d'affirmer, pas comment l'écrire
> La composition (axes de titre, règle d'épinglage, plafonds de la régie, descriptions, composant de promotion) vit dans [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Redaction_Annonces_Search|Rédaction d'annonces Search]], ouvert le 2026-09-17. Les deux se lisent ensemble à l'étape 9 : la grille ci-dessous est le filtre, l'autre fichier est l'atelier.

| Règle | Application | Interdit |
|---|---|---|
| Promesse vérifiable | « livraison France <n>-<n> jours ouvrés » si c'est le délai réel | « livré en 24 h » si ce n'est pas garanti |
| Prix | TTC, cohérent avec la page au centime | prix d'appel sur un produit indisponible |
| Promotion | uniquement si le prix de référence a réellement été pratiqué (règle du prix antérieur — vérifier le texte en vigueur) | remise fictive, « -70 % » permanent |
| Superlatifs | seulement si prouvables et sourcés | « n°1 », « le meilleur », « élu <x> » sans preuve |
| Urgence | uniquement une échéance réelle et datée | compte à rebours perpétuel, « stock limité » non vérifié |
| Santé / bien-être | bénéfice d'usage factuel uniquement ; les allégations santé sont encadrées et restreintes par les politiques publicitaires | « soigne », « guérit », « fait maigrir » |
| Finance / revenus | aucune promesse de gain | « gagnez <n> € par mois » |
| Cohérence annonce ↔ page | même offre, même prix, même délai des deux côtés | annonce qui promet ce que la page ne montre pas |
| Assets / extensions | liens annexes vers des pages **réelles** (livraison, retours, guides) | extension pointant vers une page inexistante |
| Visuels (Shopping, PMax) | produit seul, plan objet, mains, silhouette de dos sans visage | tout visage d'homme, toute présence féminine |

> [!danger] Annonces responsives : le piège de la combinaison
> Les annonces responsives assemblent automatiquement les titres et descriptions fournis. **Si une combinaison possible produit une phrase fausse, l'un des éléments ne doit pas exister.** Épingler ce qui doit toujours s'afficher (prix, délai réel), tester les combinaisons, et ne jamais laisser l'algorithme composer une promesse que le store ne tient pas. Une machine qui assemble n'excuse pas un mensonge.

## 8. Tableau de diagnostic

| Symptôme | Cause probable | Action |
|---|---|---|
| Produits refusés en masse dans Merchant Center | écart prix/disponibilité entre flux et pages, ou pages légales incomplètes | resynchroniser le flux ; compléter mentions légales, CGV, retour, livraison |
| Compte Merchant suspendu pour « représentation trompeuse » | prix barré fictif, promesse invérifiable, avis fabriqués | supprimer la pratique, refondre la page, demander un réexamen — jamais contourner |
| Aucune impression sur Search | enchère trop basse, mot-clé sans volume réel, zone trop étroite, annonce refusée | vérifier l'état d'approbation, la zone, l'enchère, l'existence du volume |
| Beaucoup d'impressions, très peu de clics | annonce hors sujet, prix absent, position basse | lire les termes de recherche, réécrire, ajouter les assets |
| Clics chers, zéro vente | requêtes non transactionnelles, page de destination faible, offre non compétitive | négatifs, réaligner intention → page, revoir l'offre |
| ROAS PMax excellent, chiffre d'affaires global inchangé | PMax récolte la marque et une demande déjà acquise | exclure la marque de PMax, comparer au CA total Shopify |
| Conversions Google supérieures aux commandes Shopify | double comptage (balise + application + thème), ou fenêtre d'attribution différente | déduplication, commande test, comparer sur la même fenêtre |
| Conversions qui chutent après la mise en place de la bannière | mesure post-consentement partielle | vérifier Consent Mode v2, puis piloter sur le CA réel |
| Coût qui explose après passage en large | absence de négatifs | revenir en expression, construire la liste de négatifs, relire le rapport de termes chaque semaine |
| Search Marque anormalement cher | concurrents qui enchérissent sur la marque, ou faible qualité annonce/page | aligner annonce et page sur la marque ; évaluer si la défense vaut son coût |
| Performance instable après chaque modification | trop de changements rapprochés | figer, laisser stabiliser, une variable à la fois |
| Ventes correctes mais résultat négatif | pilotage sur le CA et non sur la marge | recalculer par produit avec marge, frais de livraison et retours |
| Conversions Google **à virgule** | attribution fractionnaire, pas double comptage | ne rien dédupliquer ; lire la ligne comme une part de vente (§6) |
| Taux de conversion faible sans cause évidente | on ne sait pas encore si le problème est avant ou après le clic | trancher les deux étages avant d'agir (décision ci-dessous) |

> [!check] Décision du 2026-08-15 — aucun symptôme de conversion ne déclenche d'action sans volume suffisant ni cause imputée
> Cette table listait des symptômes de taux et sautait deux questions, si bien qu'elle autorisait à agir sur du vide. Deux verrous s'y ajoutent, dans cet ordre, et ils bloquent l'action tant qu'ils ne sont pas levés. **Verrou de volume.** Le tri par clics décroissants se fait avant toute lecture, et une référence en dessous du volume de clics retenu au dossier de niche **ne se juge pas** : elle n'est ni coupée, ni optimisée, ni portée en ligne de diagnostic — elle attend. Le vault refuse d'inscrire au journal une décision dont le déclencheur tiendrait sur quelques dizaines de clics. C'est la règle de dépense du § 5 transposée dans l'unité qu'affiche l'interface, et les deux coexistent parce qu'on décide en euros et qu'on trie en clics. **Verrou d'imputation.** Un écart de conversion s'impute par écrit avant d'être traité, et l'imputation n'a que deux valeurs possibles. Ce que l'internaute a vu **avant** de cliquer — surface servie, vignette, libellé, prix affiché — se corrige dans ce fichier et dans le flux. Ce qu'il a trouvé **après** — page, offre, frais annoncés, délai, parcours de paiement — sort du périmètre de ce cerveau : la ligne part aux cerveaux TECHNIQUE et CRÉATION avec son relevé, et rien ne se réécrit ici. Une ligne de diagnostic sans imputation écrite est une ligne non traitée, quelle que soit l'action qu'on aurait envie de lancer, et les deux imputations n'appellent jamais la même correction. Sources et divergences : `wiki/concepts/Taux de conversion`.

## 9. Anti-patterns

1. **Allumer Performance Max en premier** sur un store neuf, sans conversions ni flux propre : la campagne apprend sur du bruit et devient indiagnosticable.
2. **Laisser la marque dans PMax** puis lire son ROAS comme une création de valeur.
3. **Lancer avant la mesure** ou avant le SHIP GATE.
4. **Mots-clés larges sans négatifs** et sans relecture hebdomadaire du rapport de termes de recherche.
5. **Juger en trois jours**, ou sur un week-end.
6. **Modifier cinq paramètres le même jour**, puis conclure sur ce qui a marché.
7. **Promettre dans l'annonce ce que la page ne tient pas** — y compris par combinaison automatique d'annonce responsive.
8. **Prix barré fictif** dans le flux ou dans l'annonce.
9. **Piloter sur le chiffre d'affaires** au lieu de la marge.
10. **Traiter le ROAS de la plateforme comme une donnée comptable** au lieu de le réconcilier avec Shopify.
11. **Reprendre une structure de compte d'un autre marché** sans refaire les négatifs et la catégorisation pour la France.
12. **Mélanger ce compte avec les campagnes d'interruption** dans un même tableau de bord : les deux logiques ne se jugent pas avec les mêmes métriques ni au même rythme.
13. **Suivre l'onglet des recommandations** de la régie, surtout au lancement : il pousse exactement l'élargissement que le §2 et le §3 sont là pour contenir.
14. **Ouvrir le compte avec une carte virtuelle unique** et découvrir le rejet de paiement en pleine diffusion.
15. **Couper pendant la fenêtre d'observation** : la table du §5 a trois issues, pas deux.
16. **Dédupliquer un nombre de conversions à virgule** — on corrige une répartition normale et on casse la mesure.
17. **Juger un taux de conversion sans avoir trié par clics**, ou sans avoir dit si le problème est avant ou après le clic.

## 10. Definition of done

- [ ] SHIP GATE passé et mesure vérifiée par une commande test **avant** toute diffusion.
- [ ] Arborescence écrite : une campagne = un budget = une décision ; un groupe = une intention = une page de destination.
- [ ] Marque et générique séparés ; marque exclue de PMax si les deux coexistent.
- [ ] Listes de négatifs de compte et de campagne en place dès le premier jour.
- [ ] Flux Merchant Center validé : prix TTC identiques au centime, disponibilité réelle, images conformes (aucun visage), catégorisation correcte.
- [ ] Pages légales complètes et publiées : mentions légales, CGV, retour 14 j, livraison, confidentialité.
- [ ] Consentement conforme (refus aussi simple qu'accepter, aucun dépôt avant choix) et Consent Mode v2 câblé.
- [ ] Déduplication des conversions vérifiée ; valeur de conversion = valeur réelle de commande en EUR.
- [ ] Compte de la régie validé, informations d'entreprise cohérentes avec le compte marchand, **plusieurs** moyens de paiement enregistrés.
- [ ] Règles de décision (seuil de dépense, durée, action par cas) écrites **avant** le lancement, avec les **trois** issues de la table §5 et la date de fin de la fenêtre d'observation.
- [ ] Annonces relues : zéro promesse invérifiable, zéro fausse urgence, zéro remise fictive ; combinaisons responsives testées.
- [ ] Pilotage documenté sur la marge, réconcilié avec le chiffre d'affaires réel Shopify.
- [ ] `Niches/<niche>/Google Ads — Structure compte.md` écrit et daté ; première revue des termes de recherche planifiée à J+7.
