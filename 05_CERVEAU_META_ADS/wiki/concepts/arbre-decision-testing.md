---
type: concept
title: Arbre de decision testing (kill / keep / scale)
created: 2026-07-20
updated: 2026-11-03
tags: [meta-ads, testing, decision, kill-keep-scale]
sources: [[2026-07-20-qamar-testing-module]], [[2026-11-03-qamar-v2-testing]]
---

# Arbre de decision testing

Source : module 6 Qamar (078-079). But du testing = **reperer une traction, pas etre rentable**. Claims cited.

<!-- v2:2026-11-03-qamar-v2-testing -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> Arbre v2 (vidéo 065) — **indexé sur le panier moyen**, plus sur des montants fixes :
> - **Quand** : ≥ 100 € dépensés sur la CBO (1 j à 100 €/j, 2 j à 50 €/j) ; juger seulement les ad sets à **≥ 30 € (50 € selon 059) ou ≥ 1× panier moyen** ; ne jamais toucher un ad set qui ne dépense pas ; lire sur 3 jours si la dépense est lente.
> - **≥ 1 vente** : laisser jusqu'à **2× panier moyen** dépensés → rentable depuis le début = monter la CBO · rentable le dernier jour = +1 j · ventes non rentables ou 0 vente = couper, après la **« dernière chance »** (couper les pubs à forte dépense et mauvais ROAS, garder 1 j les rentables).
> - **0 vente** : coût/ATC bon → +1 j en cherchant le bug ; pas d'ATC + CPC mauvais → couper (dès 24 h si catastrophique) ; CPC bon (FR < 1 €) → +1 j (US : jusqu'à 5-7 j).
> - **Scaling** : rentable sur 3 jours → CBO **+20/40 %, parfois +100 %**. Le seuil « 7-8 ventes rentables par ad set » de la v1 **n'existe plus**.
> - **Traction** = vente, ou ATC, ou **CPC bas** (contredit la v1 « CPC bas sans ATC ≠ traction »).
> Source : [[2026-11-03-qamar-v2-testing]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## ⭐ Definir la traction : la hierarchie des signaux (live 145 « Valider sa traction »)

Le but du testing est de **reperer une traction**, pas d'etre rentable. Voici la definition operationnelle, avec le premier seuil chiffre du corpus qui **ne passe pas par une vente** :

| Rang | Signal | Verdict |
|---|---|---|
| 1 | **Une vente**, meme unique, meme non rentable au global | Traction certaine |
| 2 | **Taux d'ajout au panier >= 8 % des visiteurs**, meme avec **zero vente** | **Traction affirmee** — « meme s'il n'y a pas eu de vente et qu'il y a beaucoup d'ajouts au panier, c'est une traction » [23:16] |
| 3 | CPC bas + quelques ATC | Traction faible, laisser tourner un 2e jour |
| 4 | CPC bas **sans** ATC | Pas une traction : la crea plait, le probleme est sur le **site** (copy, prix, proposition de valeur) |
| 5 | CPC mauvais | Aucune traction → couper |

Le taux d'ATC se lit dans **Shopify > Analyse**, pas dans l'Ads Manager. Le 8 % est une moyenne, pas un dogme : 5 % d'ATC avec 3 % de conversion et de la rentabilite → « tu ne calcules pas ».

**Fourchette complete (coaching 153)** : moyenne **8-15 %**, plafond realiste **18-20 %**. **Au-dela de 20 %, suspecter un bug du site** — typiquement des visiteurs qui ajoutent au panier juste pour verifier une couleur ou un lot.

**Regle du funnel « division par 2 »** : 8 % d'ATC → ~4 % de paiement initie → ~2 % de conversion. Si la division est plus brutale a une etape, c'est la que ca decroche.

## ⭐ Le diagnostic se fait au niveau PUBLICITE, pas campagne (live 145)

Descendre campagne → ad set → **publicite**. En general **1 ou 2 pubs portent toutes les ventes** — et sur ces pubs-la, **on est deja rentable**, meme si le compte global est en perte [13:44]. C'est cela, une traction validee.

**Reaction correcte a une traction : produire plus de creas, jamais changer de produit.** On passe de 4 ads (testing initial) a **10 ads**. Le produit a ete choisi sur preuve, donc le point de defaillance est la crea.

**Verdict final sur le niveau creatif** : apres **4 + 10 = 14 ads cumulees** sans qu'aucune ne sorte, ce n'est plus le produit — c'est le niveau creatif de l'operateur.

**Ratio de survie des creas** (chiffres personnels du formateur) : sur 10-20 pubs, **3 a 5 seulement sont en benefice** ; parmi celles-la, **une seule** tient le scaling a 200-400 EUR/jour. Les autres ne fonctionnent qu'a petit budget.

## Prealable absolu

Aucune decision avant **24 h ET >= 20 EUR depenses par ad set** (>= 50 EUR sur la CBO). Le seuil de 20 EUR est **par ad set, jamais par campagne** : un CPM de 60 EUR lu sur 5 EUR de spend ne veut rien dire (085). Jamais de decision emotionnelle : les ventes tombent souvent en fin de journee, parfois a J2 ou J3 (l'algo finit ses micro-tests) — **couper a J1 est l'erreur no 1**.

## ⭐⭐ Distinction capitale : 20 EUR ≠ 20 EUR (coaching 147)

Le cerveau melangeait deux chiffres qui n'ont rien a voir. A clarifier une fois pour toutes :

| Chiffre | Ce que c'est |
|---|---|
| **20 EUR** | le **budget QUOTIDIEN** d'un ad set en ABO |
| **30-35 EUR** | la **depense CUMULEE** qui declenche la decision de couper |
| **40-50 EUR** | le **plafond absolu** : « je ne laisse jamais une crea depenser plus de 40-50 EUR alors que ce n'est pas rentable » [16:14] |

Confondre les deux fait **couper un jour trop tot**.

**Raisonner en euros depenses, jamais en calendrier** : les comptes brides ne depensent pas assez en une journee, donc le nombre de jours ne veut rien dire.

**Et le seuil se module selon le panier moyen** : sur un produit a 70 EUR, on tolere jusqu'a **50 EUR depenses** — une vente a 50 EUR de cout d'acquisition laisse encore ~10 EUR de marge. Le 30-35 EUR n'est pas universel.

Repere complementaire : **cout par achat cible en e-commerce Meta < 30 EUR** (a baisser si le panier moyen est bas).

## ⚠️ Faire des ventes ≠ avoir une traction (coaching 147)

Correction du critere de traction : **c'est le ROAS au-dessus du break-even qui tranche, pas le compteur de ventes.**

Cas diagnostique : un eleve avec **5 ventes** et un bon taux d'ajout au panier — verdict « pas rentable, tu aurais du couper bien avant » (ROAS 0,60). Deux ads avaient ete laissees a 159 EUR et 225 EUR pour des ROAS de 0,26 et 0,40.

Donc le « 1 vente OU >= 8 % d'ATC » reste un **signal d'entree** (ca vaut le coup de continuer a regarder), mais **la sortie se juge sur la rentabilite**.

**Corollaire de tri** : une campagne non rentable avec un ad set rentable dedans, **on garde et on trie**. « C'est en eliminant les mauvais que tu passes de pas rentable a rentable. » Ne jamais juger au niveau campagne pendant le tri.

## Precision decisive (coaching 087, juin 2026) — le seuil est PAR PUB

« Ce n'est pas minimum 20 EUR avant de couper, c'est minimum **par pub** 20 EUR, mais pas dans la campagne » [53:10]. Le seuil vaut par ad set uniquement si l'ad set contient deux fois la meme crea. En CBO, on peut regarder des **15 EUR**.

⚠️ **Contradiction sur l'unite** (live 145) : le formateur y enonce **20 EUR par AD SET contenant 2 pubs** — soit ~10 EUR par crea, une granularite deux fois plus fine. Les deux claims sont conservees ; en pratique, plus la decision est fine, plus le risque de couper trop tot est eleve (cf le piege des 5 EUR ci-dessous).

⚠️ **Le « jamais de decision avant 24 h » saute aussi** dans le live 145 : il autorise a **couper des 20 EUR depenses si le CPC est mauvais**, sans delai horaire. La regle devient **budgetaire plutot que temporelle** — ce qui reconcilie partiellement avec le plancher de 50 EUR de Jaouad : **le CPC est lisible tot, le CPA non**.

**Les jours ne comptent pas — la depense compte.** Regle de conversion pour les comptes brides :

| Limite du compte | Quand analyser |
|---|---|
| 20 EUR/jour | au-dela de 2 jours |
| 35 EUR/jour | J4 (attendre 120-140 EUR cumules), premier regard a J3 |
| 50 EUR/jour | 3 jours minimum |

**Verdict de rentabilite a 3 jours** (pas a 1 semaine) et **toujours au niveau PUB, jamais campagne** : on coupe les pubs non rentables et on laisse tourner les rentables → la rentabilite globale suit des le lendemain.

**Plancher d'entree absolu** : budget total < 35 EUR → **ne pas lancer de testing du tout**, aller economiser d'abord [1:16:44].

**Ne jamais editer une pub qui tourne** : modifier une crea relance l'apprentissage **de l'ad set** (pas de la campagne). Dupliquer → modifier la copie → couper l'ancienne.

## Deux decisions distinctes (coaching 086, precision majeure)

| Moment | Ce qu'on fait |
|---|---|
| **24 h** | **Coupe PARTIELLE seulement** : uniquement les pubs a CPC vraiment mauvais, et les ad sets a **0 ATC absolu** (→ probleme site, mettre en pause et corriger). Tout ce qui a un CPC correct sans vente **reste**. |
| **48 h (+ 20 EUR/ad set)** | Decision structurelle : couper, garder, dupliquer. |

Regle transverse (084) : **ne jamais tout couper parce que la campagne est globalement non rentable** — on coupe les ad sets non rentables, et on peut meme descendre a l'interieur d'un ad set pour couper une seule crea qui a assez depense sans convertir, en laissant les autres respirer.

## ⭐ Mise a jour du 10 juillet 2026 (coaching 089 — la plus recente)

**La decision se prend sur la DEPENSE, jamais sur le nombre de jours** : « c'est sur la depense qu'on fait les calculs » [43:05].

| Depense | Decidable ? |
|---|---|
| 34 EUR sur 4 creas | **Non** — meme apres 2 jours |
| 50-60 EUR sur 4 creas | Oui |
| 100 EUR des J1 | Oui (mais laisser J2 quand meme) |
| 89 EUR sur une crea isolee | Oui — assez pour la couper |
| **40-50 EUR + bon ROAS sur une crea** | = **ad winner** |

⚠️ Piege inverse : **ne jamais couper une crea qui n'a depense que 5 EUR** — de mauvaises stats sur une faible depense ne prouvent rien.

**CPC** : > 1 EUR = probleme en France (1,46-1,82 EUR = « hyper cher ») ; correct aux US, un peu cher au UK. **Mais si l'on est rentable, le CPC n'a aucune importance.**

**4e branche de diagnostic** : CPC cher + **zero ATC** = probleme des la pub, OU saturation/positionnement trop tardif sur le produit. (Le CPM n'est pas evoque une seule fois dans ce coaching : tout le diagnostic passe par CPC / ATC / ROAS / depense.)

**Pixel** : l'app Meta pour Shopify suffit, **aucun code a coller** (le support Facebook conseille l'inverse, c'est obsolete). Si aucune vente n'est attribuee : desinstaller/reinstaller le pixel, et en attendant attribuer la vente a l'ad la plus avancee dans le funnel.

## Mise a jour du 5 juillet 2026 (coaching 088)

- **Kill accelere : un ad set qui a depense ~30 EUR (30-40) sans etre rentable se coupe IMMEDIATEMENT**, sans attendre 48 h. En live, le coach coupe des ad sets a 71 EUR et 156 EUR en qualifiant cela de « deja trop tard » [1:14:29]. Exception : J1 avec tout le budget concentre sur un seul ad set → laisser un 2e jour.
- **Checker tous les jours.** Meta concentre le budget sur les ad sets qui ont eu les premieres ventes et **ignore les autres** ; laisse seul, il depense en perte sans etat d'ame.
- **Campagne « CBO zombie »** (mecanique inedite) : les creas que Meta refuse de tester ne sont pas jugees. Les sortir dans une **2e campagne dediee, 1 crea = 1 ad set** → « Meta n'aura pas le choix, il devra depenser dedans ». Budget partage (plafond 50 EUR/j → 25 + 25).
- **La campagne contenant la crea gagnante devient la campagne de scaling** ; les futures gagnantes de la campagne de test y sont migrees. Le scaling demarre donc structurellement, des la 1re crea rentable — nuance forte du seuil « 7-8 ventes ».
- **Verifier le FORMAT de la publication** (Video / Image / Carousel) : erreur silencieuse diagnostiquee en live — une video montee en Carousel s'affiche minuscule dans le fil et la crea est neutralisee. Carousel = vetements/collections/storytelling uniquement, ou si le concurrent le fait.
- **Recalculer le ROAS a la main** quand une vente n'est pas trackee (ex. ROAS affiche 1,29 → reel 2,08 : la decision s'inverse).
- Forcage valide : poser une **depense minimum de 20 EUR par ad set** en ABO = « une ABO qui devient un peu une CBO ».

## Point de vue divergent : l'invite Jaouad (coaching 136) — contradiction en direct

Contradiction exprimee **en session, face au formateur** ([[marketing-influence]] pour le contexte) :

- Le formateur recommande **100 EUR/jour pendant 3-4 jours** pour juger un produit. Jaouad repond que c'est « un peu eleve » : on coupe des **100-150 EUR cumules** — « 100 euros pendant trois-quatre jours, tu vas juste le cramer » [54:02]. Le formateur se retracte partiellement (« si tu as vraiment du budget »). **Facteur ~2-3 d'ecart sur le cout d'un verdict produit.**
- Jaouad pose aussi un **plancher de lisibilite** utile : **sous 50 EUR depenses, les statistiques sont illisibles** — un ROAS spectaculaire a 3 EUR de depense ne predit rien. Sa fenetre de decision est donc **50-150 EUR**.
- Son argument de fond : le kill rapide est **rationnel quand le budget est faible**, parce que le cout d'opportunite domine — le produit suivant peut exploser avec 50 EUR. **La regle de decision devient conditionnelle au budget**, ce que la methode principale ne modelise pas (elle raisonne a budget confortable).

Les deux claims sont conservees. En pratique : plus le budget est contraint, plus le seuil de coupe se rapproche du bas de la fourchette.

## Densite concurrentielle : le couple nombre × anciennete (live 146)

La concurrence ne se lit pas au nombre seul, mais au **couple nombre × anciennete** :

| Situation FR | Verdict |
|---|---|
| **0 concurrent en France mais presents ailleurs** | Meilleur cas |
| **1 concurrent** | Ideal |
| 3 concurrents depuis 2 semaines - 1 mois | OK |
| **3 concurrents depuis 2-3 mois** | Trop |
| Aucun concurrent nulle part | **Ne pas lancer** — pas de preuve de market-fit (sauf profil avance avec tresorerie) |

**Signal positif inverse** : 3 concurrents FR qui tournent depuis 1-2 mois **sans couper** = ils sont au moins au break-even → le produit a une traction. Red flag : s'ils n'ont pas scale en 2 mois.

**Piege de lecture** : 100+ statiques en CBO ≠ scaling (les statiques coutent peu a produire). Chercher **ou le concurrent a le plus depense**, pas combien de creas il a.

**Plafond de perte par produit : ne pas depenser 500-600 EUR sans vente.**

**Volume de creas au lancement (live 146)** : minimum **10 ads**, ideal **15** (10 images + 5 videos) — plus exigeant que le « 4 ads » du coaching 133, qui visait un premier testing. Les deux claims coexistent.

## Grille de diagnostic : symptome → cause → action (coaching 084)

| Symptome | Cause probable | Action |
|---|---|---|
| **CPM eleve** | Meta n'aime pas la crea (mot interdit, trop de peau a l'ecran, image copiee d'un concurrent sur le meme marche) ou concurrence forte | Refaire la crea ; auditer aussi la landing |
| **CPC eleve, CPM OK** | La pub ne donne pas envie de cliquer | Meilleures creas |
| **Bon CPC, 0 ATC** | Probleme **site** : trust, branding, avis, prix, offre | Corriger le site, comparer au concurrent |
| **ATC OK, pas de vente** | Offre pas assez irresistible | Ameliorer l'offre + les creas (⚠️ le coach dit « ajouter urgence/rarete » — chez nous : uniquement si **vraie**, cf [[offre-rarete-urgence-trust]]) |
| **Ventes mais trop peu** | Volume de creas insuffisant | Cloner la crea gagnante, en produire 10 de plus |

## Arbre par ad set

1. **Vente ?**
2. **0 vente → ajouts panier (ATC) ?**
   - Pas d'ATC + **CPC mauvais** (FR > ~1 EUR) → **KILL**.
   - Pas d'ATC + **CPC bon** (FR < 0,70 EUR) → +1 jour ; toujours 0 vente → **KILL**.
   - ATC presents → +1 jour (avec depense reelle) ; vente → branche suivante ; sinon **KILL**.
3. **>= 1 vente → laisser 2 jours** :
   - Rentable les 2 jours → **KEEP**, jusqu'a **7-8 ventes rentables → SCALING** ([[arbre-decision-scaling]]).
   - Rentable seulement le dernier jour → +1 jour (l'algo vient peut-etre de trouver l'audience).
   - Vente(s) mais pas rentable → **KILL**. 0 vente → **KILL**.

## Process 48 h (niveau produit)

- **Rentable** → scaler + plus de creas.
- **Breakeven** → couper les ad sets non rentables → devient mecaniquement rentable.
- **Perte** → diagnostiquer le funnel (on teste TOUT : pub + page + copy + offre), **1 seule variable AB a la fois** :
  - CPC eleve → meilleures creas ([[kpi-meta-seuils]]).
  - Bon CPC + peu d'ATC → offre (cadeau, packs, AB test prix 39/49/59 — parfois monter le prix convertit mieux) ou copy/images.
  - Bon CPC + bons ATC + pas de vente → forte traction, ne pas lacher : nouvelles ads, offres, livraison gratuite.
  - Changement pire → revenir a la version precedente, tester autre chose.
- Tout epuise + traction reelle → **re-tester le meme produit sur un marche moins concurrentiel** (ES/UK/SE/NO) avant de changer de produit ([[cross-market-duplication]]). Echec la-bas → produit suivant.

## ⭐ La 4e branche du diagnostic : le POUVOIR D'ACHAT du marche (coaching 152)

L'arbre s'arretait a la pub, au site et a la concurrence. Il y a une quatrieme cause, qui vient **avant** les trois autres dans certains cas : **le marche choisi n'a pas le pouvoir d'achat**.

Hierarchie donnee : **US > nordiques/UK > France > Espagne/Italie**. Regle : un produit **bas dans la pyramide de Maslow** (gadget, confort) ne se lance pas sur un marche a faible pouvoir d'achat — **meme s'il n'y a aucune concurrence**.

Cas diagnostique en live : bons CPC, funnel copie au detail pres, mais cout par panier trop cher et jamais rentable → verdict « ni la crea ni le site : c'est le pouvoir d'achat du marche espagnol ». Action : rebasculer un produit gadget vers les nordiques ou le UK.

⚠️ **Inde / Pakistan / Asie ne constituent jamais une preuve** : trafic tres cher, livraison partielle, panier moyen 5-9 EUR. Une preuve la-bas ne se transpose pas.

## ⭐ 5e branche : l'adequation produit ↔ INFRASTRUCTURE du pays (coaching 151)

Axe **distinct du pouvoir d'achat**, et tout aussi eliminatoire : un produit peut etre structurellement mort dans un pays pour des raisons d'equipement ou de normes.

Cas deroule en live : un **detecteur de monoxyde de carbone** cartonne aux US et au Canada parce que les cuisines y sont au **gaz** — en France, l'induction et l'electrique dominent, le besoin n'existe pas. Le diagnostic a ete pose apres CPM 126 EUR, CPC ~2 EUR, **zero ajout au panier**, alors que le funnel etait correctement replique. Verdict : « ni la crea ni le site — le marche ». Action : relancer au **Canada/Quebec**, memes normes que les US.

Exemple inverse cite : la climatisation portable, normee aux US, non normee en France.

**Verification a faire AVANT de lancer** : demander a une IA les statistiques d'usage ou d'equipement du pays cible pour le produit vise.

**Corollaire** : ne pas chercher a **eduquer un marche unaware** quand on debute — le cout est prohibitif et c'est reserve aux marques qui investissent massivement. Le bon reflexe est de **changer de pays**, pas d'angle.

## ⚠️ Signal de sortie : le leader qui descale (coaching 151)

On connait le signal d'entree (concurrent lance il y a 1-2 mois). Voici le signal inverse : **le concurrent leader qui coupe ses ads** (200 → 21) avec un trafic qui redescend, **plus plusieurs concurrents qui ont arrete** = produit crame, on passe a autre chose.

« S'ils ont arrete, c'est que c'est complique sur Meta de partir de zero avec. Peut-etre qu'il y a trois-quatre mois ca le faisait, mais si beaucoup arretent, c'est un red flag » [46:03].

## ⚠️ Le seuil de 60 EUR au niveau CAMPAGNE (coaching 152)

Les 20 EUR sont un plancher **par pub**. Au niveau **campagne**, le seuil de decision est d'environ **60 EUR** — et encore, « 60 EUR, c'est a peine une journee entiere de testing », donc la reponse par defaut est **d'en laisser 60 de plus**.

Un ad set a 0,30 / 6 / 8 EUR depenses n'est tout simplement **pas jugeable** : on laisse tourner.

⚠️ **La regle « 3 jours sous le break-even = cut » est une regle de SCALING, pas de testing.** En testing, deux eleves sous le BE se sont fait dire de **laisser tourner et de depenser plus** — l'un avait meme coupe un ad set a ROAS 2,16 pour un BE de 1,80, donc **rentable**. En testing, le critere est le **volume de data**, pas la marge instantanee.

## ⚠️ Ne JAMAIS changer le prix en cours de testing (coaching 150)

Le prix est « ce qui a le plus d'impact sur une page produit » — le modifier en cours de route **detruit la lecture des donnees**. Une variable a la fois.

Cas diagnostique en live : 4 ventes a J1, dont **3 a 19,90 EUR avant** une hausse de prix et **une seule a 24 EUR apres**. Verdict : « probleme de prix, ni crea ni site ». Action prescrite : revenir a 19 EUR, **ne rien toucher d'autre**, et n'ajouter les cadeaux et le code promo qu'ensuite.

**Seuil psychologique** : rester **sous 20 EUR affiches** + livraison payante a 4,90 EUR convertit mieux que 24 EUR tout compris — au moment du paiement, le surcout est rationalise comme « c'est la livraison ».

**Piege de lecture** : du trafic Shopify **sans depense correspondante dans le BM** = des **bots** (plug du pixel, tests). Ne jamais l'interpreter comme un signal.

## Protocole de relance apres un testing coupe (coaching 152)

1. Garder **uniquement les ads qui ont fait des ventes**.
2. **Reactiver la MEME campagne** — surtout pas en creer une nouvelle.
3. **50 EUR/jour pendant 3 jours.**
4. **Ignorer le J1** (redemarrage de l'algorithme), juger sur J2-J3.
5. Une fois le pixel rechauffe, reinjecter les ads qui n'avaient pas vendu.

## Les 3 etapes obligatoires AVANT de changer de produit (coaching 084)

1. **Diagnostiquer** ou le funnel casse (grille ci-dessus).
2. **Tester de nouvelles creas** apres une SECONDE analyse des creas concurrentes — 2 ou 3 creas testees n'autorisent pas a conclure.
3. **Tester un autre marche** moins concurrentiel (Espagne, UK, nordiques).

« Changer de produit n'est pas une erreur — changer **trop vite** en est une » (084, [12:48]).

**Le seul red flag qui autorise a abandonner immediatement** (085) : le concurrent principal a coupe toutes ses pubs et les autres ne tournent plus. Verifier aussi les **ads inactives** de la Library : etre seul sur un produit en France peut signifier qu'un predecesseur a deja saigne le marche.

Repere mindset chiffre (084) : un testing rate coute 100-150 EUR, c'est normal ; celui qui lance un testing toutes les 2-3 semaines bat celui qui en lance un tous les 3 mois.

## Meta-regles

5-10 testings sans rien = probleme de methode (revoir les modules). 8 concurrents installes = perdu d'avance (jeu d'encheres). Rythme : 1 testing qualitatif/semaine minimum. « La crea passee en scaling n'etait pas rentable au depart : il faut savoir etre patient » (079, [07:03]).
