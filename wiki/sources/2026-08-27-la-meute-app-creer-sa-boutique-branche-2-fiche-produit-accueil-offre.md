---
type: source
title: "La Meute (app) — Créer sa boutique, branche 2 : fiche produit, page d'accueil, offre produit"
created: 2026-08-27
updated: 2026-08-27
tags: [creer-sa-boutique, la-meute, shopify, fiche-produit, offre, cro, build, prix-barre]
sources: "[[raw/transcripts/2026-08-27-la-meute-app-11-creer-sa-boutique-13-mettre-en-place-son-offre-produit]]"
auteur: "intervenant La Meute (module Créer sa boutique, branche 2)"
publie: 2026-08
duree: 01:33:21
conflit_interet: "formateur vendant l'accès à sa communauté ; le thème Fullstack montré est un produit de l'écosystème"
---

# La Meute (app) — Créer sa boutique, branche 2 : fiche produit, page d'accueil, offre

## Résumé

**Trois leçons que la campagne de reprise avait manquées.** Le module « Créer sa boutique » existe en deux branches sur la plateforme ; la branche 1 (module 10, 15 leçons) a été ingérée le 27/08. La branche 2 partage ses deux premières leçons — doublons vérifiés, taille identique à 16 octets près — mais ses leçons 11, 12 et 13 **n'ont aucun équivalent** : `Fiche Produit`, `Page d'accueil`, `Mettre en place son offre produit`.

C'est le seul endroit du corpus où le build d'un store est montré **de bout en bout sur un produit réel** (une fontaine à eau pour chat), offre comprise. Trois apports que le vault n'a nulle part : une **offre sur la quantité montée sans aucune application**, la **construction chiffrée d'un prix barré**, et un formateur qui **remonte à la source d'un chiffre de sa propre catégorie et refuse de s'en servir**.

Autres sources : [[raw/transcripts/2026-08-27-la-meute-app-11-creer-sa-boutique-11-fiche-produit]] · [[raw/transcripts/2026-08-27-la-meute-app-11-creer-sa-boutique-12-page-d-accueil]]

## Claims

### L'offre — le cœur de la leçon 13

- **[L13 00:01:40]** `asserted` — ⭐⭐ **L'offre sur la quantité est simulée sans aucune application.** Refus explicite : « je n'ai pas envie d'installer d'application non plus parce que je veux que ça reste simple ». Le montage : **dupliquer le produit** (un à 4 filtres, un à 12), **deux modèles de page** distincts, et un **sélecteur en dur** — deux groupes image + titre, liens croisés d'une fiche à l'autre. L'utilisateur croit choisir une quantité, il change de fiche produit. → concepts: [[Offre irrésistible]], [[Upsell]]
- **[L13 00:06:56]** `asserted` — ⭐ **Le badge fait le travail de hiérarchie**, pas le prix : un badge mis en avant sur l'option haute (« la plus choisie »), un badge discret sur l'autre. Objectif énoncé : « faire tendre un maximum d'utilisateurs vers la quantité supérieure ». → concepts: [[Decoy effect]], [[Offre irrésistible]]
- **[L13 00:17:10]** `asserted` — ⭐⭐ **Le prix barré est construit, pas inventé — et le calcul est montré.** Le filtre est vendu **4,90 € l'unité** sur sa propre fiche ; 12 filtres valent donc **58,80 €** ; le produit vaut 109,90 € ; le prix avant réduction affiché est **168,70 €**, soit **35 %** de réduction (« j'avais fait le calcul, c'est pas 33, c'est 35, vu qu'il me fait le calcul en automatique »). La valeur barrée correspond à des composants **réellement vendus séparément à ce prix**. → concepts: [[Fausse urgence]], [[Valeur perçue et marge x3]], [[Offre irrésistible]]
- **[L13 00:16:33]** `asserted` — **Les accessoires portent leur propre offre sur la quantité**, avec des paliers modestes : 1 filtre à 4,90 €, **par 4 avec 5 %**, **par 12 avec 10 %**. C'est ce qui adosse un prix unitaire crédible au calcul ci-dessus. → concepts: [[Panier moyen]]
- **[L13 00:25:53]** `asserted` — ⚠️ **Le piège d'exécution est nommé en direct** : la remise de quantité affichée sur la fiche **ne s'applique pas** au panier tant que la règle correspondante n'existe pas dans Shopify. « Là je vais payer le prix fort, 58,80 au lieu de 52,92. » L'offre est une promesse tant que la logique n'est pas posée côté back-office. → concepts: [[Fuite de conversion]]
- **[L13 00:19:20]** `asserted` — ⭐ **Un encart dédié justifie la présence des filtres dans l'offre**, avec un motif de conversion explicite : la justification vivait dans la FAQ, « pas à l'intérieur, et ça pourrait créer une objection ». Formulation retenue : « 4 mois de filtration pour commencer · une fontaine protégée · 35 % d'économie immédiate ». → concepts: [[Objections et preuves]], [[Valeur perçue et marge x3]]
- **[L13 00:24:29]** `asserted` — **Le panier fait partie de l'offre** : jauge de progression calée sur le seuil de livraison offerte (100 €), **cross-sell d'un filtre à l'unité** dans le résumé, icônes de paiement conservées. L'expiration de panier est écartée (« c'est mort »). → concepts: [[Panier moyen]], [[Upsell]]

### Fiche produit — leçon 11

- **[L11 00:20:19]** `asserted` — ⭐⭐ **La décision d'achat se joue en haut de la fiche produit** : « ce qui a de l'impact, c'est tout ce qui va se situer sur la partie haute — c'est là-dessus que la prise de décision d'achat intervient, et donc c'est là-dessus qu'on met le plus d'attention ». Corollaire assumé : on passe volontairement peu de temps sur le reste. → concepts: [[Trois piliers CRO]], [[Les gens ne lisent pas]]
- **[L11 00:01:38]** `asserted` — ⭐ **Les modèles de page Shopify sont le levier de structure, et ils sont sous-utilisés.** « Le propre des modèles de page, c'est d'offrir des structures différentes à un produit. » Quatre modèles créés : produit par défaut · **accessoire** (assigné en masse) · **avec offre** · **filtre**. C'est ce mécanisme natif qui rend le faux sélecteur possible. → concepts: [[Liquid]]
- **[L11 00:04:52]** `asserted` — ⭐ **Le titre produit doit être un H1**, et l'argument est indifférent au canal : « qu'on soit sur la partie SEO ou Google Ads, on s'en fout — le but c'est que ce soit la bonne balise titre pour ce produit ». → concepts: [[Balise title]]
- **[L11 00:03:14]** `asserted` — **Sur mobile, afficher les miniatures fait slider davantage** — donné comme un résultat de test, pas comme une préférence. Points de navigation écartés, flèches conservées. → concepts: [[Fuite de conversion]]
- **[L11 00:06:06]** `asserted` — ⭐ **L'estimation de livraison est une réassurance et se place dans le groupe de l'offre**, pas dans un bloc de complément isolé. Cohérence exigée avec les conditions annoncées ailleurs (« 3 à 5 jours ouvrés, ne livre pas le samedi ni le dimanche »). → concepts: [[Délai de livraison annoncé]]
- **[L11 00:07:30]** `asserted` — ⭐ **Deux garanties distinctes, à ne pas confondre** : la garantie fabricant (3 ans, avec ce qui est couvert et ce qui ne l'est pas — casse, chute) et le **satisfait ou remboursé 30 jours**. « La garantie est différente. » → concepts: [[Objections et preuves]], [[Rétractation 14 jours]]
- **[L11 00:14:04]** `asserted` — ⚠️ **La formule « s'il ne l'adopte pas, on vous rembourse et vous ne renvoyez rien » est posée avec sa condition** : « il faut que ce soit réel, mais ça je vous laisserai le confirmer ou l'ajouter une fois que c'est le cas et que vous avez réellement l'information ». → concepts: [[Preuve invérifiable]]
- **[L11 00:09:27]** `asserted` — **La structure des bénéfices retenue est mécanisme → objection**, et elle est reprise pour sa forme, pas pour son contenu : « j'aime bien la structure de ses bénéfices, pas forcément le contenu qu'il a mis ». → concepts: [[Bénéfices fonctionnels vs émotionnels]], [[Objections et preuves]]
- **[L11 00:14:49]** `asserted` — **La description longue passe en champ méta** et s'affiche derrière un « voir plus », le haut de fiche ne portant que la promesse. → concepts: [[Les gens ne lisent pas]]
- **[L11 00:20:32]** `asserted` — ⭐ **Ne pas retoucher le thème avant de lancer** : « on respecte volontairement ce modèle pour ne rien inventer, et tester et utiliser des structures qui fonctionnent ». Le droit de le faire évoluer est conditionné à avoir vu le module d'optimisation. → concepts: [[Trois piliers CRO]]
- **[L11 00:04:21]** `asserted` — ⚠️ **Les avis sont importés par l'élève**, et le badge d'avis du haut de fiche doit **faire matcher le nombre exact** avec la section d'avis. Le formateur laisse la section vide dans la démonstration. → concepts: [[Avis importés et conformité]]

### Page d'accueil et pages annexes — leçon 12

- **[L12 00:16:59]** `asserted` — ⭐⭐ **Le chiffre que toute la catégorie répète a été vérifié à la source, et il est écarté.** « Toutes les marques de la catégorie citent le même chiffre. On a remonté la source : c'est une **étude publiée sur 13 chats** ; la consommation était bien supérieure à la fontaine, **mais la concentration des urines n'a pas bougé**. » Motif du retrait : « là il contredit les études, on se crame tout seul dans cette description ». L'angle est réécrit en question ouverte — « est-ce que votre chat boit assez ? ». → concepts: [[Preuve invérifiable]], [[Angle marketing]]
- **[L12 00:03:31]** `asserted` — ⭐ **La page d'accueil compte moins que la fiche produit, et c'est un choix de trafic** : « c'est là-bas qu'on va techniquement envoyer notre trafic si on contrôle leur point d'arrivée ». Elle « aura de plus en plus de sens au fur et à mesure que la boutique va vivre ». → concepts: [[Mot-clé de collection]], [[Trois piliers CRO]]
- **[L12 00:12:17]** `asserted` — ⭐⭐ **Lancer vite, et ne pas confondre soin et retouche** : « il faut lancer la boutique le plus rapidement possible ; évitez les détails, surtout visuel, design — le thème est déjà pré-structuré pour que vous alliez à l'essentiel et ne contient pas de faute visuelle de design ». Ce sur quoi il faut se concentrer est nommé : **le contenu, les images, et l'absence d'incohérence ou de bug**. → concepts: [[Trois piliers CRO]], [[Effet wow]]
- **[L12 00:14:40]** `asserted` — **Les fautes d'orthographe coûtent de la crédibilité** — « tout ça aussi peut affecter la crédibilité qu'on affecte à votre boutique ». → concepts: [[Objections et preuves]]
- **[L12 00:07:55]** `asserted` — ⭐ **Cacher une section plutôt que la supprimer**, quand le catalogue peut évoluer (ici la liste de collections d'un mono-produit). → concepts: [[Boutique monoproduit déguisée]]
- **[L12 00:14:06]** `asserted` — **Des appels à l'action partout, tous vers le produit** : « mieux vaut plus que pas assez pour toujours rediriger l'utilisateur vers notre fontaine directement ». → concepts: [[Fuite de conversion]]
- **[L12 00:25:02]** `asserted` — ⭐ **La page de collection accessoires sert deux fins à la fois** : vendre des pièces détachées, et « adosser un prix unitaire sur le produit pour pouvoir justifier certains prix, particulièrement notre offre ». Le discours assumé : nos produits tiennent, **ils ne sont pas indestructibles**, ils sont remplaçables. → concepts: [[Valeur perçue et marge x3]], [[Catalogue produit]]
- **[L12 00:18:13]** `asserted` — **La FAQ se fait pour le SEO, mais après validation du produit** : « faites-le une fois que votre site est validé — là on est sur la partie acquisition de trafic payante ». Elle se structure en **paquets de questions par thème** (produit · livraison et retour · garantie), chacun sa section. → concepts: [[Cocon sémantique]], [[Intention de recherche]]
- **[L12 00:22:35]** `asserted` — **La page contact porte sa propre promesse** — « une réponse d'une vraie personne sous un délai ouvré » — et remonte les questions principales, parce que « les gens veulent avoir un humain derrière ». → concepts: [[Objections et preuves]], [[Trame SAV]]
- **[L12 00:00:59]** `asserted` — **Les packs sont repoussés à l'optimisation**, pas écartés : leur objet annoncé est le **panier moyen** (12 filtres + kit de nettoyage inclus à l'offre de quantité). → concepts: [[Panier moyen]], [[Upsell]]
- **[L12 00:27:54]** `asserted` — **Mise en page conditionnelle mobile / ordinateur** : une image de collection visible uniquement sur ordinateur, plutôt que de repousser les produits sous la ligne de flottaison sur mobile. → concepts: [[Fuite de conversion]]

## Contradictions repérées

- ✅ **PRIX BARRÉ — ARBITRÉ PAR RAJI LE 2026-08-27 : autorisé quand l'offre est vraie.** La question posée au gate : les 168,70 € barrés ne sont **pas** un prix antérieurement pratiqué, mais la somme du produit et de 12 filtres réellement vendus 4,90 € pièce. Décision : **le barré est licite dès lors que la valeur barrée correspond à une offre réelle** — des composants effectivement inclus et effectivement vendus à ce prix ailleurs sur la boutique. Ce qui reste interdit est inchangé : un `compare_at_price` sans contrepartie, ou une « réduction » qui ne recouvre aucune valeur livrée. Le cadre commercial du 27/08 (« barré si vraie promo datée ») gagne donc un **second cas licite** : le barré par composition d'offre.
- ✅ **AVIS — ARBITRÉ PAR RAJI LE 2026-08-27 : de vrais avis AliExpress.** Les avis importés sont ceux, réels, laissés par des acheteurs du même produit sur AliExpress. Ce qui rend l'import licite est qu'ils **existent et sont recopiés tels quels** — le veto porte sur l'avis inventé, généré ou réattribué à un produit qu'il ne concerne pas. La consigne du formateur (faire correspondre le badge au **nombre exact**) devient une conséquence du gate, pas une astuce d'affichage : le compteur affiché doit être le compte réel des avis publiés.
- ✅ **« VOUS NE RENVOYEZ RIEN » — ARBITRÉ PAR RAJI LE 2026-08-27 : oui, mais réel.** La formule ne s'écrit que si la politique est effectivement appliquée. C'est la position que le formateur pose lui-même (`L11 @00:14:04`), et elle rejoint le veto sans amendement.
- ⚠️ **La remise de quantité affichée sans règle Shopify derrière est un mensonge involontaire.** Le formateur le montre en direct — 58,80 € payés au lieu de 52,92 €. Le gate ne prévoit que le mensonge délibéré ; ce cas-là est une **erreur de configuration qui produit le même effet pour l'acheteur**, et il se contrôle par un test de panier avant mise en ligne.
- ⭐⭐ **Le retrait du chiffre de catégorie converge exactement avec le veto « zéro chiffre inventé », par un chemin commercial et non religieux.** Le motif du formateur n'est pas la licéité mais l'exposition : « on se crame tout seul ». Deux raisonnements indépendants, même conclusion — c'est l'argument le plus transportable du corpus pour tenir le gate face à un client qui trouverait la règle coûteuse.
- 📌 **Ce que le vault n'a nulle part** : la construction d'une offre sur la quantité **sans application**. `Upsell` et `Panier moyen` décrivent l'effet, `Recette build Shopify (MCP)` décrit la manœuvre d'API — le montage par duplication de produit et modèles de page n'est écrit par aucun des deux.
- ⚠️ **Conflit d'intérêt à garder en tête** : le thème Fullstack montré appartient à l'écosystème du formateur. Les claims sur « le thème est déjà pré-structuré, ne le retouchez pas » sont utiles mais ne sont pas neutres.

## Dettes de collecte

- **Transcription audio seule sur trois screencasts.** Tous les gestes d'éditeur Shopify (assignation de modèles, création du sélecteur, réglages de blocs) sont montrés à l'écran et seulement partiellement verbalisés. Une passe frames récupérerait la structure exacte des sections.
- **La leçon 11 est dégradée à partir de ~00:20** : Whisper répète des segments entiers, et le transcript s'arrête à 00:24:19 pour une leçon annoncée à 00:37:42. **Environ 13 minutes manquent** — la fin de la fiche produit (preuve sociale, sections basses) n'est pas capturée.
- Le **guide de configuration des remises de quantité côté Shopify** est mentionné comme fourni par la formation, jamais lu à voix haute.
